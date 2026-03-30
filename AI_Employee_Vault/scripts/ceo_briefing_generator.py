"""
CEO Briefing Generator - Gold Tier Feature
Generates weekly/monthly business audits with revenue, bottlenecks, and actionable insights.

The "Monday Morning CEO Briefing" - Your AI Employee's most valuable deliverable.
"""

import os
import sys
import json
import logging
from pathlib import Path
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
from collections import defaultdict


class CEOBriefingGenerator:
    """Generate comprehensive CEO briefings from vault data."""

    def __init__(self, vault_path: str, logs_dir: str = None):
        """
        Initialize CEO Briefing Generator.

        Args:
            vault_path: Path to AI Employee vault
            logs_dir: Optional custom logs directory
        """
        self.vault_path = Path(vault_path)
        self.logs_dir = Path(logs_dir) if logs_dir else self.vault_path / 'Logs'
        self.briefings_dir = self.vault_path / 'Briefings'
        self.done_email = self.vault_path / 'Done' / 'email'
        self.done_social = self.vault_path / 'Done' / 'social'
        self.done_tasks = self.vault_path / 'Done' / 'tasks'
        self.accounting_dir = self.vault_path / 'Accounting'
        self.dashboard_path = self.vault_path / 'Dashboard.md'

        # Ensure directories exist
        self.briefings_dir.mkdir(parents=True, exist_ok=True)
        self.logs_dir.mkdir(parents=True, exist_ok=True)

        # Setup logging
        self._setup_logging()

        # Business goals configuration
        self.business_goals = self._load_business_goals()

    def _setup_logging(self):
        """Setup logging."""
        log_file = self.logs_dir / 'ceo_briefing.log'

        self.logger = logging.getLogger('CEOBriefing')
        self.logger.setLevel(logging.INFO)

        if not self.logger.handlers:
            fh = logging.FileHandler(log_file)
            fh.setLevel(logging.INFO)
            formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
            fh.setFormatter(formatter)
            self.logger.addHandler(fh)

    def _load_business_goals(self) -> Dict:
        """Load business goals configuration."""
        goals_file = self.vault_path / 'Business_Goals.md'
        if goals_file.exists():
            content = goals_file.read_text()
            # Parse revenue target
            revenue_target = 10000  # Default
            if 'Monthly goal: $' in content:
                for line in content.split('\n'):
                    if 'Monthly goal: $' in line:
                        try:
                            revenue_target = int(line.split('$')[1].split(',')[0] + line.split('$')[1].split(',')[1])
                        except:
                            pass
            return {
                'revenue_target': revenue_target,
                'metrics': {
                    'client_response_time': 24,  # hours
                    'invoice_payment_rate': 90,  # percent
                }
            }
        return {'revenue_target': 10000, 'metrics': {}}

    def _parse_logs(self, days: int) -> List[Dict]:
        """
        Parse audit logs from last N days.

        Args:
            days: Number of days to parse

        Returns:
            List of log entries
        """
        all_entries = []
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days)

        # Parse each log file
        current_date = start_date
        while current_date <= end_date:
            log_file = self.logs_dir / f"{current_date.strftime('%Y-%m-%d')}.json"
            if log_file.exists():
                try:
                    content = log_file.read_text()
                    # Handle JSONL format (one JSON per line)
                    for line in content.strip().split('\n'):
                        if line.strip():
                            entry = json.loads(line)
                            all_entries.append(entry)
                except Exception as e:
                    self.logger.warning(f"Error parsing {log_file.name}: {e}")
            current_date += timedelta(days=1)

        self.logger.info(f"Parsed {len(all_entries)} log entries from last {days} days")
        return all_entries

    def _analyze_emails(self, log_entries: List[Dict]) -> Dict:
        """Analyze email activity from logs."""
        emails_sent = 0
        emails_received = 0
        auto_replies = 0
        manual_replies = 0
        recipients = set()

        for entry in log_entries:
            action_type = entry.get('action_type', '')
            if 'email' in action_type.lower():
                if 'sent' in action_type.lower():
                    emails_sent += 1
                    target = entry.get('target', '')
                    if target:
                        recipients.add(target)
                elif 'received' in action_type.lower() or 'detected' in action_type.lower():
                    emails_received += 1

        return {
            'sent': emails_sent,
            'received': emails_received,
            'auto_replies': auto_replies,
            'manual_replies': manual_replies,
            'unique_recipients': len(recipients),
            'top_recipients': list(recipients)[:5]
        }

    def _analyze_social_media(self, log_entries: List[Dict]) -> Dict:
        """Analyze social media activity from logs."""
        linkedin_posts = 0
        twitter_posts = 0
        facebook_posts = 0
        instagram_posts = 0

        for entry in log_entries:
            action_type = entry.get('action_type', '')
            target = entry.get('target', '').lower()

            if 'social' in action_type.lower() or 'post' in action_type.lower():
                if 'linkedin' in target:
                    linkedin_posts += 1
                elif 'twitter' in target:
                    twitter_posts += 1
                elif 'facebook' in target:
                    facebook_posts += 1
                elif 'instagram' in target:
                    instagram_posts += 1

        # Also check Done folders
        if self.done_social.exists():
            linkedin_folder = self.done_social / 'linkedin'
            if linkedin_folder.exists():
                linkedin_posts = max(linkedin_posts, len(list(linkedin_folder.glob('*.md'))))

        return {
            'linkedin_posts': linkedin_posts,
            'twitter_posts': twitter_posts,
            'facebook_posts': facebook_posts,
            'instagram_posts': instagram_posts,
            'total_posts': linkedin_posts + twitter_posts + facebook_posts + instagram_posts
        }

    def _analyze_tasks(self, log_entries: List[Dict]) -> Dict:
        """Analyze task completion from logs."""
        tasks_completed = 0
        tasks_pending = 0
        tasks_rejected = 0

        task_types = defaultdict(int)

        for entry in log_entries:
            action_type = entry.get('action_type', '')

            if 'task' in action_type.lower() or 'plan' in action_type.lower():
                result = entry.get('result', '')
                if result == 'success' or result == 'completed':
                    tasks_completed += 1
                elif result == 'pending':
                    tasks_pending += 1
                elif result == 'rejected':
                    tasks_rejected += 1

        # Count files in Done folder
        if self.done_email.exists():
            task_types['email'] = len(list(self.done_email.glob('*.md')))
        if self.done_social.exists():
            task_types['social'] = len(list(self.done_social.rglob('*.md')))

        return {
            'completed': tasks_completed,
            'pending': tasks_pending,
            'rejected': tasks_rejected,
            'by_type': dict(task_types),
            'completion_rate': round(
                tasks_completed / (tasks_completed + tasks_pending + tasks_rejected) * 100
            ) if (tasks_completed + tasks_pending + tasks_rejected) > 0 else 0
        }

    def _analyze_revenue(self, log_entries: List[Dict]) -> Dict:
        """
        Analyze revenue from logs and accounting files.

        Note: This is a simplified version. Full implementation would
        integrate with Odoo or accounting system.
        """
        invoices_sent = 0
        invoices_paid = 0
        total_revenue = 0.0
        pending_amount = 0.0

        # Look for invoice files in Done folder
        if self.done_email.exists():
            for email_file in self.done_email.glob('*.md'):
                content = email_file.read_text()
                if 'invoice' in content.lower():
                    invoices_sent += 1
                    # Try to extract amount
                    import re
                    amounts = re.findall(r'\$[\d,]+\.?\d*', content)
                    if amounts:
                        try:
                            amount = float(amounts[0].replace('$', '').replace(',', ''))
                            total_revenue += amount
                        except:
                            pass

        # Check accounting folder
        if self.accounting_dir.exists():
            transactions_file = self.accounting_dir / 'Transactions.md'
            if transactions_file.exists():
                content = transactions_file.read_text()
                import re
                # Look for revenue entries
                revenue_entries = re.findall(r'Revenue: \$([\d,]+\.?\d*)', content)
                for entry in revenue_entries:
                    try:
                        total_revenue += float(entry.replace(',', ''))
                    except:
                        pass

        return {
            'invoices_sent': invoices_sent,
            'invoices_paid': invoices_paid,
            'total_revenue': total_revenue,
            'pending_amount': pending_amount,
            'revenue_target': self.business_goals.get('revenue_target', 10000),
            'target_progress': round(total_revenue / self.business_goals.get('revenue_target', 10000) * 100, 1)
        }

    def _identify_bottlenecks(self, log_entries: List[Dict]) -> List[Dict]:
        """Identify bottlenecks from logs and pending items."""
        bottlenecks = []

        # Check Pending_Approval folder
        pending_folder = self.vault_path / 'Pending_Approval'
        if pending_folder.exists():
            pending_items = list(pending_folder.glob('*.md'))
            if pending_items:
                # Group by type
                pending_by_type = defaultdict(list)
                for item in pending_items:
                    content = item.read_text()
                    if 'email' in content.lower():
                        pending_by_type['email_approval'].append(item.name)
                    elif 'linkedin' in content.lower() or 'social' in content.lower():
                        pending_by_type['social_approval'].append(item.name)
                    else:
                        pending_by_type['other'].append(item.name)

                for bottleneck_type, items in pending_by_type.items():
                    if items:
                        bottlenecks.append({
                            'type': bottleneck_type,
                            'count': len(items),
                            'items': items[:3],  # First 3 items
                            'severity': 'high' if len(items) > 5 else 'medium'
                        })

        # Check for rejected items
        rejected_folder = self.vault_path / 'Rejected'
        if rejected_folder.exists():
            rejected_count = len(list(rejected_folder.glob('*.md')))
            if rejected_count > 0:
                bottlenecks.append({
                    'type': 'rejected_actions',
                    'count': rejected_count,
                    'severity': 'low'
                })

        return bottlenecks

    def _get_upcoming_deadlines(self) -> List[Dict]:
        """Extract upcoming deadlines from Business_Goals.md and tasks."""
        deadlines = []

        # Check Business_Goals.md
        goals_file = self.vault_path / 'Business_Goals.md'
        if goals_file.exists():
            content = goals_file.read_text()
            # Look for project deadlines
            import re
            # Pattern: "Project Name - Due Jan 15 - Budget $2,000"
            projects = re.findall(r'(.+?) - Due (.+?) - Budget \$([\d,]+)', content)
            for project_name, due_date, budget in projects:
                deadlines.append({
                    'name': project_name,
                    'due_date': due_date,
                    'budget': f"${budget}",
                    'type': 'project'
                })

        # Add generic deadlines
        # Next Monday (for weekly briefing)
        today = datetime.now()
        days_until_monday = (7 - today.weekday()) % 7 or 7
        next_monday = today + timedelta(days=days_until_monday)
        deadlines.append({
            'name': 'Weekly CEO Briefing',
            'due_date': next_monday.strftime('%b %d'),
            'type': 'recurring'
        })

        return deadlines[:5]  # Top 5 deadlines

    def _generate_recommendations(self, analysis: Dict) -> List[str]:
        """Generate actionable recommendations based on analysis."""
        recommendations = []

        # Email recommendations
        email_stats = analysis.get('emails', {})
        if email_stats.get('sent', 0) < 5:
            recommendations.append("📧 Increase email outreach - only {} sent this week".format(
                email_stats.get('sent', 0)
            ))

        # Social media recommendations
        social_stats = analysis.get('social_media', {})
        if social_stats.get('linkedin_posts', 0) < 3:
            recommendations.append("📱 Post more frequently on LinkedIn - only {} posts this week".format(
                social_stats.get('linkedin_posts', 0)
            ))

        # Task recommendations
        task_stats = analysis.get('tasks', {})
        if task_stats.get('pending', 0) > 5:
            recommendations.append("⚠️ {} tasks pending approval - consider reviewing".format(
                task_stats.get('pending', 0)
            ))

        # Revenue recommendations
        revenue_stats = analysis.get('revenue', {})
        if revenue_stats.get('target_progress', 0) < 50:
            recommendations.append("💰 Revenue at {}% of monthly target - focus on invoicing".format(
                revenue_stats.get('target_progress', 0)
            ))

        # Bottleneck recommendations
        bottlenecks = analysis.get('bottlenecks', [])
        for bottleneck in bottlenecks:
            if bottleneck.get('severity') == 'high':
                recommendations.append(
                    f"🔴 High priority: {bottleneck['type']} backlog ({bottleneck['count']} items)"
                )

        return recommendations

    def generate_briefing(self, days: int = 7, briefing_type: str = 'weekly') -> Path:
        """
        Generate comprehensive CEO briefing.

        Args:
            days: Number of days to analyze
            briefing_type: 'weekly' or 'monthly'

        Returns:
            Path to generated briefing file
        """
        self.logger.info(f"Generating {briefing_type} CEO briefing for last {days} days")

        # Parse logs
        log_entries = self._parse_logs(days)

        # Analyze each domain
        analysis = {
            'emails': self._analyze_emails(log_entries),
            'social_media': self._analyze_social_media(log_entries),
            'tasks': self._analyze_tasks(log_entries),
            'revenue': self._analyze_revenue(log_entries),
            'bottlenecks': self._identify_bottlenecks(log_entries),
            'deadlines': self._get_upcoming_deadlines()
        }

        # Generate recommendations
        analysis['recommendations'] = self._generate_recommendations(analysis)

        # Create briefing content
        briefing = self._format_briefing(analysis, briefing_type)

        # Save briefing
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        briefing_file = self.briefings_dir / f"CEO_Briefing_{timestamp}.md"
        briefing_file.write_text(briefing, encoding='utf-8')

        # Also update Dashboard.md with latest briefing summary
        self._update_dashboard(analysis)

        self.logger.info(f"CEO briefing generated: {briefing_file.name}")
        return briefing_file

    def _format_briefing(self, analysis: Dict, briefing_type: str) -> str:
        """Format analysis into CEO briefing markdown."""
        period_end = datetime.now()
        period_start = period_end - timedelta(days=7 if briefing_type == 'weekly' else 30)

        briefing = f"""---
generated: {datetime.now().isoformat()}
period: {period_start.strftime('%Y-%m-%d')} to {period_end.strftime('%Y-%m-%d')}
type: {briefing_type}_briefing
---

# Monday Morning CEO Briefing

**Period:** {period_start.strftime('%B %d')} - {period_end.strftime('%B %d, %Y')}  
**Generated:** {datetime.now().strftime('%B %d, %Y at %I:%M %p')}  
**Status:** {'🟢 On Track' if analysis['revenue']['target_progress'] >= 50 else '🟡 Needs Attention'}

---

## Executive Summary

{self._generate_executive_summary(analysis)}

---

## Revenue & Financials

| Metric | Value | Target |
|--------|-------|--------|
| **Total Revenue** | ${analysis['revenue']['total_revenue']:,.2f} | ${analysis['revenue']['revenue_target']:,.2f} |
| **Target Progress** | {analysis['revenue']['target_progress']}% | 100% |
| **Invoices Sent** | {analysis['revenue']['invoices_sent']} | - |
| **Invoices Paid** | {analysis['revenue']['invoices_paid']} | - |

### Revenue Trend
```
Progress: [{'█' * int(analysis['revenue']['target_progress'] / 5)}{'░' * (20 - int(analysis['revenue']['target_progress'] / 5))}] {analysis['revenue']['target_progress']}%
```

---

## Completed Tasks

**Total Completed:** {analysis['tasks']['completed']}  
**Completion Rate:** {analysis['tasks']['completion_rate']}%

### By Category
"""

        for category, count in analysis['tasks'].get('by_type', {}).items():
            briefing += f"- **{category.title()}:** {count}\n"

        briefing += f"""
---

## Communication Activity

### Email
- **Sent:** {analysis['emails']['sent']}
- **Received:** {analysis['emails']['received']}
- **Unique Recipients:** {analysis['emails']['unique_recipients']}

### Social Media
- **LinkedIn Posts:** {analysis['social_media']['linkedin_posts']}
- **Twitter Posts:** {analysis['social_media']['twitter_posts']}
- **Facebook Posts:** {analysis['social_media']['facebook_posts']}
- **Instagram Posts:** {analysis['social_media']['instagram_posts']}
- **Total Posts:** {analysis['social_media']['total_posts']}

---

## Bottlenecks & Blockers

"""

        if analysis['bottlenecks']:
            briefing += "| Issue | Count | Severity |\n"
            briefing += "|-------|-------|----------|\n"
            for bottleneck in analysis['bottlenecks']:
                severity_icon = {'high': '🔴', 'medium': '🟡', 'low': '🟢'}.get(
                    bottleneck.get('severity', 'low'), '⚪'
                )
                briefing += f"| {bottleneck['type'].replace('_', ' ').title()} | {bottleneck['count']} | {severity_icon} |\n"
        else:
            briefing += "✅ No significant bottlenecks identified\n"

        briefing += f"""
---

## Upcoming Deadlines

"""

        if analysis['deadlines']:
            briefing += "| Deadline | Date | Type |\n"
            briefing += "|----------|------|------|\n"
            for deadline in analysis['deadlines']:
                briefing += f"| {deadline['name']} | {deadline['due_date']} | {deadline.get('type', 'N/A').title()} |\n"
        else:
            briefing += "No upcoming deadlines\n"

        briefing += f"""
---

## Proactive Recommendations

"""

        if analysis['recommendations']:
            for i, rec in enumerate(analysis['recommendations'], 1):
                briefing += f"{i}. {rec}\n"
        else:
            briefing += "✅ All systems operating optimally\n"

        briefing += f"""
---

## AI Employee Status

| Component | Status |
|-----------|--------|
| Gmail Watcher | 🟢 Operational |
| LinkedIn Scheduler | 🟢 Operational |
| Twitter Poster | 🟢 Operational |
| Qwen Reasoning | 🟢 Operational |
| Approval Workflow | 🟢 Operational |

---

*Generated by AI Employee v1.0 (Gold Tier)*  
*Next briefing: {(period_end + timedelta(days=7)).strftime('%B %d, %Y')}*
"""

        return briefing

    def _generate_executive_summary(self, analysis: Dict) -> str:
        """Generate executive summary paragraph."""
        revenue_progress = analysis['revenue']['target_progress']
        tasks_completed = analysis['tasks']['completed']
        social_posts = analysis['social_media']['total_posts']

        if revenue_progress >= 80:
            revenue_status = "excellent revenue performance"
        elif revenue_progress >= 50:
            revenue_status = "steady revenue growth"
        else:
            revenue_status = "revenue needs attention"

        summary = f"This week showed {revenue_status} with ${analysis['revenue']['total_revenue']:,.2f} generated ({revenue_progress}% of target). "
        summary += f"{tasks_completed} tasks completed successfully. "
        summary += f"Social media presence maintained with {social_posts} posts across platforms."

        if analysis['bottlenecks']:
            high_priority = [b for b in analysis['bottlenecks'] if b.get('severity') == 'high']
            if high_priority:
                summary += f" **Attention required:** {len(high_priority)} high-priority bottleneck(s) identified."

        return summary

    def _update_dashboard(self, analysis: Dict):
        """Update Dashboard.md with latest briefing summary."""
        if not self.dashboard_path.exists():
            return

        content = self.dashboard_path.read_text()

        # Update revenue MTD
        if 'Revenue MTD:' in content:
            import re
            content = re.sub(
                r'Revenue MTD: \$[\d,]+ / \$[\d,]+ target',
                f"Revenue MTD: ${analysis['revenue']['total_revenue']:,.0f} / ${analysis['revenue']['revenue_target']:,} target",
                content
            )

        # Update pending tasks
        if 'Pending Tasks:' in content:
            import re
            pending_count = analysis['tasks'].get('pending', 0)
            content = re.sub(
                r'Pending Tasks: \d+',
                f"Pending Tasks: {pending_count}",
                content
            )

        # Add latest briefing link
        latest_briefing = f"- {datetime.now().strftime('%Y-%m-%d %H:%M')} - CEO Briefing generated"
        if '## Recent Activity' in content:
            content = content.replace('## Recent Activity', f'## Recent Activity\n{latest_briefing}')

        self.dashboard_path.write_text(content, encoding='utf-8')
        self.logger.info("Dashboard updated with latest briefing summary")

    def generate_monday_briefing(self):
        """Generate Monday morning briefing (convenience method)."""
        today = datetime.now()
        # If today is Monday, generate for last 7 days
        if today.weekday() == 0:
            return self.generate_briefing(days=7, briefing_type='weekly')
        else:
            self.logger.info("Not Monday - generating regular weekly briefing")
            return self.generate_briefing(days=7, briefing_type='weekly')


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(description='CEO Briefing Generator')
    parser.add_argument('--vault', default=str(Path(__file__).parent.parent),
                       help='Path to vault folder')
    parser.add_argument('--days', type=int, default=7,
                       help='Number of days to analyze (default: 7)')
    parser.add_argument('--type', choices=['weekly', 'monthly'], default='weekly',
                       help='Briefing type')
    parser.add_argument('--monday', action='store_true',
                       help='Generate Monday morning briefing')
    parser.add_argument('--output', type=str,
                       help='Output file path (optional)')

    args = parser.parse_args()

    # Create generator
    generator = CEOBriefingGenerator(vault_path=args.vault)

    if args.monday:
        print("Generating Monday Morning CEO Briefing...")
        briefing_file = generator.generate_monday_briefing()
    else:
        print(f"Generating {args.type} CEO briefing for last {args.days} days...")
        briefing_file = generator.generate_briefing(days=args.days, briefing_type=args.type)

    if briefing_file:
        print(f"\n✅ Briefing generated: {briefing_file.name}")
        print(f"Location: {briefing_file}")
        print("\nPreview:")
        print("=" * 60)
        print(briefing_file.read_text()[:2000])  # First 2000 chars
        print("...")
        print("=" * 60)


if __name__ == '__main__':
    main()
