"""
Enhanced Gmail Watcher
Creates detailed email files with AI suggestions and user options
"""

import os
import sys
import time
import logging
import json
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Optional

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

try:
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from google.auth.transport.requests import Request
    from googleapiclient.discovery import build
    from googleapiclient.errors import HttpError
except ImportError:
    print("Installing required packages...")
    os.system('pip install google-auth google-auth-oauthlib google-auth-httplib2 google-api-python-client')
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from google.auth.transport.requests import Request
    from googleapiclient.discovery import build
    from googleapiclient.errors import HttpError


class EnhancedGmailWatcher:
    """Enhanced Gmail Watcher with AI suggestions and user options."""

    SCOPES = [
        'https://www.googleapis.com/auth/gmail.readonly',
        'https://www.googleapis.com/auth/gmail.modify'
    ]

    # Priority keywords
    PRIORITY_KEYWORDS = {
        'high': ['urgent', 'asap', 'invoice', 'payment', 'deadline', 'important', 'action required'],
        'normal': ['meeting', 'update', 'request', 'question'],
        'low': ['newsletter', 'notification', 'promo', 'offer']
    }

    # Category keywords
    CATEGORY_KEYWORDS = {
        'Client Request': ['client', 'customer', 'project', 'deliverable'],
        'Business Inquiry': ['inquiry', 'interest', 'proposal', 'quote'],
        'Job Opportunity': ['job', 'position', 'career', 'opportunity'],
        'Newsletter': ['newsletter', 'digest', 'weekly', 'monthly'],
        'Notification': ['notification', 'alert', 'update', 'reminder']
    }

    def __init__(self, vault_path: str, credentials_dir: str = None, check_interval: int = 120):
        self.vault_path = Path(vault_path)
        self.credentials_dir = Path(credentials_dir) if credentials_dir else self.vault_path / 'credentials'
        self.check_interval = check_interval

        # Paths
        self.needs_action_dir = self.vault_path / 'Needs_Action' / 'email'
        self.logs_dir = self.vault_path / 'Logs'
        self.cache_dir = self.vault_path / 'cache'

        # Ensure directories exist
        for dir_path in [self.needs_action_dir, self.logs_dir, self.cache_dir]:
            dir_path.mkdir(parents=True, exist_ok=True)

        # Setup logging
        self._setup_logging()

        # Gmail service
        self.service = None
        self.processed_ids = set()

        # Load cache
        self._load_processed_cache()

    def _setup_logging(self):
        """Setup logging."""
        log_file = self.logs_dir / 'enhanced_gmail_watcher.log'
        self.logger = logging.getLogger('EnhancedGmailWatcher')
        self.logger.setLevel(logging.INFO)

        fh = logging.FileHandler(log_file)
        ch = logging.StreamHandler()

        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        fh.setFormatter(formatter)
        ch.setFormatter(formatter)

        self.logger.addHandler(fh)
        self.logger.addHandler(ch)

    def _load_processed_cache(self):
        """Load processed email IDs."""
        cache_file = self.cache_dir / 'gmail_processed_ids.json'
        if cache_file.exists():
            with open(cache_file, 'r') as f:
                self.processed_ids = set(json.load(f))
            self.logger.info(f"Loaded {len(self.processed_ids)} processed email IDs from cache")

    def _save_processed_cache(self):
        """Save processed email IDs."""
        cache_file = self.cache_dir / 'gmail_processed_ids.json'
        with open(cache_file, 'w') as f:
            json.dump(list(self.processed_ids), f, indent=2)

    def authenticate(self) -> bool:
        """Authenticate with Gmail."""
        try:
            creds_file = self.credentials_dir / 'credentials.json'
            token_file = self.credentials_dir / 'gmail_token.json'

            creds = None
            if token_file.exists():
                with open(token_file, 'r') as f:
                    token_data = json.load(f)
                    creds = Credentials.from_authorized_user_info(token_data, self.SCOPES)

            if not creds or not creds.valid:
                if creds and creds.expired and creds.refresh_token:
                    creds.refresh(Request())
                    self.logger.info("Refreshed Gmail token")
                else:
                    if not creds_file.exists():
                        self.logger.error("credentials.json not found")
                        return False

                    flow = InstalledAppFlow.from_client_secrets_file(str(creds_file), self.SCOPES)
                    creds = flow.run_local_server(port=8080)

                with open(token_file, 'w') as f:
                    token_data = {
                        "token": creds.token,
                        "refresh_token": creds.refresh_token,
                        "token_uri": creds.token_uri,
                        "client_id": creds.client_id,
                        "client_secret": creds.client_secret,
                        "scopes": creds.scopes,
                        "account": creds._id_token.get('email', '') if creds._id_token else '',
                        "expiry": creds.expiry.isoformat() if creds.expiry else ''
                    }
                    json.dump(token_data, f, indent=2)
                self.logger.info("Saved Gmail token")

            self.service = build('gmail', 'v1', credentials=creds)
            self.logger.info(f"Connected to Gmail as: {creds._id_token.get('email', 'Unknown') if creds._id_token else 'Unknown'}")
            return True

        except Exception as e:
            self.logger.error(f"Authentication failed: {e}")
            return False

    def _detect_priority(self, subject: str, body: str) -> str:
        """Detect email priority."""
        text = (subject + " " + body).lower()

        for priority, keywords in self.PRIORITY_KEYWORDS.items():
            for keyword in keywords:
                if keyword in text:
                    return priority

        return 'normal'

    def _detect_category(self, subject: str, body: str) -> str:
        """Detect email category."""
        text = (subject + " " + body).lower()

        for category, keywords in self.CATEGORY_KEYWORDS.items():
            for keyword in keywords:
                if keyword in text:
                    return category

        return 'General'

    def _needs_reply(self, subject: str, body: str) -> bool:
        """Check if email needs a reply."""
        reply_indicators = ['question', 'reply', 'response', 'get back', 'let me know', 'waiting', 'when', 'how', 'what', 'can you']
        text = (subject + " " + body).lower()

        for indicator in reply_indicators:
            if indicator in text:
                return True

        return False

    def _generate_suggested_reply(self, subject: str, body: str, from_email: str) -> str:
        """Generate AI-suggested reply."""
        category = self._detect_category(subject, body)

        if category == 'Client Request':
            return f"""Dear {from_email.split('@')[0]},

Thank you for reaching out. I've received your request and will get back to you shortly with the details you need.

Best regards,
Suhail Khan"""

        elif category == 'Business Inquiry':
            return f"""Dear {from_email.split('@')[0]},

Thank you for your interest. I appreciate your inquiry and will respond with more information soon.

Best regards,
Suhail Khan"""

        elif category == 'Job Opportunity':
            return f"""Dear {from_email.split('@')[0]},

Thank you for considering me for this opportunity. I'm interested in learning more about this position.

Best regards,
Suhail Khan"""

        else:
            return f"""Dear {from_email.split('@')[0]},

Thank you for your email. I've received your message and will respond soon.

Best regards,
Suhail Khan"""

    def _create_enhanced_email_file(self, message: Dict) -> str:
        """Create enhanced email file with AI suggestions and user options."""
        try:
            msg_id = message['id']
            msg_detail = message.get('detail', {})

            # Extract email details
            headers = msg_detail.get('payload', {}).get('headers', [])
            from_email = ""
            subject = ""
            to_email = ""
            date = ""

            for header in headers:
                if header['name'].lower() == 'from':
                    from_email = header['value']
                elif header['name'].lower() == 'subject':
                    subject = header['value']
                elif header['name'].lower() == 'to':
                    to_email = header['value']
                elif header['name'].lower() == 'date':
                    date = header['value']

            # Get body
            body = self._get_email_body(msg_detail)

            # Detect priority and category
            priority = self._detect_priority(subject, body)
            category = self._detect_category(subject, body)
            needs_reply = self._needs_reply(subject, body)
            suggested_reply = self._generate_suggested_reply(subject, body, from_email) if needs_reply else ""

            # Create timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"EMAIL_{msg_id}.md"
            filepath = self.needs_action_dir / filename

            # Create enhanced email file
            content = f"""---
type: email
from: {from_email}
to: {to_email}
subject: {subject}
received: {datetime.now().isoformat()}
priority: {priority}
category: {category}
status: needs_action
gmail_id: {msg_id}
needs_reply: {str(needs_reply).lower()}
---

## Email Content

**From:** {from_email}  
**To:** {to_email}  
**Subject:** {subject}  
**Date:** {date}

---

{body}

---

## AI Suggestions

### Analysis:
- **Priority:** {priority.upper()}
- **Category:** {category}
- **Reply Needed:** {"Yes" if needs_reply else "No"}

### Recommended Actions:

"""

            if needs_reply:
                content += f"""1. **AI Auto-Reply** - AI will send a professional reply automatically
2. **Manual Reply** - You will write and send the reply yourself
3. **Custom Reply** - Add your exact reply below, AI will send it

### AI-Suggested Reply:

```
{suggested_reply}
```

"""
            else:
                content += """1. **Archive** - No action needed, just archive this email
2. **Flag for Later** - Mark for follow-up
3. **Custom Action** - Add your custom action below

"""

            content += """---

## User Actions

### Selected Option: [AUTO_REPLY | MANUAL_REPLY | CUSTOM_REPLY | ARCHIVE]
[Select one option above]

### Custom Reply (if CUSTOM_REPLY):
[Write your exact reply here if using CUSTOM_REPLY option]

### Additional Instructions:
[Any additional instructions for Qwen]

---

## Approval Required: [YES | NO]

If YES: Move to Pending_Approval/ before sending
If NO: Process immediately

---

## Instructions for Qwen

Based on the selected option above:
- If AUTO_REPLY: Generate and send professional reply
- If MANUAL_REPLY: Wait for user to send manually
- If CUSTOM_REPLY: Send the exact reply written above
- If ARCHIVE: Move to Done without sending

"""

            # Write file
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)

            self.logger.info(f"Created enhanced email file: {filename}")
            return filename

        except Exception as e:
            self.logger.error(f"Error creating email file: {e}")
            return ""

    def _get_email_body(self, msg_detail: Dict) -> str:
        """Extract email body."""
        try:
            parts = msg_detail.get('payload', {}).get('parts', [])
            body = ""

            for part in parts:
                if part['mimeType'] == 'text/plain':
                    import base64
                    body_data = part.get('body', {}).get('data', '')
                    if body_data:
                        body = base64.urlsafe_b64decode(body_data).decode('utf-8')
                        break

            if not body:
                body = "[No text content - may be HTML only]"

            return body
        except Exception as e:
            return f"[Error extracting body: {e}]"

    def check_for_updates(self) -> List[Dict]:
        """Check for new emails."""
        try:
            if not self.service:
                return []

            # Get recent messages
            results = self.service.users().messages().list(
                userId='me',
                maxResults=10,
                q='is:unread'
            ).execute()

            messages = results.get('messages', [])
            new_messages = []

            for msg in messages:
                if msg['id'] not in self.processed_ids:
                    # Get full message details
                    msg_detail = self.service.users().messages().get(
                        userId='me',
                        id=msg['id'],
                        format='full'
                    ).execute()

                    new_messages.append({
                        'id': msg['id'],
                        'detail': msg_detail
                    })

            self.logger.info(f"Found {len(new_messages)} new emails")
            return new_messages

        except Exception as e:
            self.logger.error(f"Error checking for updates: {e}")
            return []

    def create_action_file(self, message: Dict) -> str:
        """Create enhanced action file for email."""
        filename = self._create_enhanced_email_file(message)

        if filename:
            # Mark as read
            try:
                self.service.users().messages().modify(
                    userId='me',
                    id=message['id'],
                    body={'removeLabelIds': ['UNREAD']}
                ).execute()
            except:
                pass

            # Add to processed cache
            self.processed_ids.add(message['id'])
            self._save_processed_cache()

        return filename

    def run(self, once: bool = False):
        """Run the enhanced Gmail watcher."""
        self.logger.info("Starting Enhanced Gmail Watcher")

        if not self.authenticate():
            self.logger.error("Failed to authenticate. Exiting.")
            return

        self.logger.info(f"Checking for emails every {self.check_interval} seconds")

        try:
            while True:
                messages = self.check_for_updates()

                for msg in messages:
                    self.create_action_file(msg)

                if once:
                    self.logger.info("Single run complete")
                    break

                self.logger.info(f"Sleeping for {self.check_interval} seconds")
                time.sleep(self.check_interval)

        except KeyboardInterrupt:
            self.logger.info("Enhanced Gmail Watcher stopped by user")
        except Exception as e:
            self.logger.error(f"Watcher error: {e}")
        finally:
            self.logger.info("Enhanced Gmail Watcher shutdown complete")


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(description='Enhanced Gmail Watcher')
    parser.add_argument('--vault', default=str(Path(__file__).parent.parent),
                       help='Path to vault folder')
    parser.add_argument('--credentials', default=None,
                       help='Path to credentials folder')
    parser.add_argument('--interval', type=int, default=120,
                       help='Check interval in seconds')
    parser.add_argument('--once', action='store_true',
                       help='Run once and exit')
    parser.add_argument('--diagnostic', action='store_true',
                       help='Run diagnostic tests')

    args = parser.parse_args()

    watcher = EnhancedGmailWatcher(
        vault_path=args.vault,
        credentials_dir=args.credentials,
        check_interval=args.interval
    )

    if args.diagnostic:
        print("Running Enhanced Gmail Watcher diagnostic...")
        if watcher.authenticate():
            messages = watcher.check_for_updates()
            print(f"Found {len(messages)} new emails")
            for msg in messages:
                filename = watcher.create_action_file(msg)
                print(f"  Created: {filename}")
        return

    watcher.run(once=args.once)


if __name__ == '__main__':
    main()
