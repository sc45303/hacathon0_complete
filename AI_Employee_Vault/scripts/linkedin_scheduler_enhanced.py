"""
Enhanced LinkedIn Scheduler
- Daily automated posts
- Scheduled posts
- Manual immediate posts
- Qwen CLI integration
"""

import os
import sys
import time
import json
import logging
from pathlib import Path
from datetime import datetime, timedelta
from typing import Dict, List, Optional
import random

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))


class EnhancedLinkedInScheduler:
    """Enhanced LinkedIn Scheduler with daily posts and manual support."""

    # Post templates
    TEMPLATES = {
        'daily_insight': """🎯 Daily AI Insight - {date}

Today's insight: {content}

What are your thoughts on this?

#AI #Automation #DailyInsights #Innovation""",

        'business_update': """📈 Business Update

{content}

Key highlights:
✅ {highlight1}
✅ {highlight2}

#Business #Success #Growth""",

        'tip_post': """💡 Quick Tip

{tip_content}

Save this for later! 📌

#Tip #BusinessTips #Productivity""",

        'motivation': """🌟 Motivation Monday

{motivational_content}

Let's make this week count! 💪

#Motivation #MondayMotivation #Success""",

        'tech_trend': """🚀 Tech Trend Alert

{trend_content}

How is this impacting your work?

#Technology #Innovation #FutureOfWork"""
    }

    # Content ideas by category
    CONTENT_IDEAS = {
        'AI': [
            "AI is transforming how we work. Automation isn't about replacing humans—it's about amplifying human potential.",
            "The future of work is human + AI collaboration. What tasks have you automated?",
            "AI tools are becoming essential for productivity. Which AI tool changed your workflow?"
        ],
        'Automation': [
            "Automation isn't just for big companies. Small businesses can leverage it too!",
            "What's the first process you automated? Share your automation journey!",
            "Time saved through automation = time for creative thinking."
        ],
        'Productivity': [
            "The best productivity hack? Automate the repetitive, focus on the meaningful.",
            "Batch similar tasks together. Your brain will thank you!",
            "Morning routines set the tone for the entire day."
        ],
        'Business': [
            "Customer satisfaction starts with efficient processes.",
            "Innovation distinguishes leaders from followers.",
            "The best investment you can make is in your own skills."
        ]
    }

    def __init__(self, vault_path: str, config_path: str = None):
        self.vault_path = Path(vault_path)
        self.config_path = Path(config_path) if config_path else self.vault_path / 'LinkedIn' / 'config.json'

        # Folders
        self.scheduled_dir = self.vault_path / 'LinkedIn' / 'Scheduled'
        self.manual_dir = self.vault_path / 'LinkedIn' / 'Manual'
        self.posted_dir = self.vault_path / 'LinkedIn' / 'Posted'
        self.templates_dir = self.vault_path / 'LinkedIn' / 'Templates'
        self.logs_dir = self.vault_path / 'Logs'

        # Ensure directories exist
        for dir_path in [self.scheduled_dir, self.manual_dir, self.posted_dir,
                         self.templates_dir, self.logs_dir]:
            dir_path.mkdir(parents=True, exist_ok=True)

        # Load config
        self.config = self._load_config()

        # Setup logging
        self._setup_logging()

    def _load_config(self) -> Dict:
        """Load scheduler configuration."""
        if self.config_path.exists():
            with open(self.config_path, 'r', encoding='utf-8') as f:
                return json.load(f)

        # Default config
        return {
            'scheduler': {
                'enabled': True,
                'post_time': '09:00',
                'timezone': 'UTC',
                'auto_post': False,
                'require_approval': True
            },
            'content': {
                'topics': ['AI', 'Automation', 'Business', 'Productivity'],
                'hashtags': ['AI', 'Automation', 'Innovation', 'Business'],
                'templates': ['daily_insight', 'tip_post', 'business_update']
            }
        }

    def _setup_logging(self):
        """Setup logging."""
        log_file = self.logs_dir / 'linkedin_scheduler.log'

        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler()
            ]
        )

        self.logger = logging.getLogger('LinkedInScheduler')

    def _generate_daily_content(self, topic: str = None) -> str:
        """Generate daily post content."""
        if not topic:
            topic = random.choice(self.config.get('content', {}).get('topics', ['AI']))

        ideas = self.CONTENT_IDEAS.get(topic, self.CONTENT_IDEAS['AI'])
        return random.choice(ideas)

    def _create_scheduled_post(self, date: datetime, template: str = 'daily_insight') -> str:
        """Create a scheduled post file for a specific date."""
        try:
            # Generate content
            topic = random.choice(self.config.get('content', {}).get('topics', ['AI']))
            content = self._generate_daily_content(topic)

            # Format post
            if template == 'daily_insight':
                post_content = self.TEMPLATES['daily_insight'].format(
                    date=date.strftime('%B %d, %Y'),
                    content=content
                )
            elif template == 'tip_post':
                post_content = self.TEMPLATES['tip_post'].format(
                    tip_content=content
                )
            else:
                post_content = self.TEMPLATES['daily_insight'].format(
                    date=date.strftime('%B %d, %Y'),
                    content=content
                )

            # Create filename
            filename = f"{date.strftime('%Y-%m-%d')}_post.md"
            filepath = self.scheduled_dir / filename

            # Get scheduled time
            post_time = self.config.get('scheduler', {}).get('post_time', '09:00')

            # Create file
            file_content = f"""---
type: linkedin_scheduled
scheduled_for: {date.strftime('%Y-%m-%d')}T{post_time}:00
created: {datetime.now().isoformat()}
status: scheduled
template: {template}
topic: {topic}
auto_post: {str(self.config.get('scheduler', {}).get('auto_post', False)).lower()}
require_approval: {str(self.config.get('scheduler', {}).get('require_approval', True)).lower()}
---

# Scheduled LinkedIn Post

**Scheduled For:** {date.strftime('%B %d, %Y')} at {post_time}  
**Template:** {template}  
**Topic:** {topic}

---

## Post Content

{post_content}

---

## Execution Instructions

This post is scheduled for automatic publishing at the scheduled time.

**If auto_post is true:**
- System will publish automatically at scheduled time
- No approval needed

**If auto_post is false:**
- System will create draft in Pending_Approval/
- User must approve before publishing

---

## Status

- [ ] Published
- [ ] Moved to Posted/
- [ ] Logged

"""

            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(file_content)

            self.logger.info(f"Created scheduled post: {filename}")
            return filename

        except Exception as e:
            self.logger.error(f"Error creating scheduled post: {e}")
            return ""

    def create_weekly_schedule(self, start_date: datetime = None):
        """Create scheduled posts for the next 7 days."""
        if not start_date:
            start_date = datetime.now()

        templates = self.config.get('content', {}).get('templates', ['daily_insight'])

        self.logger.info(f"Creating weekly schedule starting {start_date.strftime('%Y-%m-%d')}")

        for i in range(7):
            date = start_date + timedelta(days=i)
            template = templates[i % len(templates)]
            self._create_scheduled_post(date, template)

        self.logger.info("Weekly schedule created")

    def create_manual_post(self, content: str, hashtags: List[str] = None,
                          priority: str = 'normal') -> str:
        """Create a manual post for immediate publishing."""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"manual_post_{timestamp}.md"
            filepath = self.manual_dir / filename

            if not hashtags:
                hashtags = self.config.get('content', {}).get('hashtags', ['AI', 'Automation'])

            hashtag_str = " ".join([f"#{tag}" for tag in hashtags])

            file_content = f"""---
type: linkedin_manual
created: {datetime.now().isoformat()}
status: pending
priority: {priority}
hashtags: {hashtags}
require_approval: true
---

# Manual LinkedIn Post

**Created:** {datetime.now().strftime('%Y-%m-%d %H:%M')}  
**Priority:** {priority}  
**Type:** Manual Immediate Post

---

## Post Content

{content}

{hashtag_str}

---

## Instructions

This is a manual post for immediate publishing.

**Workflow:**
1. Qwen will process this immediately
2. Create draft in Pending_Approval/ (if approval required)
3. User approves (moves to Approved/)
4. System publishes to LinkedIn
5. Move to Posted/

---

## Approval Required: YES

Move to Approved/ to publish immediately.

"""

            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(file_content)

            self.logger.info(f"Created manual post: {filename}")
            return filename

        except Exception as e:
            self.logger.error(f"Error creating manual post: {e}")
            return ""

    def check_scheduled_posts(self) -> List[Path]:
        """Check for posts ready to publish."""
        ready_posts = []
        now = datetime.now()

        if not self.scheduled_dir.exists():
            return []

        for filepath in self.scheduled_dir.glob('*.md'):
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()

                # Parse scheduled time
                if 'scheduled_for:' in content:
                    for line in content.split('\n'):
                        if 'scheduled_for:' in line:
                            scheduled_str = line.split(':')[1].strip()
                            scheduled_time = datetime.fromisoformat(scheduled_str)

                            if scheduled_time <= now:
                                ready_posts.append(filepath)
                            break

            except Exception as e:
                self.logger.error(f"Error checking post {filepath}: {e}")

        return ready_posts

    def process_manual_posts(self) -> List[Path]:
        """Get manual posts for processing."""
        manual_posts = []

        if not self.manual_dir.exists():
            return []

        for filepath in self.manual_dir.glob('*.md'):
            manual_posts.append(filepath)

        return manual_posts

    def move_to_posted(self, filepath: Path, post_url: str = None):
        """Move published post to Posted folder."""
        try:
            # Add post URL to file
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()

            if post_url and '[ ] Published' in content:
                # Update status
                content = content.replace('[ ] Published', '[x] Published')
                content = content.replace('[ ] Moved to Posted/', '[x] Moved to Posted/')
                content = content.replace('[ ] Logged', '[x] Logged')

                if 'Post URL:' not in content:
                    content = content.replace('## Status', f'## Status\n\n**Post URL:** {post_url}\n')

            # Move file
            dest = self.posted_dir / filepath.name
            filepath.rename(dest)

            # Write updated content
            with open(dest, 'w', encoding='utf-8') as f:
                f.write(content)

            self.logger.info(f"Moved post to Posted/: {filepath.name}")

        except Exception as e:
            self.logger.error(f"Error moving post: {e}")

    def run_scheduler(self, once: bool = False):
        """Run the LinkedIn scheduler."""
        self.logger.info("Starting LinkedIn Scheduler")

        # Create weekly schedule if needed
        self.create_weekly_schedule()

        try:
            while True:
                # Check scheduled posts
                ready_posts = self.check_scheduled_posts()

                for post_path in ready_posts:
                    self.logger.info(f"Post ready to publish: {post_path.name}")
                    # Move to Pending_Approval for processing
                    # (Approval workflow will handle publishing)
                    dest = self.vault_path / 'Pending_Approval' / post_path.name
                    post_path.rename(dest)
                    self.logger.info(f"Moved to Pending_Approval/: {post_path.name}")

                # Check manual posts
                manual_posts = self.process_manual_posts()

                for post_path in manual_posts:
                    self.logger.info(f"Manual post found: {post_path.name}")
                    # Move to Pending_Approval for processing
                    dest = self.vault_path / 'Pending_Approval' / post_path.name
                    post_path.rename(dest)
                    self.logger.info(f"Moved to Pending_Approval/: {post_path.name}")

                if once:
                    break

                # Check every minute
                time.sleep(60)

        except KeyboardInterrupt:
            self.logger.info("LinkedIn Scheduler stopped by user")
        except Exception as e:
            self.logger.error(f"Scheduler error: {e}")


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(description='Enhanced LinkedIn Scheduler')
    parser.add_argument('--vault', default=str(Path(__file__).parent.parent),
                       help='Path to vault folder')
    parser.add_argument('--config', default=None,
                       help='Path to config file')
    parser.add_argument('--create-weekly', action='store_true',
                       help='Create weekly schedule')
    parser.add_argument('--manual', type=str,
                       help='Create manual post with given content')
    parser.add_argument('--once', action='store_true',
                       help='Run once and exit')
    parser.add_argument('--continuous', action='store_true',
                       help='Run continuously')

    args = parser.parse_args()

    scheduler = EnhancedLinkedInScheduler(
        vault_path=args.vault,
        config_path=args.config
    )

    if args.create_weekly:
        scheduler.create_weekly_schedule()
        print("Weekly schedule created!")
        return

    if args.manual:
        filename = scheduler.create_manual_post(args.manual)
        print(f"Manual post created: {filename}")
        print("Move to Pending_Approval/ to publish")
        return

    if args.continuous:
        scheduler.run_scheduler()
    else:
        scheduler.run_scheduler(once=True)


if __name__ == '__main__':
    main()
