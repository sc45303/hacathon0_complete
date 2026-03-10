"""
QWEN REASONING LOOP
Orchestrates Qwen as the central reasoning engine

When a new file appears in /Inbox:
1. Qwen reads the file
2. Analyzes the task
3. Creates Plan.md in /Plans/
4. Breaks task into structured steps
5. Executes steps via Agent Skills
6. Updates Dashboard.md
7. Moves completed tasks to /Done/
"""

import json
import sys
import time
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Any, Optional

from qwen_skill_registry import create_skill_registry, QwenSkillRegistry


class QwenReasoningLoop:
    """
    Qwen Reasoning Loop - The brain of the AI Employee.
    
    This orchestrates all tasks through structured reasoning:
    1. Perceive (read inbox/task)
    2. Reason (analyze and plan)
    3. Act (execute via skills)
    4. Reflect (log and update)
    """

    def __init__(self, vault_path: str):
        self.vault_path = Path(vault_path)
        self.registry = create_skill_registry(vault_path)
        
        self.inbox_dir = self.vault_path / "Inbox"
        self.needs_action_dir = self.vault_path / "Needs_Action"
        self.plans_dir = self.vault_path / "Plans"
        self.done_dir = self.vault_path / "Done"

        # Ensure directories exist
        for dir_path in [self.inbox_dir, self.needs_action_dir, 
                         self.plans_dir, self.done_dir]:
            dir_path.mkdir(parents=True, exist_ok=True)

    def run_cycle(self) -> Dict[str, Any]:
        """
        Run one complete reasoning cycle.
        
        Returns:
            {
                "tasks_processed": int,
                "plans_created": int,
                "actions_executed": int
            }
        """
        results = {
            "tasks_processed": 0,
            "plans_created": 0,
            "actions_executed": 0
        }

        # Step 1: Check Inbox for new tasks
        inbox_files = self._get_inbox_files()
        
        if not inbox_files:
            return results

        # Step 2: Process each task
        for task_file in inbox_files:
            try:
                # PERCEIVE: Read the task
                task_content = self._read_task(task_file)
                
                if not task_content:
                    continue

                # REASON: Analyze and create plan
                plan_result = self._create_plan(task_file, task_content)
                
                if plan_result.get("success"):
                    results["plans_created"] += 1

                    # ACT: Execute the plan
                    execution_result = self._execute_plan(plan_result)
                    
                    if execution_result.get("success"):
                        results["actions_executed"] += execution_result.get("steps_executed", 0)
                        
                        # Move to Done
                        self._complete_task(task_file)
                        results["tasks_processed"] += 1

            except Exception as e:
                self.registry.log_action("reasoning_loop_error", {
                    "task_file": str(task_file),
                    "error": str(e)
                })

        return results

    def _get_inbox_files(self) -> List[Path]:
        """Get all files in Inbox."""
        if not self.inbox_dir.exists():
            return []

        # Get .md files only
        return list(self.inbox_dir.glob("*.md"))

    def _read_task(self, task_file: Path) -> Optional[str]:
        """PERCEIVE: Read task content."""
        result = self.registry.read_vault_file(
            str(task_file.relative_to(self.vault_path))
        )

        if result.get("success"):
            self.registry.log_action("task_read", {
                "file": str(task_file.name)
            })
            return result.get("content")
        
        return None

    def _create_plan(self, task_file: Path, task_content: str) -> Dict[str, Any]:
        """
        REASON: Analyze task and create action plan.
        
        This is where Qwen's intelligence shines:
        - Analyze task type
        - Determine required actions
        - Create structured plan with steps
        """
        # Use the analyze_task skill
        analysis = self.registry.analyze_task(task_content, "Inbox")

        # Generate plan steps based on analysis
        steps = self._generate_plan_steps(
            task_file.name, 
            task_content, 
            analysis
        )

        # Create the plan
        plan_result = self.registry.create_action_plan(
            task_title=f"Process: {task_file.stem}",
            task_description=task_content[:500],  # First 500 chars
            steps=steps,
            priority=analysis.get("priority", "medium")
        )

        if plan_result.get("success"):
            self.registry.log_action("plan_created", {
                "task": task_file.name,
                "plan_id": plan_result.get("plan_id"),
                "steps": len(steps)
            })

        return plan_result

    def _generate_plan_steps(self, filename: str, content: str,
                             analysis: Dict) -> List[Dict]:
        """
        Generate structured plan steps based on task analysis.
        
        Returns list of steps with:
        - name: Step name
        - action: What to do
        - skill: Which skill to use
        - parameters: Skill parameters
        """
        steps = []
        task_type = analysis.get("task_type", "general")

        # Common first step: Move to Needs_Action
        steps.append({
            "name": "Move to Needs_Action",
            "action": "move_file",
            "skill": "move_vault_file",
            "parameters": {
                "source_path": f"Inbox/{filename}",
                "destination_path": f"Needs_Action/{filename}"
            }
        })

        # Task-specific steps
        if task_type == "email":
            steps.extend(self._email_plan_steps(filename, content, analysis))
        elif task_type == "social_media":
            steps.extend(self._social_media_plan_steps(filename, content, analysis))
        else:
            steps.extend(self._general_plan_steps(filename, content, analysis))

        # Final step: Move to Done
        steps.append({
            "name": "Mark as Complete",
            "action": "move_to_done",
            "skill": "move_vault_file",
            "parameters": {
                "source_path": f"Needs_Action/{filename}",
                "destination_path": f"Done/{filename}"
            }
        })

        return steps

    def _email_plan_steps(self, filename: str, content: str,
                          analysis: Dict) -> List[Dict]:
        """Generate steps for email tasks."""
        steps = []

        if analysis.get("requires_approval"):
            # Email requiring approval (reply, send)
            # Extract to and subject from content
            to_email = ""
            subject = ""
            
            for line in content.split('\n'):
                if line.strip().startswith('to:') and 'pending_extraction' not in line:
                    to_email = line.split(':', 1)[1].strip()
                elif line.strip().startswith('subject:') and 'pending_extraction' not in line:
                    subject = line.split(':', 1)[1].strip()
            
            # If not found in frontmatter, look in task content
            if not to_email or to_email == "pending_extraction":
                if 'To:' in content:
                    for line in content.split('\n'):
                        if 'To:' in line and 'pending_extraction' not in line:
                            to_email = line.split(':', 1)[1].strip()
                            break
            
            if not subject or subject == "pending_extraction":
                if 'Subject:' in content:
                    for line in content.split('\n'):
                        if 'Subject:' in line and 'pending_extraction' not in line:
                            subject = line.split(':', 1)[1].strip()
                            break
            
            # Fallback: use placeholder if still not found
            if not to_email:
                to_email = "pending_extraction"
            if not subject:
                subject = "pending_extraction"
            
            steps.append({
                "name": "Create Email Draft",
                "action": "create_draft",
                "skill": "create_email_draft",
                "parameters": {
                    "to": to_email,
                    "subject": subject,
                    "body": content
                }
            })

            steps.append({
                "name": "Request Approval",
                "action": "request_approval",
                "skill": "create_approval_request",
                "parameters": {
                    "action_type": "send_email",
                    "details": {"draft": filename},
                    "reason": "Email sending requires human approval"
                }
            })
        else:
            # Simple email task (just log/read)
            steps.append({
                "name": "Process Email",
                "action": "process",
                "skill": "write_vault_file",
                "parameters": {
                    "relative_path": f"Done/email/{filename}",
                    "content": content
                }
            })

        return steps

    def _social_media_plan_steps(self, filename: str, content: str,
                                  analysis: Dict) -> List[Dict]:
        """Generate steps for social media tasks."""
        steps = []

        # Always require approval for posting
        steps.append({
            "name": "Create LinkedIn Post Draft",
            "action": "create_post_draft",
            "skill": "create_linkedin_post",
            "parameters": {
                "content": content,
                "post_type": "sales",
                "hashtags": ["Sales", "Business", "Growth"]
            }
        })

        steps.append({
            "name": "Request Approval",
            "action": "request_approval",
            "skill": "create_approval_request",
            "parameters": {
                "action_type": "post_linkedin",
                "details": {"post": filename},
                "reason": "LinkedIn posting requires human approval"
            }
        })

        return steps

    def _general_plan_steps(self, filename: str, content: str,
                            analysis: Dict) -> List[Dict]:
        """Generate steps for general tasks."""
        steps = []

        # Simple archival for general tasks
        steps.append({
            "name": "Archive Task",
            "action": "archive",
            "skill": "write_vault_file",
            "parameters": {
                "relative_path": f"Done/tasks/{filename}",
                "content": f"---\nprocessed: {datetime.now().isoformat()}\n---\n\n{content}"
            }
        })

        return steps

    def _execute_plan(self, plan_result: Dict) -> Dict[str, Any]:
        """
        ACT: Execute the plan steps using Agent Skills.
        
        Actually executes each step using the appropriate skill.
        """
        plan_id = plan_result.get("plan_id")
        plan_path = plan_result.get("plan_path")

        if not plan_path:
            return {"success": False, "error": "No plan path"}

        # Read the plan to get steps
        plan_content_result = self.registry.read_vault_file(plan_path)

        if not plan_content_result.get("success"):
            return {"success": False, "error": "Could not read plan"}

        plan_content = plan_content_result.get("content", "")
        
        # Parse steps from plan markdown
        steps = self._parse_plan_steps(plan_content)
        
        if not steps:
            return {"success": False, "error": "No steps found in plan"}

        self.registry.log_action("plan_execution_started", {
            "plan_id": plan_id,
            "steps": len(steps)
        })

        # Execute each step
        steps_executed = 0
        for step in steps:
            try:
                # Get the skill
                skill_name = step.get('skill')
                parameters = step.get('parameters', {})
                
                if not skill_name:
                    continue
                
                # Get and execute the skill
                skill = self.registry.get_skill(skill_name)
                result = skill(**parameters)
                
                # Check if successful
                if result.get('success', False):
                    steps_executed += 1
                    self.registry.log_action("step_executed", {
                        "plan_id": plan_id,
                        "step": step.get('name', 'Unknown'),
                        "skill": skill_name,
                        "success": True
                    })
                else:
                    self.registry.log_action("step_failed", {
                        "plan_id": plan_id,
                        "step": step.get('name', 'Unknown'),
                        "skill": skill_name,
                        "error": result.get('error', 'Unknown error')
                    })
                    
            except Exception as e:
                self.registry.log_action("step_error", {
                    "plan_id": plan_id,
                    "step": step.get('name', 'Unknown'),
                    "error": str(e)
                })

        self.registry.log_action("plan_execution_completed", {
            "plan_id": plan_id,
            "steps_executed": steps_executed,
            "total_steps": len(steps)
        })

        return {
            "success": steps_executed > 0,
            "steps_executed": steps_executed,
            "total_steps": len(steps)
        }

    def _parse_plan_steps(self, plan_content: str) -> List[Dict]:
        """Parse execution steps from plan markdown content."""
        import re
        
        steps = []
        
        # Find all step sections
        step_pattern = r'### Step \d+: ([^\n]+)\n- \*\*Action\*\*: ([^\n]+)\n- \*\*Skill\*\*: ([^\n]+)\n- \*\*Parameters\*\*: `([^`]+)`'
        
        matches = re.findall(step_pattern, plan_content, re.MULTILINE)
        
        for match in matches:
            step_name, action, skill, params_str = match
            
            # Parse parameters JSON
            try:
                # Clean up the parameters string
                params_str = params_str.strip()
                if params_str.startswith('{') and params_str.endswith('}'):
                    parameters = eval(params_str)  # Safe eval for dict
                else:
                    parameters = {}
            except:
                parameters = {}
            
            steps.append({
                'name': step_name.strip(),
                'action': action.strip(),
                'skill': skill.strip(),
                'parameters': parameters
            })
        
        return steps

    def _complete_task(self, task_file: Path):
        """Mark task as complete and update dashboard."""
        # Update dashboard
        self.registry.update_dashboard(
            section="Recent Activity",
            content=f"Processed task: {task_file.stem}",
            operation="append"
        )

        # Log completion
        self.registry.log_action("task_completed", {
            "file": str(task_file.name)
        })


def run_qwen_loop(vault_path: str, continuous: bool = False,
                  interval_seconds: int = 30):
    """
    Run the Qwen Reasoning Loop.
    
    Args:
        vault_path: Path to vault folder
        continuous: Run continuously or once
        interval_seconds: Check interval for continuous mode
    """
    loop = QwenReasoningLoop(vault_path)
    
    print("=" * 60)
    print("QWEN REASONING LOOP")
    print("=" * 60)
    print(f"Vault: {vault_path}")
    print(f"Mode: {'Continuous' if continuous else 'Single cycle'}")
    
    if continuous:
        print(f"Interval: {interval_seconds} seconds")
        print("\nPress Ctrl+C to stop...\n")
        
        try:
            while True:
                results = loop.run_cycle()
                
                if results["tasks_processed"] > 0:
                    print(f"[{datetime.now().strftime('%H:%M:%S')}] "
                          f"Processed {results['tasks_processed']} tasks, "
                          f"created {results['plans_created']} plans, "
                          f"executed {results['actions_executed']} actions")
                
                time.sleep(interval_seconds)
                
        except KeyboardInterrupt:
            print("\n\nStopping Qwen Reasoning Loop...")
    else:
        results = loop.run_cycle()
        
        print(f"\nCycle Complete:")
        print(f"  - Tasks processed: {results['tasks_processed']}")
        print(f"  - Plans created: {results['plans_created']}")
        print(f"  - Actions executed: {results['actions_executed']}")


def main():
    """Main entry point."""
    import argparse
    
    parser = argparse.ArgumentParser(description="Qwen Reasoning Loop")
    parser.add_argument("--vault", default="..", help="Vault path")
    parser.add_argument("--continuous", action="store_true", 
                       help="Run continuously")
    parser.add_argument("--interval", type=int, default=30,
                       help="Check interval in seconds")
    
    args = parser.parse_args()
    
    vault_path = Path(args.vault)
    if vault_path.name != "AI_Employee_Vault":
        vault_path = vault_path / "AI_Employee_Vault"
    
    run_qwen_loop(
        str(vault_path),
        continuous=args.continuous,
        interval_seconds=args.interval
    )


if __name__ == "__main__":
    main()
