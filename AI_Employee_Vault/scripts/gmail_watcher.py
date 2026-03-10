"""
Gmail Watcher - Monitor Gmail for new important emails
Creates action files in Needs_Action/email/ folder
"""

import os
import sys
import time
import logging
import json
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Optional

# Add parent directory to path for imports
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


class GmailWatcher:
    """Monitor Gmail for new important emails and create action files."""
    
    # Gmail API scopes
    SCOPES = ['https://www.googleapis.com/auth/gmail.readonly', 
              'https://www.googleapis.com/auth/gmail.modify']
    
    # Priority keywords
    PRIORITY_KEYWORDS = ['urgent', 'asap', 'invoice', 'payment', 'deadline', 
                         'important', 'action required', 'respond']
    
    def __init__(self, vault_path: str, credentials_dir: str = None, 
                 check_interval: int = 120):
        """
        Initialize Gmail Watcher.
        
        Args:
            vault_path: Path to AI Employee vault
            credentials_dir: Path to credentials folder
            check_interval: Seconds between checks (default: 2 minutes)
        """
        self.vault_path = Path(vault_path)
        self.credentials_dir = Path(credentials_dir) if credentials_dir else self.vault_path / 'credentials'
        self.check_interval = check_interval

        # Paths
        self.needs_action = self.vault_path / 'Needs_Action' / 'email'
        self.logs_dir = self.vault_path / 'Logs'
        self.cache_dir = self.vault_path / 'cache'
        
        # Ensure directories exist
        self.needs_action.mkdir(parents=True, exist_ok=True)
        self.logs_dir.mkdir(parents=True, exist_ok=True)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        
        # Setup logging
        self._setup_logging()
        
        # Gmail service
        self.service = None
        self.processed_ids = set()
        
        # Load processed IDs cache
        self._load_processed_cache()
    
    def _setup_logging(self):
        """Setup logging to file and console."""
        log_file = self.logs_dir / 'gmail_watcher.log'
        
        # Create logger
        self.logger = logging.getLogger('GmailWatcher')
        self.logger.setLevel(logging.INFO)
        
        # File handler
        fh = logging.FileHandler(log_file)
        fh.setLevel(logging.INFO)
        
        # Console handler
        ch = logging.StreamHandler()
        ch.setLevel(logging.INFO)
        
        # Formatter
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        fh.setFormatter(formatter)
        ch.setFormatter(formatter)
        
        self.logger.addHandler(fh)
        self.logger.addHandler(ch)
    
    def _load_processed_cache(self):
        """Load previously processed email IDs."""
        cache_file = self.cache_dir / 'processed_emails.json'
        if cache_file.exists():
            try:
                self.processed_ids = set(json.loads(cache_file.read_text()))
                self.logger.info(f"Loaded {len(self.processed_ids)} processed email IDs from cache")
            except Exception as e:
                self.logger.warning(f"Could not load cache: {e}")
                self.processed_ids = set()
    
    def _save_processed_cache(self):
        """Save processed email IDs to cache."""
        cache_file = self.cache_dir / 'processed_emails.json'
        # Keep only last 1000 IDs to prevent unbounded growth
        ids_list = list(self.processed_ids)[-1000:]
        cache_file.write_text(json.dumps(ids_list, indent=2))
    
    def authenticate(self) -> bool:
        """
        Authenticate with Gmail API.
        
        Returns:
            True if successful, False otherwise
        """
        try:
            creds_path = self.credentials_dir / 'gmail_credentials.json'
            token_path = self.credentials_dir / 'gmail_token.json'
            
            if not creds_path.exists():
                self.logger.error(f"Gmail credentials not found: {creds_path}")
                return False
            
            creds = None
            
            # Load existing token
            if token_path.exists():
                try:
                    creds = Credentials.from_authorized_user_file(token_path, self.SCOPES)
                    self.logger.info("Loaded existing Gmail token")
                except Exception as e:
                    self.logger.warning(f"Could not load token: {e}")
                    creds = None
            
            # Refresh or create new token
            if not creds or not creds.valid:
                if creds and creds.expired and creds.refresh_token:
                    try:
                        creds.refresh(Request())
                        self.logger.info("Refreshed Gmail token")
                    except Exception as e:
                        self.logger.warning(f"Token refresh failed: {e}")
                        creds = None
                
                if not creds:
                    self.logger.info("Starting OAuth flow...")
                    flow = InstalledAppFlow.from_client_secrets_file(
                        creds_path, self.SCOPES)
                    creds = flow.run_local_server(port=0, 
                                                  authorization_prompt_message='Open this URL in browser: {url}',
                                                  open_browser=False)
                    
                    # Save token
                    token_path.write_text(creds.to_json())
                    self.logger.info("Saved new Gmail token")
            
            # Build service
            self.service = build('gmail', 'v1', credentials=creds)
            self.logger.info("Gmail API service initialized")
            return True
            
        except Exception as e:
            self.logger.error(f"Authentication failed: {e}")
            return False
    
    def check_for_updates(self) -> List[Dict]:
        """
        Check for new unread important emails.
        
        Returns:
            List of email message dicts
        """
        if not self.service:
            return []
        
        try:
            # Search for unread, important emails
            results = self.service.users().messages().list(
                userId='me',
                q='is:unread',
                maxResults=10
            ).execute()
            
            messages = results.get('messages', [])
            new_messages = []
            
            for msg in messages:
                if msg['id'] not in self.processed_ids:
                    new_messages.append(msg)
            
            self.logger.info(f"Found {len(new_messages)} new emails")
            return new_messages
            
        except HttpError as e:
            self.logger.error(f"Gmail API error: {e}")
            return []
        except Exception as e:
            self.logger.error(f"Error checking emails: {e}")
            return []
    
    def _get_email_details(self, message_id: str) -> Dict:
        """Get full email details."""
        try:
            msg = self.service.users().messages().get(
                userId='me', 
                id=message_id,
                format='full'
            ).execute()
            
            # Extract headers
            headers = msg.get('payload', {}).get('headers', [])
            email_data = {
                'id': message_id,
                'snippet': msg.get('snippet', ''),
                'internal_date': msg.get('internalDate', ''),
            }
            
            for header in headers:
                name = header.get('name', '')
                value = header.get('value', '')
                if name == 'From':
                    email_data['from'] = value
                elif name == 'To':
                    email_data['to'] = value
                elif name == 'Subject':
                    email_data['subject'] = value
                elif name == 'Date':
                    email_data['date'] = value
            
            # Get body
            body = self._extract_body(msg)
            email_data['body'] = body
            
            return email_data
            
        except Exception as e:
            self.logger.error(f"Error getting email details: {e}")
            return {}
    
    def _extract_body(self, msg: Dict) -> str:
        """Extract email body from message."""
        try:
            parts = msg.get('payload', {}).get('parts', [])
            body = ""
            
            for part in parts:
                mime_type = part.get('mimeType', '')
                if mime_type == 'text/plain':
                    data = part.get('body', {}).get('data', '')
                    if data:
                        import base64
                        body = base64.urlsafe_b64decode(data).decode('utf-8')
                        break
                elif mime_type == 'text/html':
                    data = part.get('body', {}).get('data', '')
                    if data:
                        import base64
                        body = base64.urlsafe_b64decode(data).decode('utf-8')
                        # Simple HTML strip
                        import re
                        body = re.sub(r'<[^>]+>', '', body)
                        break
            
            # Fallback to snippet if no body
            if not body:
                body = msg.get('snippet', '')
            
            return body
            
        except Exception as e:
            self.logger.error(f"Error extracting body: {e}")
            return msg.get('snippet', '')
    
    def _determine_priority(self, email: Dict) -> str:
        """Determine email priority based on keywords."""
        text = f"{email.get('subject', '')} {email.get('body', '')}".lower()
        
        for keyword in self.PRIORITY_KEYWORDS:
            if keyword in text:
                return 'high'
        
        return 'normal'
    
    def create_action_file(self, message: Dict) -> Optional[Path]:
        """
        Create action file for email with suggestions and notes.

        Args:
            message: Email message dict

        Returns:
            Path to created file or None
        """
        try:
            # Get full email details
            email = self._get_email_details(message['id'])
            if not email:
                return None

            # Determine priority
            priority = self._determine_priority(email)

            # Generate smart suggestions based on email content
            suggestions = self._generate_suggestions(email)

            # Create content
            received_date = datetime.now().isoformat()
            content = f"""---
type: email
from: {email.get('from', 'Unknown')}
to: {email.get('to', 'You')}
subject: {email.get('subject', 'No Subject')}
received: {received_date}
priority: {priority}
status: pending
gmail_id: {email.get('id', '')}
---

## Email Content

{email.get('body', email.get('snippet', 'No content'))}

## Suggested Actions

{suggestions}

## Notes

**Instructions for AI Employee:**
- If this email requires a reply, add your reply instructions below
- If this email needs to be forwarded, specify the recipient
- If this email contains important information, summarize it here
- Add any action items or follow-ups needed

**User Notes Section:**
_Add your notes and instructions here. For example:_
- "Send a reply confirming the meeting time"
- "Forward this to the team and ask for their input"
- "Create a task to follow up next week"
- "This is informational only - no action needed"

---
*Created by Gmail Watcher - AI Employee Silver Tier*
"""

            # Create file
            filepath = self.needs_action / f"EMAIL_{email.get('id', message['id'])}.md"
            filepath.write_text(content, encoding='utf-8')

            # Mark as processed
            self.processed_ids.add(email.get('id', message['id']))
            self._save_processed_cache()

            # Log action
            self.logger.info(f"Created action file: {filepath.name}")

            # Create audit log entry
            self._log_action(email, filepath)

            return filepath

        except Exception as e:
            self.logger.error(f"Error creating action file: {e}")
            return None

    def _generate_suggestions(self, email: Dict) -> str:
        """
        Generate smart suggestions based on email content.

        Args:
            email: Email data dict

        Returns:
            Formatted suggestions string
        """
        suggestions = []
        subject = email.get('subject', '').lower()
        body = email.get('body', '').lower()
        from_email = email.get('from', '')

        # Check if email is a reply/forward
        if subject.startswith('re:') or 'in reply to' in body:
            suggestions.append("- [ ] Reply to this email (conversation in progress)")

        # Check for questions
        if '?' in email.get('body', '') or '?' in email.get('subject', ''):
            suggestions.append("- [ ] Answer the question(s) asked in this email")

        # Check for action keywords
        action_keywords = ['please', 'request', 'need', 'action', 'urgent', 'asap', 'deadline']
        if any(kw in body for kw in action_keywords):
            suggestions.append("- [ ] Take required action mentioned in this email")

        # Check for attachments (if we had attachment detection)
        if 'attach' in body:
            suggestions.append("- [ ] Review attachment mentioned in email")

        # Check for meeting/event
        meeting_keywords = ['meeting', 'schedule', 'calendar', 'invite', 'appointment', 'time']
        if any(kw in subject or kw in body for kw in meeting_keywords):
            suggestions.append("- [ ] Add event to calendar")
            suggestions.append("- [ ] Confirm attendance")

        # Check for unsubscribe (newsletters)
        if 'unsubscribe' in body:
            suggestions.append("- [ ] Consider unsubscribing if not needed")

        # Check for invoice/payment
        payment_keywords = ['invoice', 'payment', 'bill', 'receipt', 'amount', '$']
        if any(kw in subject or kw in body for kw in payment_keywords):
            suggestions.append("- [ ] Process payment/invoice")
            suggestions.append("- [ ] Record in accounting")

        # Check for job alerts (common in this inbox)
        if 'job' in subject or 'indeed' in from_email.lower() or 'google' in from_email.lower():
            suggestions.append("- [ ] Review job opportunity")
            suggestions.append("- [ ] Save interesting positions")

        # Default suggestions if none matched
        if not suggestions:
            suggestions.append("- [ ] Review email content")
            suggestions.append("- [ ] Reply if response needed")

        # Always add these
        suggestions.append("- [ ] Archive after processing")

        return '\n'.join(suggestions)
    
    def _log_action(self, email: Dict, filepath: Path):
        """Create audit log entry."""
        try:
            log_file = self.logs_dir / f"{datetime.now().strftime('%Y-%m-%d')}.json"
            
            # Load existing logs
            if log_file.exists():
                logs = json.loads(log_file.read_text())
            else:
                logs = []
            
            # Add new entry
            entry = {
                "timestamp": datetime.now().isoformat(),
                "action_type": "email_received",
                "actor": "gmail_watcher",
                "target": email.get('from', 'Unknown'),
                "parameters": {
                    "subject": email.get('subject', ''),
                    "gmail_id": email.get('id', ''),
                    "priority": self._determine_priority(email)
                },
                "result": "success",
                "file_created": str(filepath)
            }
            
            logs.append(entry)
            log_file.write_text(json.dumps(logs, indent=2))
            
        except Exception as e:
            self.logger.error(f"Error logging action: {e}")
    
    def mark_as_read(self, message_id: str):
        """Mark email as read."""
        try:
            self.service.users().messages().modify(
                userId='me',
                id=message_id,
                body={'removeLabelIds': ['UNREAD']}
            ).execute()
            self.logger.info(f"Marked email {message_id} as read")
        except Exception as e:
            self.logger.warning(f"Could not mark email as read: {e}")
    
    def test_connection(self) -> bool:
        """Test Gmail API connection."""
        try:
            if not self.service:
                self.logger.error("Gmail service not initialized")
                return False
            
            # Try to get profile
            profile = self.service.users().getProfile(userId='me').execute()
            self.logger.info(f"Connected to Gmail as: {profile.get('emailAddress', 'Unknown')}")
            return True
            
        except Exception as e:
            self.logger.error(f"Connection test failed: {e}")
            return False
    
    def run(self, once: bool = False):
        """
        Run the Gmail watcher.
        
        Args:
            once: If True, run once and exit. Otherwise, run continuously.
        """
        self.logger.info("Starting Gmail Watcher")
        
        # Authenticate
        if not self.authenticate():
            self.logger.error("Failed to authenticate. Exiting.")
            return
        
        # Test connection
        if not self.test_connection():
            self.logger.error("Connection test failed. Exiting.")
            return
        
        self.logger.info(f"Checking for emails every {self.check_interval} seconds")
        
        try:
            while True:
                # Check for new emails
                messages = self.check_for_updates()
                
                # Process each message
                for msg in messages:
                    self.create_action_file(msg)
                    # Optionally mark as read
                    # self.mark_as_read(msg['id'])
                
                if once:
                    self.logger.info("Single run complete")
                    break
                
                # Sleep
                self.logger.info(f"Sleeping for {self.check_interval} seconds")
                time.sleep(self.check_interval)
                
        except KeyboardInterrupt:
            self.logger.info("Gmail Watcher stopped by user")
        except Exception as e:
            self.logger.error(f"Watcher error: {e}")
        finally:
            self.logger.info("Gmail Watcher shutdown complete")


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(description='Gmail Watcher for AI Employee')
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
    
    # Create watcher
    watcher = GmailWatcher(
        vault_path=args.vault,
        credentials_dir=args.credentials,
        check_interval=args.interval
    )
    
    if args.diagnostic:
        print("Running Gmail Watcher diagnostic...")
        watcher.authenticate()
        watcher.test_connection()
        messages = watcher.check_for_updates()
        print(f"Found {len(messages)} new emails")
        return
    
    # Run watcher
    watcher.run(once=args.once)


if __name__ == '__main__':
    main()
