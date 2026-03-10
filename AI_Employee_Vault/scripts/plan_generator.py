"""
Plan Generator - AI reasoning loop for creating execution plans
Analyzes tasks and creates structured Plan.md files for multi-step operations
"""

import os
import sys
import time
import logging
import json
import re
from pathlib import Path
from datetime import datetime, timedelta
from typing import List, Dict, Optional, Tuple

try:
    import yaml
except ImportError:
    print("Installing PyYAML...")
    os.system('pip install pyyaml')
    import yaml


class PlanGenerator:
    """Generate execution plans for complex tasks."""
    
    # Complexity thresholds
    SIMPLE_STEP_THRESHOLD = 2  # <= 2 steps = simple task
    COMPLEX_TIME_THRESHOLD = 10  # > 10 minutes = complex
    
    # Keywords indicating complex tasks
    COMPLEX_KEYWORDS = [
        'invoice', 'payment', 'transfer', 'approval', 'multiple',
        'sequence', 'workflow', 'process', 'analyze', 'review',
        'create', 'generate', 'setup', 'configure', 'integrate'
    ]
    
    # Task type patterns
    TASK_PATTERNS = {
        'email_reply': r'email|reply|respond|answer',
        'invoice': r'invoice|bill|payment|receipt',
        'file_processing': r'file|document|pdf|process',
        'data_analysis': r'analyze|review|audit|report',
        'communication': r'whatsapp|message|contact|notify',
        'social_media': r'post|tweet|linkedin|social',
        'approval': r'approve|authorize|permission',
    }
    
    def __init__(self, vault_path: str):
        """
        Initialize Plan Generator.
        
        Args:
            vault_path: Path to AI Employee vault
        """
        self.vault_path = Path(vault_path)
        
        # Paths
        self.needs_action = self.vault_path / 'Needs_Action'
        self.plans = self.vault_path / 'Plans'
        self.done_plans = self.vault_path / 'Done' / 'plans'
        self.logs_dir = self.vault_path / 'Logs'
        
        # Ensure directories exist
        for dir_path in [self.needs_action, self.plans, self.done_plans, self.logs_dir]:
            dir_path.mkdir(parents=True, exist_ok=True)
        
        # Setup logging
        self._setup_logging()
    
    def _setup_logging(self):
        """Setup logging to file and console."""
        log_file = self.logs_dir / 'plan_generator.log'
        
        # Create logger
        self.logger = logging.getLogger('PlanGenerator')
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
    
    def analyze_task(self, filepath: Path) -> Dict:
        """
        Analyze task complexity.
        
        Args:
            filepath: Path to task file
            
        Returns:
            Task analysis dict
        """
        try:
            content = filepath.read_text(encoding='utf-8')
            
            # Parse frontmatter if exists
            metadata = {}
            body = content
            
            if content.startswith('---'):
                parts = content.split('---', 2)
                if len(parts) >= 3:
                    try:
                        metadata = yaml.safe_load(parts[1])
                        body = parts[2]
                    except:
                        pass
            
            # Determine task type
            task_type = self._detect_task_type(body, metadata)
            
            # Estimate complexity
            complexity = self._estimate_complexity(body, metadata, task_type)
            
            # Estimate steps
            steps = self._estimate_steps(task_type, body, metadata)
            
            # Estimate time
            time_estimate = self._estimate_time(steps, complexity)
            
            # Check if approval needed
            requires_approval = self._check_approval_required(body, metadata)
            
            analysis = {
                'filepath': str(filepath),
                'filename': filepath.name,
                'task_type': task_type,
                'complexity': complexity,  # 'simple' or 'complex'
                'estimated_steps': steps,
                'estimated_time_minutes': time_estimate,
                'requires_approval': requires_approval,
                'metadata': metadata,
                'body': body[:500],  # First 500 chars for context
            }
            
            self.logger.info(f"Analyzed {filepath.name}: {complexity}, {steps} steps, {time_estimate} min")
            return analysis
            
        except Exception as e:
            self.logger.error(f"Error analyzing task: {e}")
            return {
                'filepath': str(filepath),
                'filename': filepath.name,
                'complexity': 'unknown',
                'error': str(e)
            }
    
    def _detect_task_type(self, body: str, metadata: Dict) -> str:
        """Detect task type from content."""
        text = (body + ' ' + str(metadata)).lower()
        
        for task_type, pattern in self.TASK_PATTERNS.items():
            if re.search(pattern, text):
                return task_type
        
        return 'general'
    
    def _estimate_complexity(self, body: str, metadata: Dict, task_type: str) -> str:
        """Estimate task complexity."""
        text = (body + ' ' + str(metadata)).lower()
        
        # Check for complex keywords
        complex_count = sum(1 for kw in self.COMPLEX_KEYWORDS if kw in text)
        
        # Check content length
        word_count = len(body.split())
        
        # Determine complexity
        if complex_count >= 2 or word_count > 200:
            return 'complex'
        elif task_type in ['invoice', 'approval', 'data_analysis']:
            return 'complex'
        else:
            return 'simple'
    
    def _estimate_steps(self, task_type: str, body: str, metadata: Dict) -> int:
        """Estimate number of steps required."""
        # Base steps by task type
        base_steps = {
            'email_reply': 2,
            'invoice': 5,
            'file_processing': 3,
            'data_analysis': 4,
            'communication': 2,
            'social_media': 3,
            'approval': 4,
            'general': 2,
        }
        
        steps = base_steps.get(task_type, 2)
        
        # Adjust for content complexity
        word_count = len(body.split())
        if word_count > 300:
            steps += 2
        elif word_count > 100:
            steps += 1
        
        return steps
    
    def _estimate_time(self, steps: int, complexity: str) -> int:
        """Estimate time in minutes."""
        base_time = steps * 3  # 3 minutes per step
        
        if complexity == 'complex':
            base_time = int(base_time * 1.5)
        
        return min(base_time, 60)  # Cap at 60 minutes
    
    def _check_approval_required(self, body: str, metadata: Dict) -> bool:
        """Check if task requires approval."""
        text = (body + ' ' + str(metadata)).lower()
        
        # Check for approval keywords
        approval_keywords = ['approve', 'approval', 'authorize', 'permission', 'confirm']
        if any(kw in text for kw in approval_keywords):
            return True
        
        # Check for payment amount
        amount = metadata.get('amount', 0)
        if isinstance(amount, (int, float)) and amount > 100:
            return True
        
        # Check for payment keyword
        if 'payment' in text and 'amount' in text:
            return True
        
        return False
    
    def generate_plan(self, task_analysis: Dict) -> Optional[Path]:
        """
        Generate execution plan from task analysis.
        
        Args:
            task_analysis: Task analysis dict
            
        Returns:
            Path to created plan file or None
        """
        try:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            
            # Generate steps based on task type
            steps = self._generate_steps(task_analysis)
            
            # Create plan content
            plan_content = self._create_plan_content(task_analysis, steps)
            
            # Save plan
            plan_file = self.plans / f"PLAN_{timestamp}_{task_analysis['filename']}.md"
            plan_file.write_text(plan_content, encoding='utf-8')
            
            self.logger.info(f"Generated plan: {plan_file.name}")
            self._log_action('plan_created', plan_file, task_analysis)
            
            return plan_file
            
        except Exception as e:
            self.logger.error(f"Error generating plan: {e}")
            return None
    
    def _generate_steps(self, task_analysis: Dict) -> List[Dict]:
        """Generate steps based on task type."""
        task_type = task_analysis.get('task_type', 'general')
        
        # Step templates by task type
        step_templates = {
            'email_reply': [
                {'name': 'Read and understand email', 'time': 2},
                {'name': 'Draft reply', 'time': 5},
                {'name': 'Review and send', 'time': 3},
            ],
            'invoice': [
                {'name': 'Review invoice requirements', 'time': 5},
                {'name': 'Gather client information', 'time': 5},
                {'name': 'Create invoice document', 'time': 10},
                {'name': 'Review for accuracy', 'time': 3},
                {'name': 'Send and archive', 'time': 2},
            ],
            'file_processing': [
                {'name': 'Read and analyze file', 'time': 5},
                {'name': 'Process content', 'time': 10},
                {'name': 'Save results', 'time': 3},
            ],
            'data_analysis': [
                {'name': 'Gather data sources', 'time': 5},
                {'name': 'Analyze data', 'time': 15},
                {'name': 'Generate insights', 'time': 10},
                {'name': 'Create summary', 'time': 5},
            ],
            'communication': [
                {'name': 'Read message', 'time': 1},
                {'name': 'Prepare response', 'time': 3},
                {'name': 'Send reply', 'time': 2},
            ],
            'social_media': [
                {'name': 'Generate post content', 'time': 5},
                {'name': 'Review and format', 'time': 3},
                {'name': 'Post to platform', 'time': 2},
            ],
            'approval': [
                {'name': 'Review approval request', 'time': 5},
                {'name': 'Create approval file', 'time': 3},
                {'name': 'Wait for human decision', 'time': 0},
                {'name': 'Execute approved action', 'time': 5},
            ],
            'general': [
                {'name': 'Analyze task requirements', 'time': 3},
                {'name': 'Execute task', 'time': 10},
                {'name': 'Verify completion', 'time': 2},
            ],
        }
        
        steps = step_templates.get(task_type, step_templates['general'])
        
        # Add approval step if needed
        if task_analysis.get('requires_approval'):
            # Insert approval steps
            approval_steps = [
                {'name': 'Create approval request', 'time': 3},
                {'name': 'Wait for human approval', 'time': 0},
            ]
            # Insert before last step
            steps = steps[:-1] + approval_steps + steps[-1:]
        
        # Add step numbers and status
        for i, step in enumerate(steps, 1):
            step['number'] = i
            step['status'] = 'pending'
            step['dependencies'] = [i - 1] if i > 1 else []
        
        return steps
    
    def _create_plan_content(self, task_analysis: Dict, steps: List[Dict]) -> str:
        """Create full plan markdown content."""
        timestamp = datetime.now().isoformat()
        
        # Build steps markdown
        steps_md = []
        for step in steps:
            deps = f" (after Step {step['dependencies'][0]})" if step.get('dependencies') else ""
            step_md = f"""### Step {step['number']}: {step['name']}
- [ ] Execute step
- **Status**: ⏳ Pending
- **Estimated**: {step['time']} minutes{deps}
"""
            steps_md.append(step_md)
        
        steps_content = '\n'.join(steps_md)
        
        # Calculate totals
        total_time = sum(s.get('time', 0) for s in steps)
        
        plan_content = f"""---
type: execution_plan
task: {task_analysis.get('filename', 'Unknown Task')}
task_type: {task_analysis.get('task_type', 'general')}
source: {task_analysis.get('filepath', '')}
created: {timestamp}
status: pending
priority: normal
estimated_duration: {total_time} minutes
requires_approval: {str(task_analysis.get('requires_approval', False)).lower()}
---

# Execution Plan: {task_analysis.get('filename', 'Unknown Task')}

## Task Summary

**Source**: `{task_analysis.get('filename', 'Unknown')}`
**Type**: {task_analysis.get('task_type', 'general').replace('_', ' ').title()}
**Complexity**: {task_analysis.get('complexity', 'unknown').title()}
**Priority**: Normal
**Estimated Duration**: {total_time} minutes
**Requires Approval**: {'Yes' if task_analysis.get('requires_approval') else 'No'}

## Steps

{steps_content}

## Progress

- **Total Steps**: {len(steps)}
- **Completed**: 0
- **In Progress**: 0
- **Pending**: {len(steps)}
- **Progress**: 0%

## Notes

_Add any notes or obstacles here_

## History

- [{timestamp}] Plan created by Plan Generator
"""
        
        return plan_content
    
    def _log_action(self, action_type: str, filepath: Path, task_analysis: Dict):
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
                "actor": "plan_generator",
                "target": task_analysis.get('filename', 'unknown'),
                "parameters": {
                    "task_type": task_analysis.get('task_type', 'general'),
                    "complexity": task_analysis.get('complexity', 'unknown'),
                    "estimated_steps": task_analysis.get('estimated_steps', 0),
                    "file": str(filepath)
                },
                "result": "success"
            }
            
            logs.append(entry)
            log_file.write_text(json.dumps(logs, indent=2))
            
        except Exception as e:
            self.logger.error(f"Error logging action: {e}")
    
    def process_needs_action(self) -> List[Path]:
        """
        Process all files in Needs_Action/ and generate plans.
        
        Returns:
            List of created plan files
        """
        created_plans = []
        
        if not self.needs_action.exists():
            self.logger.warning(f"Needs_Action folder not found: {self.needs_action}")
            return created_plans
        
        # Scan for task files
        task_files = list(self.needs_action.glob('*.md'))
        
        self.logger.info(f"Found {len(task_files)} files in Needs_Action/")
        
        for filepath in task_files:
            try:
                # Analyze task
                analysis = self.analyze_task(filepath)
                
                # Only create plan for complex tasks
                if analysis.get('complexity') == 'complex':
                    plan = self.generate_plan(analysis)
                    if plan:
                        created_plans.append(plan)
                else:
                    self.logger.info(f"Simple task (no plan needed): {filepath.name}")
                    
            except Exception as e:
                self.logger.error(f"Error processing {filepath.name}: {e}")
        
        return created_plans
    
    def update_plan_progress(self, plan_file: Path, completed_steps: List[int]) -> bool:
        """
        Update plan progress.
        
        Args:
            plan_file: Path to plan file
            completed_steps: List of completed step numbers
            
        Returns:
            True if successful
        """
        try:
            content = plan_file.read_text(encoding='utf-8')
            
            # Update step statuses
            for step_num in completed_steps:
                # Mark step as complete
                content = re.sub(
                    rf'(### Step {step_num}: [^\n]+\n- \[ \])',
                    rf'\1x]',
                    content
                )
                content = re.sub(
                    rf'(Step {step_num}[^\n]*\n[^\n]*\*\*Status\*\*: )⏳ Pending',
                    rf'\1✅ Complete',
                    content
                )
            
            # Update progress summary
            total_steps = len(re.findall(r'### Step \d+:', content))
            completed = len(completed_steps)
            pending = total_steps - completed
            progress = int((completed / total_steps) * 100) if total_steps > 0 else 0
            
            # Update progress section
            content = re.sub(
                r'- \*\*Completed\*\*: \d+',
                f'- **Completed**: {completed}',
                content
            )
            content = re.sub(
                r'- \*\*Pending\*\*: \d+',
                f'- **Pending**: {pending}',
                content
            )
            content = re.sub(
                r'- \*\*Progress\*\*: \d+%',
                f'- **Progress**: {progress}%',
                content
            )
            
            # Update status if complete
            if progress == 100:
                content = re.sub(r'status: \w+', 'status: completed', content)
            
            # Add history entry
            history_entry = f"- [{datetime.now().isoformat()}] Steps {completed_steps} completed\n"
            content = content.replace('## History', f'## History\n{history_entry}')
            
            # Save updated plan
            plan_file.write_text(content, encoding='utf-8')
            
            self.logger.info(f"Updated plan progress: {plan_file.name} ({progress}%)")
            return True
            
        except Exception as e:
            self.logger.error(f"Error updating plan: {e}")
            return False
    
    def test(self) -> bool:
        """Test plan generator."""
        try:
            # Test folder access
            assert self.needs_action.exists(), "Needs_Action folder missing"
            assert self.plans.exists(), "Plans folder missing"
            
            # Test with sample task
            sample_task = self.needs_action / 'test_task.md'
            sample_content = """---
type: email
from: test@example.com
subject: Create invoice for project
---

Please create an invoice for the completed project.
Amount: $500
Client: Test Client
"""
            sample_task.write_text(sample_content)
            
            # Analyze
            analysis = self.analyze_task(sample_task)
            assert analysis['complexity'] == 'complex', "Should be complex task"
            
            # Generate plan
            plan = self.generate_plan(analysis)
            assert plan is not None, "Plan should be created"
            assert plan.exists(), "Plan file should exist"
            
            # Cleanup
            sample_task.unlink()
            plan.unlink()
            
            self.logger.info("All tests passed")
            return True
            
        except Exception as e:
            self.logger.error(f"Test failed: {e}")
            return False
    
    def run(self, once: bool = False):
        """
        Run plan generator.
        
        Args:
            once: If True, run once and exit
        """
        self.logger.info("Starting Plan Generator")
        
        try:
            while True:
                # Process Needs_Action
                plans = self.process_needs_action()
                
                if plans:
                    self.logger.info(f"Created {len(plans)} new plans")
                
                if once:
                    break
                
                # Wait 2 minutes
                self.logger.info("Sleeping for 2 minutes")
                time.sleep(120)
                
        except KeyboardInterrupt:
            self.logger.info("Plan Generator stopped by user")
        except Exception as e:
            self.logger.error(f"Generator error: {e}")


def main():
    """Main entry point."""
    import argparse
    
    parser = argparse.ArgumentParser(description='Plan Generator for AI Employee')
    parser.add_argument('--vault', default=str(Path(__file__).parent.parent),
                       help='Path to vault folder')
    parser.add_argument('--file', type=str, help='Generate plan for specific file')
    parser.add_argument('--update-plan', type=str, help='Update progress on plan file')
    parser.add_argument('--completed-steps', type=int, nargs='+',
                       help='Step numbers to mark as completed')
    parser.add_argument('--once', action='store_true',
                       help='Run once and exit')
    parser.add_argument('--test', action='store_true',
                       help='Run tests')
    parser.add_argument('--generate-sample', action='store_true',
                       help='Generate sample plan for testing')
    
    args = parser.parse_args()
    
    # Create generator
    generator = PlanGenerator(vault_path=args.vault)
    
    if args.test:
        print("Running Plan Generator tests...")
        if generator.test():
            print("✓ All tests passed")
        else:
            print("✗ Tests failed")
        return
    
    if args.file:
        # Generate plan for specific file
        filepath = Path(args.file)
        if filepath.exists():
            analysis = generator.analyze_task(filepath)
            print(f"\nTask Analysis:")
            print(f"  Type: {analysis.get('task_type', 'unknown')}")
            print(f"  Complexity: {analysis.get('complexity', 'unknown')}")
            print(f"  Estimated Steps: {analysis.get('estimated_steps', 0)}")
            print(f"  Estimated Time: {analysis.get('estimated_time_minutes', 0)} minutes")
            print(f"  Requires Approval: {analysis.get('requires_approval', False)}")
            
            if analysis.get('complexity') == 'complex':
                plan = generator.generate_plan(analysis)
                if plan:
                    print(f"\n✓ Plan created: {plan.name}")
            else:
                print("\nSimple task - no plan needed")
        else:
            print(f"File not found: {filepath}")
        return
    
    if args.update_plan:
        # Update plan progress
        plan_file = Path(args.update_plan)
        if plan_file.exists() and args.completed_steps:
            generator.update_plan_progress(plan_file, args.completed_steps)
        return
    
    if args.generate_sample:
        # Generate sample plan
        sample_task = generator.needs_action / 'sample_task.md'
        sample_content = """---
type: email
from: client@example.com
subject: Invoice Request - Project Alpha
---

Hi,

Could you please create and send an invoice for Project Alpha?
The project is complete and the amount is $1,500.

Client: ABC Corporation
Billing Address: 123 Business St, City, State 12345

Thanks!
"""
        sample_task.write_text(sample_content)
        print(f"Created sample task: {sample_task.name}")
        
        analysis = generator.analyze_task(sample_task)
        plan = generator.generate_plan(analysis)
        
        if plan:
            print(f"Generated sample plan: {plan.name}")
            print(f"\nTo view: type {plan}")
        
        return
    
    # Run continuously
    generator.run(once=args.once)


if __name__ == '__main__':
    main()
