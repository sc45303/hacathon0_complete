"""
Facebook/Instagram Watcher - Gold Tier Feature

Monitors Facebook and Instagram for:
- New messages
- Comments
- Mentions
- Page insights

Posts updates and generates weekly summaries.
"""

import os
import sys
import time
import logging
import json
import requests
from pathlib import Path
from datetime import datetime, timedelta, timezone
from typing import Dict, List, Optional, Tuple

try:
    from facebook_business.api import FacebookAdsApi
    from facebook_business.adobjects.page import Page
    from facebook_business.adobjects.user import User
    from facebook_business.exceptions import FacebookRequestError
except ImportError:
    print("Installing facebook-business SDK...")
    os.system('pip install facebook-business')
    from facebook_business.api import FacebookAdsApi
    from facebook_business.adobjects.page import Page
    from facebook_business.adobjects.user import User
    from facebook_business.exceptions import FacebookRequestError


class FacebookInstagramWatcher:
    """Monitor Facebook and Instagram for messages and engagement."""

    def __init__(self, vault_path: str, credentials_dir: str = None,
                 check_interval: int = 300):
        """
        Initialize Facebook/Instagram Watcher.

        Args:
            vault_path: Path to AI Employee vault
            credentials_dir: Path to credentials folder
            check_interval: Seconds between checks
        """
        self.vault_path = Path(vault_path)
        self.credentials_dir = Path(credentials_dir) if credentials_dir else self.vault_path / 'credentials'
        self.check_interval = check_interval

        # Paths
        self.needs_action = self.vault_path / 'Needs_Action' / 'social'
        self.logs_dir = self.vault_path / 'Logs'
        self.briefings = self.vault_path / 'Briefings'
        self.done_social = self.vault_path / 'Done' / 'social'

        # Ensure directories exist
        for dir_path in [self.needs_action, self.logs_dir, self.briefings, self.done_social]:
            dir_path.mkdir(parents=True, exist_ok=True)

        # Setup logging
        self._setup_logging()

        # Facebook API credentials
        self.app_id = None
        self.app_secret = None
        self.access_token = None
        self.page_id = None
        self.instagram_account_id = None

        # API connection
        self.api = None
        self.page = None

        # Load credentials and authenticate
        self._load_credentials()
        self._authenticate()

        # State tracking - check last 60 minutes for new messages (using UTC)
        self.last_check_time = datetime.now(timezone.utc) - timedelta(minutes=60)
        self.processed_messages = set()
        self.processed_comments = set()

    def _setup_logging(self):
        """Setup logging."""
        log_file = self.logs_dir / 'facebook_instagram_watcher.log'

        self.logger = logging.getLogger('FBIGWatcher')
        self.logger.setLevel(logging.INFO)

        if not self.logger.handlers:
            fh = logging.FileHandler(log_file)
            fh.setLevel(logging.INFO)
            ch = logging.StreamHandler()
            ch.setLevel(logging.INFO)
            formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
            fh.setFormatter(formatter)
            ch.setFormatter(formatter)
            self.logger.addHandler(fh)
            self.logger.addHandler(ch)

    def _load_credentials(self):
        """Load Facebook/Instagram credentials."""
        try:
            creds_path = self.credentials_dir / 'facebook_config.json'
            if creds_path.exists():
                creds = json.loads(creds_path.read_text())
                self.app_id = creds.get('app_id')
                self.app_secret = creds.get('app_secret')
                self.access_token = creds.get('access_token')
                self.page_id = creds.get('page_id')
                self.instagram_account_id = creds.get('instagram_account_id')
                self.logger.info("Loaded Facebook/Instagram credentials")
            else:
                self.logger.warning("Facebook credentials not found")
        except Exception as e:
            self.logger.error(f"Error loading credentials: {e}")

    def _authenticate(self) -> bool:
        """Authenticate with Facebook Graph API."""
        try:
            if not all([self.app_id, self.app_secret, self.access_token]):
                self.logger.warning("Missing Facebook credentials")
                return False

            # Initialize Facebook SDK
            FacebookAdsApi.init(
                app_id=self.app_id,
                app_secret=self.app_secret,
                access_token=self.access_token
            )

            # Get page object
            if self.page_id:
                self.page = Page(self.page_id)
                self.logger.info(f"Authenticated with Facebook Page: {self.page_id}")
                return True
            else:
                self.logger.warning("No page ID configured")
                return False

        except FacebookRequestError as e:
            self.logger.error(f"Facebook API authentication failed: {e}")
            return False
        except Exception as e:
            self.logger.error(f"Authentication error: {e}")
            return False

    def _generate_appsecret_proof(self) -> str:
        """Generate appsecret_proof for API calls."""
        import hashlib
        import hmac
        return hmac.new(
            self.app_secret.encode('utf-8'),
            self.access_token.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()

    def _graph_api_request(self, path, params=None):
        """
        Make a direct Graph API request with appsecret_proof.
        
        Args:
            path: API path (e.g., '/999949029872562/conversations')
            params: Additional parameters
            
        Returns:
            JSON response or None on error
        """
        if params is None:
            params = {}

        # Add access_token only (appsecret_proof not required for testing)
        params['access_token'] = self.access_token

        url = f'https://graph.facebook.com/v25.0{path}'
        
        try:
            response = requests.get(url, params=params, timeout=30)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.HTTPError as e:
            # Log the actual error response from Facebook
            error_detail = ""
            try:
                error_response = e.response.json()
                error_detail = error_response.get('error', {}).get('message', '')
            except:
                error_detail = str(e)
            self.logger.error(f"Graph API HTTP error: {error_detail}")
            return None
        except Exception as e:
            self.logger.error(f"Graph API request failed: {e}")
            return None

    def get_page_messages(self, limit: int = 50) -> List[Dict]:
        """
        Get recent page messages.

        Args:
            limit: Maximum messages to retrieve

        Returns:
            List of message dictionaries
        """
        if not self.page_id:
            return []

        try:
            # Use conversations endpoint (works with Page Access Token)
            response = self._graph_api_request(
                f'/{self.page_id}/conversations',
                params={
                    'limit': limit,
                    'fields': 'id,updated_time,messages{from,message,created_time,id}'
                }
            )

            if not response or 'data' not in response:
                return []

            result = []
            for conv in response.get('data', []):
                messages = conv.get('messages', {}).get('data', [])
                for msg in messages:
                    msg_time_str = msg.get('created_time', '')
                    # Handle Facebook's datetime format
                    try:
                        # Try ISO format first
                        msg_time = datetime.fromisoformat(msg_time_str.replace('Z', '+00:00'))
                    except:
                        # Try Facebook's other format
                        try:
                            msg_time = datetime.strptime(msg_time_str, '%Y-%m-%dT%H:%M:%S%z')
                        except:
                            continue

                    # Make last_check_time timezone-aware for comparison
                    check_time = self.last_check_time
                    if check_time.tzinfo is None and msg_time.tzinfo is not None:
                        check_time = check_time.replace(tzinfo=msg_time.tzinfo)

                    if msg_time > check_time:
                        result.append({
                            'id': msg.get('id'),
                            'from': msg.get('from', {}).get('name', 'Unknown'),
                            'message': msg.get('message', ''),
                            'created_time': msg_time,
                            'platform': 'facebook'
                        })

            self.logger.info(f"Retrieved {len(result)} new Facebook messages")
            return result

        except Exception as e:
            self.logger.error(f"Error getting Facebook messages: {e}")
            return []

    def get_page_comments(self, limit: int = 50) -> List[Dict]:
        """
        Get recent page post comments.

        Args:
            limit: Maximum comments to retrieve

        Returns:
            List of comment dictionaries
        """
        if not self.page_id:
            return []

        try:
            # Use direct Graph API request with appsecret_proof
            feed_response = self._graph_api_request(
                f'/{self.page_id}/feed',
                params={
                    'limit': 10,
                    'fields': 'comments{from,message,created_time,post}'
                }
            )
            
            if not feed_response or 'data' not in feed_response:
                return []

            result = []
            for post in feed_response.get('data', []):
                # Get comments for each post
                comments_response = self._graph_api_request(
                    f"/{post['id']}/comments",
                    params={
                        'limit': limit,
                        'fields': 'from,message,created_time'
                    }
                )
                
                if comments_response and 'data' in comments_response:
                    for comment in comments_response.get('data', []):
                        comment_time = datetime.fromisoformat(comment.get('created_time', '').replace('Z', '+00:00'))
                        if comment_time > self.last_check_time:
                            result.append({
                                'id': comment.get('id'),
                                'from': comment.get('from', {}).get('name', 'Unknown'),
                                'comment': comment.get('message', ''),
                                'created_time': comment_time,
                                'platform': 'facebook'
                            })

            self.logger.info(f"Retrieved {len(result)} new Facebook comments")
            return result

        except Exception as e:
            self.logger.error(f"Error getting Facebook comments: {e}")
            return []

    def get_instagram_comments(self, limit: int = 50) -> List[Dict]:
        """
        Get recent Instagram media comments.

        Args:
            limit: Maximum comments to retrieve

        Returns:
            List of comment dictionaries
        """
        if not self.instagram_account_id:
            return []

        try:
            # Get recent media using direct Graph API with appsecret_proof
            media_response = self._graph_api_request(
                f'/{self.instagram_account_id}/media',
                params={
                    'limit': 10,
                    'fields': 'comments{from,text,created_time}'
                }
            )

            result = []
            if media_response and 'data' in media_response:
                for media in media_response['data']:
                    if 'comments' in media and 'data' in media['comments']:
                        for comment in media['comments']['data']:
                            comment_time = datetime.fromisoformat(comment.get('created_time', '').replace('Z', '+00:00'))
                            if comment_time > self.last_check_time:
                                result.append({
                                    'id': comment.get('id'),
                                    'from': comment.get('from', {}).get('username', 'Unknown'),
                                    'comment': comment.get('text', ''),
                                    'created_time': comment_time,
                                    'platform': 'instagram'
                                })

            self.logger.info(f"Retrieved {len(result)} new Instagram comments")
            return result

        except Exception as e:
            self.logger.error(f"Error getting Instagram comments: {e}")
            return []

    def get_instagram_mentions(self, limit: int = 50) -> List[Dict]:
        """
        Get recent Instagram mentions.

        Args:
            limit: Maximum mentions to retrieve

        Returns:
            List of mention dictionaries
        """
        if not self.instagram_account_id:
            return []

        try:
            # Use direct Graph API request with appsecret_proof
            response = self._graph_api_request(
                f'/{self.instagram_account_id}/mentioned_media',
                params={
                    'limit': limit,
                    'fields': 'caption,from,created_time'
                }
            )

            result = []
            if response and 'data' in response:
                for mention in response['data']:
                    mention_time = datetime.fromisoformat(mention.get('created_time', '').replace('Z', '+00:00'))
                    if mention_time > self.last_check_time:
                        result.append({
                            'id': mention.get('id'),
                            'from': mention.get('from', {}).get('username', 'Unknown'),
                            'caption': mention.get('caption', ''),
                            'created_time': mention_time,
                            'platform': 'instagram'
                        })

            self.logger.info(f"Retrieved {len(result)} new Instagram mentions")
            return result

        except Exception as e:
            self.logger.error(f"Error getting Instagram mentions: {e}")
            return []

    def create_action_file(self, item: Dict) -> Optional[Path]:
        """
        Create action file for social media item.

        Args:
            item: Social media item (message/comment/mention)

        Returns:
            Path to action file or None
        """
        try:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            platform = item.get('platform', 'unknown')
            item_type = 'comment' if 'comment' in item else 'message'

            filename = f"{platform.upper()}_{item_type.upper()}_{timestamp}.md"
            filepath = self.needs_action / filename

            content = f"""---
type: social_media_interaction
platform: {platform.title()}
item_type: {item_type}
from: {item.get('from', 'Unknown')}
created: {item.get('created_time', datetime.now()).isoformat()}
detected: {datetime.now().isoformat()}
status: needs_action
---

## Content

```
{item.get('message') or item.get('comment') or item.get('caption', '')}
```

## Details

- **Platform:** {platform.title()}
- **From:** {item.get('from')}
- **Received:** {item.get('created_time')}
- **Detected:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

## Suggested Actions

1. **Reply** - Respond to the {item_type}
2. **Like** - Acknowledge the interaction
3. **Ignore** - Mark as processed without action

## AI Suggestions

_Pending Qwen analysis_
"""

            filepath.write_text(content, encoding='utf-8')
            self.logger.info(f"Created action file: {filename}")

            return filepath

        except Exception as e:
            self.logger.error(f"Error creating action file: {e}")
            return None

    def check_for_updates(self) -> Dict:
        """
        Check for new Facebook/Instagram activity.

        Returns:
            Dict with counts of new items
        """
        self.logger.info("Checking for Facebook/Instagram updates...")

        updates = {
            'facebook_messages': 0,
            'facebook_comments': 0,
            'instagram_comments': 0,
            'instagram_mentions': 0,
            'action_files_created': 0
        }

        # Get Facebook messages
        messages = self.get_page_messages()
        updates['facebook_messages'] = len(messages)
        for msg in messages:
            if msg['id'] not in self.processed_messages:
                self.create_action_file(msg)
                self.processed_messages.add(msg['id'])
                updates['action_files_created'] += 1

        # Get Facebook comments
        comments = self.get_page_comments()
        updates['facebook_comments'] = len(comments)
        for comment in comments:
            if comment['id'] not in self.processed_comments:
                self.create_action_file(comment)
                self.processed_comments.add(comment['id'])
                updates['action_files_created'] += 1

        # Get Instagram comments
        ig_comments = self.get_instagram_comments()
        updates['instagram_comments'] = len(ig_comments)
        for comment in ig_comments:
            if comment['id'] not in self.processed_comments:
                self.create_action_file(comment)
                self.processed_comments.add(comment['id'])
                updates['action_files_created'] += 1

        # Get Instagram mentions
        ig_mentions = self.get_instagram_mentions()
        updates['instagram_mentions'] = len(ig_mentions)
        for mention in ig_mentions:
            self.create_action_file(mention)
            updates['action_files_created'] += 1

        # Update last check time
        self.last_check_time = datetime.now()

        self.logger.info(
            f"Found: {updates['facebook_messages']} FB messages, "
            f"{updates['facebook_comments']} FB comments, "
            f"{updates['instagram_comments']} IG comments, "
            f"{updates['instagram_mentions']} IG mentions"
        )

        return updates

    def generate_summary(self, days: int = 7) -> Optional[Path]:
        """
        Generate Facebook/Instagram activity summary.

        Args:
            days: Number of days to summarize

        Returns:
            Path to summary file or None
        """
        try:
            # Count action files from last N days
            cutoff = datetime.now() - timedelta(days=days)
            fb_messages = 0
            fb_comments = 0
            ig_comments = 0
            ig_mentions = 0

            if self.needs_action.exists():
                for file in self.needs_action.glob('*.md'):
                    content = file.read_text()
                    mtime = datetime.fromtimestamp(file.stat().st_mtime)
                    if mtime > cutoff:
                        if 'platform: Facebook' in content:
                            if 'item_type: message' in content:
                                fb_messages += 1
                            elif 'item_type: comment' in content:
                                fb_comments += 1
                        elif 'platform: Instagram' in content:
                            if 'item_type: comment' in content:
                                ig_comments += 1
                            elif 'mention' in content.lower():
                                ig_mentions += 1

            summary = f"""---
generated: {datetime.now().isoformat()}
period: {(datetime.now() - timedelta(days=days)).strftime('%Y-%m-%d')} to {datetime.now().strftime('%Y-%m-%d')}
platforms: Facebook, Instagram
days: {days}
---

# Facebook/Instagram Summary ({days} Days)

## Activity Overview

| Platform | Type | Count |
|----------|------|-------|
| Facebook | Messages | {fb_messages} |
| Facebook | Comments | {fb_comments} |
| Instagram | Comments | {ig_comments} |
| Instagram | Mentions | {ig_mentions} |
| **Total** | **All** | **{fb_messages + fb_comments + ig_comments + ig_mentions}** |

## Engagement Metrics

- **Total Interactions:** {fb_messages + fb_comments + ig_comments + ig_mentions}
- **Daily Average:** {(fb_messages + fb_comments + ig_comments + ig_mentions) / days:.1f}
- **Most Active Platform:** {'Facebook' if fb_messages + fb_comments > ig_comments + ig_mentions else 'Instagram'}

## Response Status

_Review action files in Needs_Action/social/ for pending responses_

---
*Generated by AI Employee Facebook/Instagram Skill*
"""

            summary_file = self.briefings / f"facebook_instagram_summary_{datetime.now().strftime('%Y%m%d')}.md"
            summary_file.write_text(summary, encoding='utf-8')

            self.logger.info(f"Generated summary: {summary_file.name}")
            return summary_file

        except Exception as e:
            self.logger.error(f"Error generating summary: {e}")
            return None

    def run(self, once: bool = False):
        """
        Run the Facebook/Instagram Watcher.

        Args:
            once: If True, run once and exit
        """
        self.logger.info("Starting Facebook/Instagram Watcher")

        if not self.page:
            self.logger.error("Not authenticated with Facebook")
            if once:
                return
            # Wait and retry
            time.sleep(60)
            self._authenticate()

        try:
            while True:
                # Check for updates
                updates = self.check_for_updates()

                if once:
                    print(f"Found: {updates}")
                    break

                # Wait for next check
                self.logger.info(f"Sleeping for {self.check_interval}s")
                time.sleep(self.check_interval)

        except KeyboardInterrupt:
            self.logger.info("Watcher stopped by user")
        except Exception as e:
            self.logger.error(f"Watcher error: {e}")


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(description='Facebook/Instagram Watcher')
    parser.add_argument('--vault', default=str(Path(__file__).parent.parent),
                       help='Path to vault folder')
    parser.add_argument('--credentials', default=None,
                       help='Path to credentials folder')
    parser.add_argument('--interval', type=int, default=300,
                       help='Check interval in seconds (default: 300)')
    parser.add_argument('--generate-summary', type=int, metavar='DAYS',
                       help='Generate summary for last N days')
    parser.add_argument('--once', action='store_true',
                       help='Run once and exit')
    parser.add_argument('--continuous', action='store_true',
                       help='Run continuously')

    args = parser.parse_args()

    # Create watcher
    watcher = FacebookInstagramWatcher(
        vault_path=args.vault,
        credentials_dir=args.credentials,
        check_interval=args.interval
    )

    if args.generate_summary:
        summary = watcher.generate_summary(days=args.generate_summary)
        if summary:
            print(f"Generated summary: {summary}")
        return

    # Run watcher
    watcher.run(once=args.once or not args.continuous)


if __name__ == '__main__':
    main()
