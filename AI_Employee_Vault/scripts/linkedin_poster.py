"""
LinkedIn Poster - Auto-post business updates to LinkedIn
Uses LinkedIn API or Playwright for posting
Creates approval files for sensitive content
"""

import os
import sys
import time
import logging
import json
import random
from pathlib import Path
from datetime import datetime, timedelta
from typing import List, Dict, Optional, Tuple

try:
    import requests
except ImportError:
    os.system('pip install requests')
    import requests

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    os.system('pip install playwright')
    os.system('playwright install chromium')
    from playwright.sync_api import sync_playwright


class LinkedInPoster:
    """Post business updates to LinkedIn automatically."""
    
    # Post templates
    TEMPLATES = {
        'business_update': """🎉 Business Update

{content}

Key highlights:
✅ {highlight1}
✅ {highlight2}

#BusinessGrowth #Success #{hashtag}""",
        
        'lead_generation': """💡 Are you struggling with {problem}?

We help businesses like yours solve this exact challenge.

Here's how we can help:
→ {solution1}
→ {solution2}

DM us to learn more!

#BusinessSolutions #{hashtag} #Growth""",
        
        'client_success': """🌟 Client Success Story

Just helped a client achieve {result}!

The challenge: {challenge}
The solution: {solution}
The result: {outcome}

Ready for similar results? Let's talk!

#ClientSuccess #Results #{hashtag}""",
        
        'tip': """💡 Quick Tip

{tip_content}

Save this for later! 📌

#Tip #{hashtag} #BusinessTips""",
        
        'milestone': """🎯 Milestone Alert!

{milestone_content}

Thank you to everyone who made this possible! 🙏

#Milestone #Achievement #{hashtag}"""
    }
    
    # Hashtags by industry
    HASHTAGS = {
        'tech': ['Technology', 'Innovation', 'DigitalTransformation', 'AI', 'Software'],
        'business': ['Business', 'Entrepreneurship', 'Leadership', 'Strategy', 'Growth'],
        'consulting': ['Consulting', 'BusinessStrategy', 'Advisory', 'ProfessionalServices'],
        'general': ['Business', 'Success', 'Growth', 'Entrepreneurship', 'Networking']
    }
    
    def __init__(self, vault_path: str, credentials_dir: str = None, 
                 auto_post: bool = False):
        """
        Initialize LinkedIn Poster.
        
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
        self.done = self.vault_path / 'Done' / 'social' / 'linkedin'
        self.logs_dir = self.vault_path / 'Logs'
        self.accounting = self.vault_path / 'Accounting'
        
        # Ensure directories exist
        for dir_path in [self.pending_approval, self.approved, self.done, self.logs_dir]:
            dir_path.mkdir(parents=True, exist_ok=True)
        
        # Setup logging
        self._setup_logging()
        
        # Credentials
        self.credentials = None
        self.access_token = None
        
        # Load credentials
        self._load_credentials()
    
    def _setup_logging(self):
        """Setup logging to file and console."""
        log_file = self.logs_dir / 'linkedin_poster.log'
        
        # Create logger
        self.logger = logging.getLogger('LinkedInPoster')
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
        """Load LinkedIn credentials."""
        try:
            creds_path = self.credentials_dir / 'linkedin_credentials.json'
            if creds_path.exists():
                self.credentials = json.loads(creds_path.read_text())
                self.logger.info("Loaded LinkedIn credentials")
            else:
                self.logger.warning("LinkedIn credentials not found")
        except Exception as e:
            self.logger.error(f"Error loading credentials: {e}")
    
    def _get_random_hashtag(self, category: str = 'general') -> str:
        """Get random hashtag from category."""
        hashtags = self.HASHTAGS.get(category, self.HASHTAGS['general'])
        return random.choice(hashtags)
    
    def generate_post(self, content_type: str = 'business_update', 
                     context: Dict = None) -> str:
        """
        Generate LinkedIn post from template.
        
        Args:
            content_type: Type of post (business_update, lead_generation, etc.)
            context: Context dictionary for template variables
            
        Returns:
            Generated post content
        """
        template = self.TEMPLATES.get(content_type, self.TEMPLATES['business_update'])
        
        # Default context
        if not context:
            context = {
                'content': 'Check out our latest updates!',
                'highlight1': 'Growing our team',
                'highlight2': 'Expanding services',
                'hashtag': self._get_random_hashtag()
            }
        
        # Fill template
        try:
            post = template.format(**context)
        except KeyError as e:
            self.logger.warning(f"Missing template variable: {e}")
            # Use default value
            context[str(e).strip("'")] = f"[{str(e).strip("'")}]"
            post = template.format(**context)
        
        # Ensure post is within LinkedIn limits (3000 characters)
        if len(post) > 3000:
            post = post[:2997] + '...'
        
        self.logger.info(f"Generated {content_type} post ({len(post)} chars)")
        return post
    
    def generate_from_vault(self) -> Optional[str]:
        """
        Generate post from vault business updates.
        
        Returns:
            Generated post content or None
        """
        try:
            # Look for recent business updates
            done_folder = self.vault_path / 'Done'
            recent_files = []
            
            if done_folder.exists():
                # Get files modified in last 7 days
                now = datetime.now()
                for file in done_folder.rglob('*.md'):
                    mtime = datetime.fromtimestamp(file.stat().st_mtime)
                    if (now - mtime).days <= 7:
                        recent_files.append(file)
            
            if not recent_files:
                self.logger.info("No recent business updates found")
                # Generate generic post
                return self.generate_post('business_update', {
                    'content': 'Another productive week in the books!',
                    'highlight1': 'Completed multiple client projects',
                    'highlight2': 'Continued business growth',
                    'hashtag': self._get_random_hashtag('business')
                })
            
            # Use most recent file for context
            recent_file = recent_files[0]
            content = recent_file.read_text(encoding='utf-8')
            
            # Extract key information
            post_content = f"Completed: {recent_file.stem.replace('_', ' ').title()}"
            
            return self.generate_post('business_update', {
                'content': post_content,
                'highlight1': 'Delivered quality work',
                'highlight2': 'Satisfied clients',
                'hashtag': self._get_random_hashtag('business')
            })
            
        except Exception as e:
            self.logger.error(f"Error generating from vault: {e}")
            return None
    
    def create_approval_file(self, post_content: str, 
                            scheduled_time: datetime = None) -> Optional[Path]:
        """
        Create approval file for post.
        
        Args:
            post_content: LinkedIn post content
            scheduled_time: Optional scheduled post time
            
        Returns:
            Path to approval file or None
        """
        try:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            scheduled_str = scheduled_time.isoformat() if scheduled_time else 'Immediate'
            
            content = f"""---
type: social_media_post
platform: LinkedIn
content: |
{chr(10).join('  ' + line for line in post_content.split(chr(10)))}
created: {datetime.now().isoformat()}
scheduled: {scheduled_str}
status: pending_approval
---

## Post Preview

```
{post_content}
```

## Details

- **Platform**: LinkedIn
- **Character Count**: {len(post_content)}
- **Scheduled**: {scheduled_str}

## To Approve

Move this file to /Approved folder.

## To Reject

Move this file to /Rejected folder.

## Questions

Add comments below for clarification.
"""
            
            filepath = self.pending_approval / f"LINKEDIN_{timestamp}.md"
            filepath.write_text(content, encoding='utf-8')
            
            self.logger.info(f"Created approval file: {filepath.name}")
            self._log_action('approval_created', filepath, post_content)
            
            return filepath
            
        except Exception as e:
            self.logger.error(f"Error creating approval file: {e}")
            return None
    
    def post_via_api(self, post_content: str) -> Optional[str]:
        """
        Post to LinkedIn via API.
        
        Args:
            post_content: Post content
            
        Returns:
            Post ID or None
        """
        try:
            if not self.credentials:
                self.logger.error("No LinkedIn credentials available")
                return None
            
            # LinkedIn API endpoint for sharing
            url = "https://api.linkedin.com/v2/shares"
            
            headers = {
                'Authorization': f"Bearer {self.access_token}",
                'Content-Type': 'application/json',
                'X-Restli-Protocol-Version': '2.0.0'
            }
            
            payload = {
                "owner": f"urn:li:person:ME",  # Current user
                "subject": "Business Update",
                "text": {
                    "text": post_content
                },
                "distribution": {
                    "feedDistribution": "MAIN_FEED",
                    "targetEntities": [],
                    "thirdPartyDistributionChannels": []
                }
            }
            
            response = requests.post(url, headers=headers, json=payload)
            
            if response.status_code == 201:
                post_id = response.json().get('id', 'unknown')
                self.logger.info(f"Posted to LinkedIn via API. Post ID: {post_id}")
                return post_id
            else:
                self.logger.error(f"API post failed: {response.status_code} - {response.text}")
                return None
                
        except Exception as e:
            self.logger.error(f"Error posting via API: {e}")
            return None
    
    def post_via_playwright(self, post_content: str) -> bool:
        """
        Post to LinkedIn via Playwright (fallback method).
        
        Args:
            post_content: Post content
            
        Returns:
            True if successful, False otherwise
        """
        try:
            self.logger.info("Posting via Playwright...")
            
            playwright = sync_playwright().start()
            
            # Launch browser
            browser = playwright.chromium.launch(headless=True)
            context = browser.new_context()
            page = context.new_page()
            
            # Navigate to LinkedIn
            page.goto('https://www.linkedin.com/feed/')
            
            # Wait for page to load
            page.wait_for_timeout(5000)
            
            # Find and click the post input
            try:
                # Click on "Start a post"
                page.click('button[aria-label="Start a post"]', timeout=10000)
                
                # Wait for post dialog
                page.wait_for_timeout(2000)
                
                # Find the text input and fill it
                textareas = page.query_selector_all('textarea')
                if textareas:
                    textareas[0].fill(post_content)
                    
                    # Wait a moment
                    page.wait_for_timeout(1000)
                    
                    # Click Post button
                    buttons = page.query_selector_all('button')
                    for button in buttons:
                        if 'Post' in button.inner_text():
                            button.click()
                            break
                    
                    page.wait_for_timeout(3000)
                    
                    self.logger.info("Post submitted via Playwright")
                    success = True
                else:
                    self.logger.error("Could not find text input")
                    success = False
                    
            except Exception as e:
                self.logger.error(f"Error during posting: {e}")
                success = False
            
            browser.close()
            playwright.stop()
            
            return success
            
        except Exception as e:
            self.logger.error(f"Playwright posting failed: {e}")
            return False
    
    def post(self, post_content: str, use_api: bool = True) -> bool:
        """
        Post content to LinkedIn.
        
        Args:
            post_content: Post content
            use_api: Try API first, fallback to Playwright
            
        Returns:
            True if successful
        """
        self.logger.info(f"Posting to LinkedIn ({len(post_content)} characters)")
        
        # Try API first
        if use_api and self.access_token:
            post_id = self.post_via_api(post_content)
            if post_id:
                self._archive_post(post_content, post_id)
                return True
        
        # Fallback to Playwright
        self.logger.info("Falling back to Playwright method")
        success = self.post_via_playwright(post_content)
        
        if success:
            self._archive_post(post_content, 'playwright')
        
        return success
    
    def _archive_post(self, content: str, post_id: str):
        """Archive posted content."""
        try:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            archive_file = self.done / f"post_{timestamp}.md"
            
            archive_content = f"""---
platform: LinkedIn
posted: {datetime.now().isoformat()}
post_id: {post_id}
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
                "actor": "linkedin_poster",
                "target": "LinkedIn",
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
        """Check for approved posts."""
        approved_files = []
        
        if self.approved.exists():
            for file in self.approved.glob('LINKEDIN_*.md'):
                approved_files.append(file)
        
        if approved_files:
            self.logger.info(f"Found {len(approved_files)} approved posts")
        
        return approved_files
    
    def process_approvals(self):
        """Process approved posts and post to LinkedIn."""
        approved_files = self.check_approvals()
        
        for filepath in approved_files:
            try:
                content = filepath.read_text(encoding='utf-8')
                
                # Extract post content
                if 'content: |' in content:
                    # Extract YAML multi-line content
                    lines = content.split('\n')
                    post_lines = []
                    in_content = False
                    
                    for line in lines:
                        if 'content: |' in line:
                            in_content = True
                            continue
                        if in_content:
                            if line.startswith('  '):
                                post_lines.append(line[2:])
                            elif line.strip() and not line.startswith(' '):
                                break
                    
                    post_content = '\n'.join(post_lines)
                    
                    # Post to LinkedIn
                    if self.post(post_content):
                        # Move to Done
                        done_file = self.done / filepath.name
                        filepath.rename(done_file)
                        self.logger.info(f"Posted and archived: {filepath.name}")
                    else:
                        self.logger.error(f"Failed to post: {filepath.name}")
                        
            except Exception as e:
                self.logger.error(f"Error processing approval: {e}")
    
    def test_connection(self) -> bool:
        """Test LinkedIn connection."""
        try:
            # Test by navigating to LinkedIn
            playwright = sync_playwright().start()
            browser = playwright.chromium.launch(headless=True)
            page = browser.new_page()
            page.goto('https://www.linkedin.com')
            title = page.title()
            browser.close()
            playwright.stop()
            
            self.logger.info(f"LinkedIn connection test successful: {title}")
            return True
            
        except Exception as e:
            self.logger.error(f"Connection test failed: {e}")
            return False
    
    def run(self, once: bool = False):
        """
        Run the LinkedIn poster.
        
        Args:
            once: If True, run once and exit
        """
        self.logger.info("Starting LinkedIn Poster")
        
        try:
            while True:
                # Generate and post new content
                if not once:
                    post_content = self.generate_from_vault()
                    
                    if post_content:
                        # Create approval file
                        self.create_approval_file(post_content)
                    
                    # Process approvals
                    self.process_approvals()
                
                if once:
                    break
                
                # Wait 1 hour between posts
                self.logger.info("Sleeping for 1 hour")
                time.sleep(3600)
                
        except KeyboardInterrupt:
            self.logger.info("LinkedIn Poster stopped by user")
        except Exception as e:
            self.logger.error(f"Poster error: {e}")


def main():
    """Main entry point."""
    import argparse
    
    parser = argparse.ArgumentParser(description='LinkedIn Poster for AI Employee')
    parser.add_argument('--vault', default=str(Path(__file__).parent.parent),
                       help='Path to vault folder')
    parser.add_argument('--credentials', default=None,
                       help='Path to credentials folder')
    parser.add_argument('--post', type=str, help='Post content directly')
    parser.add_argument('--generate-from-vault', action='store_true',
                       help='Generate post from vault content')
    parser.add_argument('--schedule', type=str, help='Schedule post for ISO datetime')
    parser.add_argument('--auto-post', action='store_true',
                       help='Auto-post without approval')
    parser.add_argument('--once', action='store_true',
                       help='Run once and exit')
    parser.add_argument('--test-connection', action='store_true',
                       help='Test LinkedIn connection')
    parser.add_argument('--test-generate', action='store_true',
                       help='Test post generation')
    
    args = parser.parse_args()
    
    # Create poster
    poster = LinkedInPoster(
        vault_path=args.vault,
        credentials_dir=args.credentials,
        auto_post=args.auto_post
    )
    
    if args.test_connection:
        print("Testing LinkedIn connection...")
        if poster.test_connection():
            print("✓ Connection successful")
        else:
            print("✗ Connection failed")
        return
    
    if args.test_generate:
        print("Testing post generation...")
        post = poster.generate_from_vault()
        if post:
            print("\nGenerated Post:\n")
            print(post)
        else:
            print("Failed to generate post")
        return
    
    if args.post:
        # Direct post
        if args.auto_post:
            poster.post(args.post)
        else:
            schedule_time = None
            if args.schedule:
                schedule_time = datetime.fromisoformat(args.schedule)
            poster.create_approval_file(args.post, schedule_time)
            print(f"Created approval file in Pending_Approval/")
        return
    
    if args.generate_from_vault:
        post = poster.generate_from_vault()
        if post:
            if args.auto_post:
                poster.post(post)
            else:
                poster.create_approval_file(post)
                print(f"Created approval file in Pending_Approval/")
        return
    
    # Run continuously
    poster.run(once=args.once)


if __name__ == '__main__':
    main()
