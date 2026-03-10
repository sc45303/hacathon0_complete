"""
Twitter/X Poster - Post tweets and generate summaries
Uses Twitter API v2 for posting and analytics
"""

import os
import sys
import time
import logging
import json
from pathlib import Path
from datetime import datetime, timedelta
from typing import List, Dict, Optional, Tuple

try:
    import tweepy
except ImportError:
    print("Installing Tweepy...")
    os.system('pip install tweepy')
    import tweepy


class TwitterPoster:
    """Post tweets and generate Twitter activity summaries."""
    
    # Tweet templates
    TEMPLATES = {
        'business_update': """🎉 Update: {content}

Key points:
• {point1}
• {point2}

#{hashtag1} #{hashtag2}""",
        
        'announcement': """📢 Announcing: {announcement}

This is exciting because:
→ {reason1}
→ {reason2}

#{hashtag}""",
        
        'tip': """💡 Quick Tip

{tip_content}

Save this for later! 📌

#{hashtag}""",
        
        'thread_starter': """🧵 Thread: {topic}

Let me explain... 👇

#{hashtag}""",
        
        'engagement': """What's your take on {topic}?

Drop your thoughts below! 👇

#{hashtag}"""
    }
    
    # Hashtags by category
    HASHTAGS = {
        'business': ['Business', 'Entrepreneurship', 'Leadership', 'Strategy', 'Growth'],
        'tech': ['Technology', 'Innovation', 'AI', 'DigitalTransformation', 'Tech'],
        'motivation': ['Motivation', 'Success', 'Mindset', 'Goals', 'Inspiration'],
        'general': ['Business', 'Success', 'Growth', 'Entrepreneurship', 'Networking']
    }
    
    def __init__(self, vault_path: str, credentials_dir: str = None,
                 auto_post: bool = False):
        """
        Initialize Twitter Poster.
        
        Args:
            vault_path: Path to AI Employee vault
            credentials_dir: Path to credentials folder
            auto_post: Auto-post without approval (default: False)
        """
        self.vault_path = Path(vault_path)
        self.credentials_dir = Path(credentials_dir) if credentials_dir else self.vault_path.parent / 'credentials'
        self.auto_post = auto_post
        
        # Paths
        self.pending_approval = self.vault_path / 'Pending_Approval'
        self.approved = self.vault_path / 'Approved'
        self.done = self.vault_path / 'Done' / 'social' / 'twitter'
        self.logs_dir = self.vault_path / 'Logs'
        self.briefings = self.vault_path / 'Briefings'
        
        # Ensure directories exist
        for dir_path in [self.pending_approval, self.approved, self.done, self.logs_dir, self.briefings]:
            dir_path.mkdir(parents=True, exist_ok=True)
        
        # Setup logging
        self._setup_logging()
        
        # Twitter API client
        self.client = None
        self.user_id = None
        
        # Load credentials and authenticate
        self._load_credentials()
        self._authenticate()
    
    def _setup_logging(self):
        """Setup logging to file and console."""
        log_file = self.logs_dir / 'twitter_poster.log'
        
        # Create logger
        self.logger = logging.getLogger('TwitterPoster')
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
        
        # Avoid duplicate handlers
        if not self.logger.handlers:
            self.logger.addHandler(fh)
            self.logger.addHandler(ch)
    
    def _load_credentials(self):
        """Load Twitter credentials."""
        try:
            creds_path = self.credentials_dir / 'twitter_config.json'
            if creds_path.exists():
                self.credentials = json.loads(creds_path.read_text())
                self.logger.info("Loaded Twitter credentials")
            else:
                self.logger.warning("Twitter credentials not found")
                self.credentials = None
        except Exception as e:
            self.logger.error(f"Error loading credentials: {e}")
            self.credentials = None
    
    def _authenticate(self) -> bool:
        """Authenticate with Twitter API v2."""
        try:
            if not self.credentials:
                self.logger.error("No Twitter credentials available")
                return False
            
            # Authenticate using OAuth 1.0a for posting
            auth = tweepy.OAuth1UserHandler(
                self.credentials.get('api_key', ''),
                self.credentials.get('api_secret', ''),
                self.credentials.get('access_token', ''),
                self.credentials.get('access_token_secret', '')
            )
            
            # Create API client
            self.client = tweepy.Client(
                bearer_token=self.credentials.get('bearer_token', ''),
                consumer_key=self.credentials.get('api_key', ''),
                consumer_secret=self.credentials.get('api_secret', ''),
                access_token=self.credentials.get('access_token', ''),
                access_token_secret=self.credentials.get('access_token_secret', ''),
                wait_on_rate_limit=True
            )
            
            # Get user ID
            me = self.client.get_me()
            if me and me.data:
                self.user_id = me.data.id
                self.logger.info(f"Authenticated as user ID: {self.user_id}")
                return True
            
            return False
            
        except Exception as e:
            self.logger.error(f"Authentication failed: {e}")
            return False
    
    def _get_random_hashtag(self, category: str = 'general') -> str:
        """Get random hashtag from category."""
        import random
        hashtags = self.HASHTAGS.get(category, self.HASHTAGS['general'])
        return random.choice(hashtags)
    
    def generate_tweet(self, content_type: str = 'business_update',
                      context: Dict = None) -> str:
        """
        Generate tweet from template.
        
        Args:
            content_type: Type of tweet
            context: Context dictionary for template variables
            
        Returns:
            Generated tweet content (max 280 chars)
        """
        template = self.TEMPLATES.get(content_type, self.TEMPLATES['business_update'])
        
        # Default context
        if not context:
            context = {
                'content': 'Check out our latest updates!',
                'point1': 'Growing our team',
                'point2': 'Expanding services',
                'hashtag1': self._get_random_hashtag('business'),
                'hashtag2': self._get_random_hashtag('growth'),
                'hashtag': self._get_random_hashtag('business'),
                'announcement': 'New service launch',
                'reason1': 'Better solutions',
                'reason2': 'More value',
                'tip_content': 'Always follow up with clients within 24 hours',
                'topic': 'industry trends',
                'milestone_content': 'Reached 1000 followers!',
                'result': 'amazing results',
                'challenge': 'low engagement',
                'solution': 'strategic content plan',
                'outcome': '300% increase in interactions'
            }
        
        # Fill template
        try:
            tweet = template.format(**context)
        except KeyError as e:
            self.logger.warning(f"Missing template variable: {e}")
            context[str(e).strip("'")] = f"[{str(e).strip("'")}]"
            tweet = template.format(**context)
        
        # Ensure tweet is within Twitter limits (280 characters)
        if len(tweet) > 280:
            tweet = tweet[:277] + '...'
        
        self.logger.info(f"Generated {content_type} tweet ({len(tweet)} chars)")
        return tweet
    
    def generate_from_vault(self) -> Optional[str]:
        """
        Generate tweet from vault business updates.
        
        Returns:
            Generated tweet or None
        """
        try:
            # Look for recent business updates
            done_folder = self.vault_path / 'Done'
            recent_files = []
            
            if done_folder.exists():
                now = datetime.now()
                for file in done_folder.rglob('*.md'):
                    mtime = datetime.fromtimestamp(file.stat().st_mtime)
                    if (now - mtime).days <= 7:
                        recent_files.append(file)
            
            if not recent_files:
                self.logger.info("No recent business updates found")
                return self.generate_tweet('business_update', {
                    'content': 'Another productive week!',
                    'point1': 'Completed projects',
                    'point2': 'Happy clients',
                    'hashtag1': 'Business',
                    'hashtag2': 'Success'
                })
            
            # Use most recent file for context
            recent_file = recent_files[0]
            post_content = f"Completed: {recent_file.stem.replace('_', ' ').title()}"
            
            return self.generate_tweet('business_update', {
                'content': post_content,
                'point1': 'Quality delivery',
                'point2': 'Client satisfaction',
                'hashtag1': 'Business',
                'hashtag2': 'Success'
            })
            
        except Exception as e:
            self.logger.error(f"Error generating from vault: {e}")
            return None
    
    def create_approval_file(self, tweet_content: str, 
                            is_thread: bool = False,
                            scheduled_time: datetime = None) -> Optional[Path]:
        """
        Create approval file for tweet.
        
        Args:
            tweet_content: Tweet content
            is_thread: Is this a thread
            scheduled_time: Optional scheduled post time
            
        Returns:
            Path to approval file or None
        """
        try:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            scheduled_str = scheduled_time.isoformat() if scheduled_time else 'Immediate'
            thread_status = 'Yes' if is_thread else 'No'
            
            content = f"""---
type: social_media_post
platform: Twitter/X
content: |
{chr(10).join('  ' + line for line in tweet_content.split(chr(10)))}
created: {datetime.now().isoformat()}
scheduled: {scheduled_str}
is_thread: {thread_status}
character_count: {len(tweet_content)}
status: pending_approval
---

## Tweet Preview

```
{tweet_content}
```

## Details

- **Platform**: Twitter/X
- **Character Count**: {len(tweet_content)}/280
- **Is Thread**: {thread_status}
- **Scheduled**: {scheduled_str}

## To Approve

Move this file to /Approved folder.

## To Reject

Move this file to /Rejected folder.

## Questions

Add comments below for clarification.
"""
            
            filepath = self.pending_approval / f"TWITTER_{timestamp}.md"
            filepath.write_text(content, encoding='utf-8')
            
            self.logger.info(f"Created approval file: {filepath.name}")
            self._log_action('approval_created', filepath, tweet_content)
            
            return filepath
            
        except Exception as e:
            self.logger.error(f"Error creating approval file: {e}")
            return None
    
    def post_tweet(self, tweet_content: str) -> Optional[str]:
        """
        Post tweet to Twitter.
        
        Args:
            tweet_content: Tweet content
            
        Returns:
            Tweet ID or None
        """
        try:
            self.logger.info(f"Posting tweet ({len(tweet_content)} chars)")
            
            # Post tweet using API v2
            response = self.client.create_tweet(text=tweet_content)
            
            if response and response.data:
                tweet_id = response.data['id']
                self.logger.info(f"Tweet posted successfully! ID: {tweet_id}")
                return tweet_id
            else:
                self.logger.error(f"Tweet post failed: {response}")
                return None
                
        except Exception as e:
            self.logger.error(f"Error posting tweet: {e}")
            return None
    
    def post_thread(self, tweets: List[str]) -> List[str]:
        """
        Post a thread of connected tweets.
        
        Args:
            tweets: List of tweet contents
            
        Returns:
            List of posted tweet IDs
        """
        try:
            tweet_ids = []
            previous_tweet_id = None
            
            for i, tweet_content in enumerate(tweets):
                # First tweet
                if i == 0:
                    response = self.client.create_tweet(text=tweet_content)
                    if response and response.data:
                        previous_tweet_id = response.data['id']
                        tweet_ids.append(previous_tweet_id)
                else:
                    # Reply to previous tweet
                    response = self.client.create_tweet(
                        text=tweet_content,
                        in_reply_to_tweet_id=previous_tweet_id
                    )
                    if response and response.data:
                        previous_tweet_id = response.data['id']
                        tweet_ids.append(previous_tweet_id)
            
            self.logger.info(f"Thread posted successfully! {len(tweet_ids)} tweets")
            return tweet_ids
            
        except Exception as e:
            self.logger.error(f"Error posting thread: {e}")
            return []
    
    def _archive_post(self, content: str, tweet_id: str, is_thread: bool = False):
        """Archive posted content."""
        try:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            archive_file = self.done / f"tweet_{timestamp}.md"
            
            archive_content = f"""---
platform: Twitter/X
posted: {datetime.now().isoformat()}
tweet_id: {tweet_id}
is_thread: {is_thread}
status: posted
---

## Content

```
{content}
```

## Metrics

_Add engagement metrics here later_
"""
            archive_file.write_text(archive_content, encoding='utf-8')
            self.logger.info(f"Archived post to {archive_file.name}")
            
        except Exception as e:
            self.logger.error(f"Error archiving post: {e}")
    
    def _log_action(self, action_type: str, filepath: Path, content: str):
        """Create audit log entry."""
        try:
            log_file = self.logs_dir / f"{datetime.now().strftime('%Y-%m-%d')}.json"
            
            if log_file.exists():
                logs = json.loads(log_file.read_text())
            else:
                logs = []
            
            entry = {
                "timestamp": datetime.now().isoformat(),
                "action_type": action_type,
                "actor": "twitter_poster",
                "target": "Twitter/X",
                "parameters": {
                    "content_preview": content[:100],
                    "file": str(filepath)
                },
                "result": "success"
            }
            
            logs.append(entry)
            log_file.write_text(json.dumps(logs, indent=2))
            
        except Exception as e:
            self.logger.error(f"Error logging action: {e}")
    
    def check_approvals(self) -> List[Path]:
        """Check for approved tweets."""
        approved_files = []
        
        if self.approved.exists():
            for file in self.approved.glob('TWITTER_*.md'):
                approved_files.append(file)
        
        if approved_files:
            self.logger.info(f"Found {len(approved_files)} approved tweets")
        
        return approved_files
    
    def process_approvals(self):
        """Process approved tweets and post to Twitter."""
        approved_files = self.check_approvals()
        
        for filepath in approved_files:
            try:
                content = filepath.read_text(encoding='utf-8')
                
                # Extract tweet content
                if 'content: |' in content:
                    lines = content.split('\n')
                    tweet_lines = []
                    in_content = False
                    
                    for line in lines:
                        if 'content: |' in line:
                            in_content = True
                            continue
                        if in_content:
                            if line.startswith('  '):
                                tweet_lines.append(line[2:])
                            elif line.strip() and not line.startswith(' '):
                                break
                    
                    tweet_content = '\n'.join(tweet_lines)
                    
                    # Check if thread
                    is_thread = 'is_thread: Yes' in content
                    
                    # Post to Twitter
                    if is_thread:
                        tweets = tweet_content.split('\n\n')
                        tweet_ids = self.post_thread(tweets)
                        success = len(tweet_ids) > 0
                    else:
                        tweet_id = self.post_tweet(tweet_content)
                        success = tweet_id is not None
                    
                    if success:
                        # Move to Done
                        done_file = self.done / filepath.name
                        filepath.rename(done_file)
                        self.logger.info(f"Posted and archived: {filepath.name}")
                    else:
                        self.logger.error(f"Failed to post: {filepath.name}")
                        
            except Exception as e:
                self.logger.error(f"Error processing approval: {e}")
    
    def generate_summary(self, days: int = 7) -> Optional[Path]:
        """
        Generate Twitter activity summary.
        
        Args:
            days: Number of days to summarize
            
        Returns:
            Path to summary file or None
        """
        try:
            if not self.client:
                self.logger.error("Not authenticated with Twitter")
                return None
            
            # Get tweets from last N days
            end_time = datetime.now()
            start_time = end_time - timedelta(days=days)
            
            # Fetch user tweets
            tweets = self.client.get_users_tweets(
                id=self.user_id,
                start_time=start_time.isoformat(),
                end_time=end_time.isoformat(),
                max_results=100,
                tweet_fields=['created_at', 'public_metrics', 'text']
            )
            
            # Calculate metrics
            total_tweets = 0
            total_likes = 0
            total_retweets = 0
            total_replies = 0
            top_tweets = []
            
            if tweets and tweets.data:
                for tweet in tweets.data:
                    total_tweets += 1
                    metrics = tweet.public_metrics
                    total_likes += metrics.get('like_count', 0)
                    total_retweets += metrics.get('retweet_count', 0)
                    total_replies += metrics.get('reply_count', 0)
                    
                    top_tweets.append({
                        'text': tweet.text[:100],
                        'likes': metrics.get('like_count', 0),
                        'retweets': metrics.get('retweet_count', 0)
                    })
            
            # Sort top tweets
            top_tweets.sort(key=lambda x: x['likes'], reverse=True)
            top_tweets = top_tweets[:5]
            
            # Generate summary
            summary = f"""---
generated: {datetime.now().isoformat()}
period: {(end_time - timedelta(days=days)).strftime('%Y-%m-%d')} to {end_time.strftime('%Y-%m-%d')}
platform: Twitter/X
days: {days}
---

# Twitter Summary ({days} Days)

## Metrics

| Metric | Total |
|--------|-------|
| Tweets | {total_tweets} |
| Likes | {total_likes} |
| Retweets | {total_retweets} |
| Replies | {total_replies} |

## Top Tweets

"""
            
            for i, tweet in enumerate(top_tweets, 1):
                summary += f"{i}. \"{tweet['text']}...\" - {tweet['likes']} likes, {tweet['retweets']} retweets\n"
            
            summary += f"""
## Recommendations

- {'Post more frequently' if total_tweets < 5 else 'Maintain current posting frequency'}
- {'Increase engagement with replies' if total_replies < 10 else 'Good engagement level'}
- Best performing content: {top_tweets[0]['text'] if top_tweets else 'N/A'}

---
*Generated by AI Employee Twitter Skill*
"""
            
            # Save summary
            summary_file = self.briefings / f"twitter_summary_{datetime.now().strftime('%Y%m%d')}.md"
            summary_file.write_text(summary, encoding='utf-8')
            
            self.logger.info(f"Generated summary: {summary_file.name}")
            return summary_file
            
        except Exception as e:
            self.logger.error(f"Error generating summary: {e}")
            return None
    
    def test_connection(self) -> bool:
        """Test Twitter API connection."""
        try:
            if not self.client:
                return False
            
            me = self.client.get_me()
            if me and me.data:
                self.logger.info(f"Connected to Twitter as: @{me.data.username}")
                return True
            return False
            
        except Exception as e:
            self.logger.error(f"Connection test failed: {e}")
            return False
    
    def run(self, once: bool = False):
        """
        Run the Twitter poster.
        
        Args:
            once: If True, run once and exit
        """
        self.logger.info("Starting Twitter Poster")
        
        try:
            while True:
                # Generate and post new content
                if not once:
                    tweet_content = self.generate_from_vault()
                    
                    if tweet_content:
                        # Create approval file
                        self.create_approval_file(tweet_content)
                    
                    # Process approvals
                    self.process_approvals()
                
                if once:
                    break
                
                # Wait 2 hours between posts
                self.logger.info("Sleeping for 2 hours")
                time.sleep(7200)
                
        except KeyboardInterrupt:
            self.logger.info("Twitter Poster stopped by user")
        except Exception as e:
            self.logger.error(f"Poster error: {e}")


def main():
    """Main entry point."""
    import argparse
    
    parser = argparse.ArgumentParser(description='Twitter/X Poster for AI Employee')
    parser.add_argument('--vault', default=str(Path(__file__).parent.parent),
                       help='Path to vault folder')
    parser.add_argument('--credentials', default=None,
                       help='Path to credentials folder')
    parser.add_argument('--tweet', type=str, help='Tweet content directly')
    parser.add_argument('--thread', type=str, nargs='+', help='Thread tweet contents')
    parser.add_argument('--generate-summary', type=int, metavar='DAYS',
                       help='Generate summary for last N days')
    parser.add_argument('--auto-post', action='store_true',
                       help='Auto-post without approval')
    parser.add_argument('--once', action='store_true',
                       help='Run once and exit')
    parser.add_argument('--test-connection', action='store_true',
                       help='Test Twitter connection')
    parser.add_argument('--test-generate', action='store_true',
                       help='Test tweet generation')
    
    args = parser.parse_args()
    
    # Create poster
    poster = TwitterPoster(
        vault_path=args.vault,
        credentials_dir=args.credentials,
        auto_post=args.auto_post
    )
    
    if args.test_connection:
        print("Testing Twitter connection...")
        if poster.test_connection():
            print("✓ Connection successful")
        else:
            print("✗ Connection failed")
        return
    
    if args.test_generate:
        print("Testing tweet generation...")
        tweet = poster.generate_from_vault()
        if tweet:
            print("\nGenerated Tweet:\n")
            print(tweet)
            print(f"\nCharacter count: {len(tweet)}/280")
        else:
            print("Failed to generate tweet")
        return
    
    if args.tweet:
        # Direct tweet
        if args.auto_post:
            poster.post_tweet(args.tweet)
        else:
            poster.create_approval_file(args.tweet)
            print(f"Created approval file in Pending_Approval/")
        return
    
    if args.thread:
        # Post thread
        if args.auto_post:
            poster.post_thread(args.thread)
        else:
            thread_content = '\n\n'.join(args.thread)
            poster.create_approval_file(thread_content, is_thread=True)
            print(f"Created approval file in Pending_Approval/")
        return
    
    if args.generate_summary:
        summary = poster.generate_summary(days=args.generate_summary)
        if summary:
            print(f"Generated summary: {summary}")
        return
    
    # Run continuously
    poster.run(once=args.once)


if __name__ == '__main__':
    main()
