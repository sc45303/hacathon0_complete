"""
Automatic Plan Executor
Monitors Plans/ folder and executes plans automatically
Handles approval workflow
"""

import os
import sys
import time
import json
import re
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from qwen_skill_registry import create_skill_registry


class AutomaticPlanExecutor:
    """Automatically executes plans in Plans/ folder."""

    def __init__(self, vault_path: str):
        self.vault_path = Path(vault_path)
        self.plans_dir = self.vault_path / 'Plans'
        self.pending_approval_dir = self.vault_path / 'Pending_Approval'
        self.approved_dir = self.vault_path / 'Approved'
        self.done_dir = self.vault_path / 'Done' / 'plans'
        self.logs_dir = self.vault_path / 'Logs'

        # Ensure directories exist
        for dir_path in [self.plans_dir, self.pending_approval_dir,
                         self.approved_dir, self.done_dir, self.logs_dir]:
            dir_path.mkdir(parents=True, exist_ok=True)

        # Create skill registry
        self.registry = create_skill_registry(str(vault_path))

        # Setup logging
        self._setup_logging()

        # Processed plans cache
        self.processed_plans = set()
        self._load_cache()

    def _setup_logging(self):
        """Setup logging."""
        log_file = self.logs_dir / 'plan_executor.log'

        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler()
            ]
        )

        self.logger = logging.getLogger('PlanExecutor')

    def _load_cache(self):
        """Load processed plans cache."""
        cache_file = self.vault_path / 'cache' / 'processed_plans.json'
        cache_file.parent.mkdir(parents=True, exist_ok=True)

        if cache_file.exists():
            with open(cache_file, 'r') as f:
                self.processed_plans = set(json.load(f))
            self.logger.info(f"Loaded {len(self.processed_plans)} processed plans from cache")

    def _save_cache(self):
        """Save processed plans cache."""
        cache_file = self.vault_path / 'cache' / 'processed_plans.json'
        with open(cache_file, 'w') as f:
            json.dump(list(self.processed_plans), f, indent=2)

    def _parse_plan(self, plan_content: str) -> Dict:
        """Parse plan markdown to extract metadata and steps."""
        plan_data = {
            'id': '',
            'type': 'general',
            'priority': 'medium',
            'steps': [],
            'requires_approval': False
        }

        # Parse frontmatter
        if 'id:' in plan_content:
            for line in plan_content.split('\n'):
                if 'id:' in line:
                    plan_data['id'] = line.split(':')[1].strip()
                elif 'type:' in line:
                    plan_data['type'] = line.split(':')[1].strip()
                elif 'priority:' in line:
                    plan_data['priority'] = line.split(':')[1].strip()

        # Parse execution steps
        step_pattern = r'### Step \d+: ([^\n]+)\n- \*\*Action\*\*: ([^\n]+)\n- \*\*Skill\*\*: ([^\n]+)\n- \*\*Parameters\*\*: `([^`]+)`'
        matches = re.findall(step_pattern, plan_content)

        for match in matches:
            plan_data['steps'].append({
                'name': match[0],
                'action': match[1],
                'skill': match[2],
                'parameters': match[3]
            })

        # Check if requires approval
        if 'Request Approval' in plan_content:
            plan_data['requires_approval'] = True

        return plan_data

    def _execute_step(self, step: Dict) -> bool:
        """Execute a single plan step."""
        try:
            skill_name = step['skill']
            params_str = step['parameters']

            # Parse parameters
            try:
                if params_str.startswith('{') and params_str.endswith('}'):
                    params = eval(params_str)
                else:
                    params = {}
            except:
                params = {}

            # Get and execute skill
            skill = self.registry.get_skill(skill_name)
            if not skill:
                self.logger.error(f"Skill not found: {skill_name}")
                return False

            result = skill(**params)

            if result.get('success'):
                self.logger.info(f"Step executed: {step['name']}")
                return True
            else:
                self.logger.error(f"Step failed: {step['name']} - {result.get('error')}")
                return False

        except Exception as e:
            self.logger.error(f"Step execution error: {step['name']} - {e}")
            return False

    def _execute_plan(self, plan_path: Path, plan_data: Dict) -> bool:
        """Execute a complete plan."""
        self.logger.info(f"Executing plan: {plan_data['id']}")

        # Check if requires approval
        if plan_data['requires_approval']:
            self.logger.info(f"Plan {plan_data['id']} requires approval - moving to Pending_Approval/")

            # Move plan to Pending_Approval
            dest = self.pending_approval_dir / plan_path.name
            plan_path.rename(dest)

            return True

        # Execute steps
        success_count = 0
        for step in plan_data['steps']:
            if self._execute_step(step):
                success_count += 1

        # Move to Done
        if success_count > 0:
            dest = self.done_dir / plan_path.name
            plan_path.rename(dest)

            self.logger.info(f"Plan {plan_data['id']} completed: {success_count}/{len(plan_data['steps'])} steps successful")

            # Update dashboard
            self.registry.update_dashboard(
                section="Recent Activity",
                content=f"Executed plan {plan_data['id']}",
                operation="append"
            )

            return True

        return False

    def check_plans(self) -> List[Path]:
        """Check for new plans to execute."""
        new_plans = []

        if not self.plans_dir.exists():
            return []

        for plan_path in self.plans_dir.glob('*.md'):
            if plan_path.stem not in self.processed_plans:
                new_plans.append(plan_path)

        return new_plans

    def run_cycle(self) -> Dict:
        """Run one execution cycle."""
        results = {
            'plans_checked': 0,
            'plans_executed': 0,
            'plans_approved': 0,
            'errors': 0
        }

        # Check for new plans
        plans = self.check_plans()
        results['plans_checked'] = len(plans)

        for plan_path in plans:
            try:
                # Read plan
                with open(plan_path, 'r', encoding='utf-8') as f:
                    plan_content = f.read()

                # Parse plan
                plan_data = self._parse_plan(plan_content)

                # Execute plan
                if self._execute_plan(plan_path, plan_data):
                    results['plans_executed'] += 1
                    self.processed_plans.add(plan_path.stem)

            except Exception as e:
                self.logger.error(f"Error processing plan {plan_path.name}: {e}")
                results['errors'] += 1

        # Save cache
        self._save_cache()

        return results

    def run(self, once: bool = False, interval: int = 30):
        """Run the plan executor."""
        self.logger.info("Starting Automatic Plan Executor")

        try:
            while True:
                results = self.run_cycle()

                self.logger.info(f"Cycle complete: {results['plans_executed']} plans executed")

                if once:
                    break

                time.sleep(interval)

        except KeyboardInterrupt:
            self.logger.info("Plan Executor stopped by user")
        except Exception as e:
            self.logger.error(f"Executor error: {e}")


def main():
    """Main entry point."""
    import argparse

    parser = argparse.ArgumentParser(description='Automatic Plan Executor')
    parser.add_argument('--vault', default=str(Path(__file__).parent.parent),
                       help='Path to vault folder')
    parser.add_argument('--once', action='store_true',
                       help='Run once and exit')
    parser.add_argument('--interval', type=int, default=30,
                       help='Check interval in seconds')
    parser.add_argument('--continuous', action='store_true',
                       help='Run continuously')

    args = parser.parse_args()

    executor = AutomaticPlanExecutor(vault_path=args.vault)

    if args.continuous:
        executor.run(once=False, interval=args.interval)
    else:
        executor.run(once=True)


if __name__ == '__main__':
    main()
