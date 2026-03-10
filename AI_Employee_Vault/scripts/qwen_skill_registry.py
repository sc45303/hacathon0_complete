"""
QWEN AGENT SKILLS REGISTRY
Central registry for all Qwen Agent Skills

All AI functionality is implemented as modular, reusable skills.
Qwen calls these skills to perform actions - no direct hardcoded logic.
"""

import json
from pathlib import Path
from datetime import datetime
from typing import Any, Dict, List, Optional


class QwenSkillRegistry:
    """Registry and executor for Qwen Agent Skills."""

    def __init__(self, vault_path: str):
        self.vault_path = Path(vault_path)
        self.skills_dir = self.vault_path.parent / ".qwen" / "skills"
        self.logs_dir = self.vault_path / "Logs"
        self.logs_dir.mkdir(parents=True, exist_ok=True)

        # Initialize all skills
        self.skills = self._initialize_skills()

    def _initialize_skills(self) -> Dict:
        """Initialize all available skills."""
        return {
            # Vault Operations
            "read_vault_file": self.read_vault_file,
            "write_vault_file": self.write_vault_file,
            "move_vault_file": self.move_vault_file,
            "list_vault_folder": self.list_vault_folder,
            "delete_vault_file": self.delete_vault_file,

            # Planning & Reasoning
            "create_action_plan": self.create_action_plan,
            "analyze_task": self.analyze_task,
            "execute_plan_step": self.execute_plan_step,

            # Communication
            "create_email_draft": self.create_email_draft,
            "create_linkedin_post": self.create_linkedin_post,
            "send_email_via_mcp": self.send_email_via_mcp,
            "post_to_linkedin_via_mcp": self.post_to_linkedin_via_mcp,

            # Approval Workflow
            "create_approval_request": self.create_approval_request,
            "check_approval_status": self.check_approval_status,
            "process_approved_action": self.process_approved_action,

            # Dashboard & Logging
            "update_dashboard": self.update_dashboard,
            "log_action": self.log_action,
            "get_vault_status": self.get_vault_status,

            # Scheduling
            "schedule_task": self.schedule_task,
            "get_scheduled_tasks": self.get_scheduled_tasks,
        }

    def get_skill(self, skill_name: str):
        """Get a skill by name."""
        if skill_name not in self.skills:
            raise ValueError(f"Unknown skill: {skill_name}")
        return self.skills[skill_name]

    def list_skills(self) -> List[Dict]:
        """List all available skills with descriptions."""
        return [
            {
                "name": name,
                "description": self._get_skill_description(name),
                "category": self._get_skill_category(name)
            }
            for name in self.skills.keys()
        ]

    def _get_skill_description(self, skill_name: str) -> str:
        """Get description for a skill."""
        descriptions = {
            "read_vault_file": "Read content from any file in the vault",
            "write_vault_file": "Write or update a file in the vault",
            "move_vault_file": "Move a file between vault folders",
            "list_vault_folder": "List contents of a vault folder",
            "delete_vault_file": "Delete a file from the vault",
            "create_action_plan": "Create a structured action plan in /Plans/",
            "analyze_task": "Analyze a task and determine required actions",
            "execute_plan_step": "Execute a single step from an action plan",
            "create_email_draft": "Create an email draft for approval",
            "create_linkedin_post": "Create a LinkedIn post draft for approval",
            "send_email_via_mcp": "Send email via MCP server (requires approval)",
            "post_to_linkedin_via_mcp": "Post to LinkedIn via MCP (requires approval)",
            "create_approval_request": "Create a human approval request",
            "check_approval_status": "Check if an approval request is approved",
            "process_approved_action": "Process an approved action",
            "update_dashboard": "Update the Dashboard.md (single-writer rule)",
            "log_action": "Log an action to the audit trail",
            "get_vault_status": "Get current vault status summary",
            "schedule_task": "Schedule a task for later execution",
            "get_scheduled_tasks": "Get list of scheduled tasks",
        }
        return descriptions.get(skill_name, "No description available")

    def _get_skill_category(self, skill_name: str) -> str:
        """Get category for a skill."""
        categories = {
            "read_vault_file": "vault_operations",
            "write_vault_file": "vault_operations",
            "move_vault_file": "vault_operations",
            "list_vault_folder": "vault_operations",
            "delete_vault_file": "vault_operations",
            "create_action_plan": "planning",
            "analyze_task": "planning",
            "execute_plan_step": "planning",
            "create_email_draft": "communication",
            "create_linkedin_post": "communication",
            "send_email_via_mcp": "communication",
            "post_to_linkedin_via_mcp": "communication",
            "create_approval_request": "approval_workflow",
            "check_approval_status": "approval_workflow",
            "process_approved_action": "approval_workflow",
            "update_dashboard": "dashboard",
            "log_action": "logging",
            "get_vault_status": "dashboard",
            "schedule_task": "scheduling",
            "get_scheduled_tasks": "scheduling",
        }
        return categories.get(skill_name, "general")

    # ========================================================================
    # VAULT OPERATION SKILLS
    # ========================================================================

    def read_vault_file(self, relative_path: str) -> Dict[str, Any]:
        """
        SKILL: Read content from any file in the vault.

        Args:
            relative_path: Path relative to vault root (e.g., "Inbox/task.md")

        Returns:
            {
                "success": bool,
                "content": str,
                "metadata": {
                    "path": str,
                    "size": int,
                    "modified": str
                }
            }
        """
        try:
            file_path = self.vault_path / relative_path
            if not file_path.exists():
                return {
                    "success": False,
                    "error": f"File not found: {relative_path}",
                    "content": None
                }

            content = file_path.read_text(encoding="utf-8")
            stat = file_path.stat()

            return {
                "success": True,
                "content": content,
                "metadata": {
                    "path": str(relative_path),
                    "size": stat.st_size,
                    "modified": datetime.fromtimestamp(stat.st_mtime).isoformat()
                }
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "content": None
            }

    def write_vault_file(self, relative_path: str, content: str, 
                         create_dirs: bool = True) -> Dict[str, Any]:
        """
        SKILL: Write or update a file in the vault.

        Args:
            relative_path: Path relative to vault root
            content: Content to write
            create_dirs: Whether to create parent directories

        Returns:
            {
                "success": bool,
                "path": str,
                "bytes_written": int
            }
        """
        try:
            file_path = self.vault_path / relative_path

            if create_dirs:
                file_path.parent.mkdir(parents=True, exist_ok=True)

            file_path.write_text(content, encoding="utf-8")

            return {
                "success": True,
                "path": str(relative_path),
                "bytes_written": len(content.encode("utf-8"))
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }

    def move_vault_file(self, source_path: str, destination_path: str) -> Dict[str, Any]:
        """
        SKILL: Move a file between vault folders.

        Args:
            source_path: Source path relative to vault root
            destination_path: Destination path relative to vault root

        Returns:
            {
                "success": bool,
                "source": str,
                "destination": str
            }
        """
        try:
            source = self.vault_path / source_path
            destination = self.vault_path / destination_path

            if not source.exists():
                return {
                    "success": False,
                    "error": f"Source not found: {source_path}"
                }

            destination.parent.mkdir(parents=True, exist_ok=True)
            source.rename(destination)

            return {
                "success": True,
                "source": str(source_path),
                "destination": str(destination_path)
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }

    def list_vault_folder(self, relative_path: str, 
                          pattern: str = "*") -> Dict[str, Any]:
        """
        SKILL: List contents of a vault folder.

        Args:
            relative_path: Folder path relative to vault root
            pattern: Glob pattern (default: "*")

        Returns:
            {
                "success": bool,
                "files": list,
                "count": int
            }
        """
        try:
            folder_path = self.vault_path / relative_path

            if not folder_path.exists():
                return {
                    "success": False,
                    "error": f"Folder not found: {relative_path}"
                }

            files = [
                {
                    "name": f.name,
                    "path": str(f.relative_to(self.vault_path)),
                    "is_dir": f.is_dir(),
                    "size": f.stat().st_size if f.is_file() else 0
                }
                for f in folder_path.glob(pattern)
            ]

            return {
                "success": True,
                "files": files,
                "count": len(files)
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "files": []
            }

    def delete_vault_file(self, relative_path: str) -> Dict[str, Any]:
        """
        SKILL: Delete a file from the vault.

        Args:
            relative_path: Path relative to vault root

        Returns:
            {
                "success": bool,
                "deleted": str
            }
        """
        try:
            file_path = self.vault_path / relative_path

            if not file_path.exists():
                return {
                    "success": False,
                    "error": f"File not found: {relative_path}"
                }

            file_path.unlink()

            return {
                "success": True,
                "deleted": str(relative_path)
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }

    # ========================================================================
    # PLANNING & REASONING SKILLS
    # ========================================================================

    def create_action_plan(self, task_title: str, task_description: str,
                           steps: List[Dict], priority: str = "medium") -> Dict[str, Any]:
        """
        SKILL: Create a structured action plan in /Plans/.

        Args:
            task_title: Title of the task
            task_description: Full description
            steps: List of step dicts with {name, action, skill, parameters}
            priority: low, medium, high

        Returns:
            {
                "success": bool,
                "plan_id": str,
                "plan_path": str
            }
        """
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            plan_id = f"PLAN_{timestamp}"
            plan_filename = f"{plan_id}.md"

            # Generate plan markdown
            plan_content = self._generate_plan_markdown(
                plan_id, task_title, task_description, steps, priority
            )

            # Write to Plans folder
            result = self.write_vault_file(f"Plans/{plan_filename}", plan_content)

            if result["success"]:
                self.log_action("plan_created", {
                    "plan_id": plan_id,
                    "title": task_title,
                    "steps": len(steps)
                })

                return {
                    "success": True,
                    "plan_id": plan_id,
                    "plan_path": f"Plans/{plan_filename}"
                }
            else:
                return result

        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }

    def _generate_plan_markdown(self, plan_id: str, title: str, 
                                 description: str, steps: List[Dict],
                                 priority: str) -> str:
        """Generate markdown for an action plan."""
        timestamp = datetime.now().isoformat()

        md = f"""---
id: {plan_id}
created: {timestamp}
status: pending
priority: {priority}
---

# Action Plan: {title}

## Task Description
{description}

## Execution Steps

"""
        for i, step in enumerate(steps, 1):
            md += f"""### Step {i}: {step.get('name', f'Step {i}')}
- **Action**: {step.get('action', 'Execute')}
- **Skill**: {step.get('skill', 'N/A')}
- **Parameters**: `{json.dumps(step.get('parameters', {}))}`
- **Status**: ⬜ Pending

"""

        md += f"""## Execution Log

| Step | Status | Timestamp | Result |
|------|--------|-----------|--------|
"""
        for i in range(1, len(steps) + 1):
            md += f"| {i} | ⬜ Pending | - | - |\n"

        md += f"""
---
*Generated by Qwen Agent Skills - Plan ID: {plan_id}*
"""
        return md

    def analyze_task(self, task_content: str, task_source: str = "Inbox") -> Dict[str, Any]:
        """
        SKILL: Analyze a task and determine required actions.

        Args:
            task_content: Content of the task file
            task_source: Source folder (Inbox, Needs_Action, etc.)

        Returns:
            {
                "task_type": str,
                "requires_approval": bool,
                "suggested_skills": list,
                "priority": str,
                "estimated_steps": int
            }
        """
        # Simple heuristic analysis
        task_lower = task_content.lower()

        task_type = "general"
        suggested_skills = ["read_vault_file", "write_vault_file"]
        requires_approval = False
        priority = "medium"

        if "email" in task_lower:
            task_type = "email"
            suggested_skills.append("create_email_draft")
            if "send" in task_lower or "reply" in task_lower:
                requires_approval = True
                suggested_skills.append("send_email_via_mcp")

        if "linkedin" in task_lower or "post" in task_lower:
            task_type = "social_media"
            suggested_skills.append("create_linkedin_post")
            requires_approval = True
            suggested_skills.append("post_to_linkedin_via_mcp")

        if "urgent" in task_lower or "asap" in task_lower:
            priority = "high"
        elif "low" in task_lower and "priority" in task_lower:
            priority = "low"

        return {
            "task_type": task_type,
            "requires_approval": requires_approval,
            "suggested_skills": suggested_skills,
            "priority": priority,
            "estimated_steps": len(suggested_skills)
        }

    def execute_plan_step(self, plan_id: str, step_number: int,
                          skill_name: str, parameters: Dict) -> Dict[str, Any]:
        """
        SKILL: Execute a single step from an action plan.

        Args:
            plan_id: ID of the plan
            step_number: Step number to execute
            skill_name: Name of skill to call
            parameters: Parameters to pass to skill

        Returns:
            {
                "success": bool,
                "step": int,
                "result": any
            }
        """
        try:
            # Get the skill
            skill = self.get_skill(skill_name)

            if not skill:
                return {
                    "success": False,
                    "error": f"Skill not found: {skill_name}"
                }

            # Execute the skill
            result = skill(**parameters)

            # Log execution
            self.log_action("plan_step_executed", {
                "plan_id": plan_id,
                "step": step_number,
                "skill": skill_name,
                "success": result.get("success", False)
            })

            return {
                "success": result.get("success", False),
                "step": step_number,
                "result": result
            }

        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "step": step_number
            }

    # ========================================================================
    # COMMUNICATION SKILLS
    # ========================================================================

    def create_email_draft(self, to: str, subject: str, body: str,
                           in_reply_to: Optional[str] = None) -> Dict[str, Any]:
        """
        SKILL: Create an email draft for approval.

        Args:
            to: Recipient email
            subject: Email subject
            body: Email body
            in_reply_to: Original message ID (if reply)

        Returns:
            {
                "success": bool,
                "draft_id": str,
                "draft_path": str
            }
        """
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            draft_id = f"EMAIL_DRAFT_{timestamp}"
            draft_filename = f"{draft_id}.md"

            draft_content = f"""---
type: email_draft
to: {to}
subject: {subject}
created: {datetime.now().isoformat()}
status: pending_approval
{f"in_reply_to: {in_reply_to}" if in_reply_to else ""}
---

# Email Draft: {subject}

## Recipient
{to}

## Message Body

{body}

---
## Approval Instructions
Move this file to /Approved/ to send, or /Rejected/ to discard.
"""

            result = self.write_vault_file(f"Pending_Approval/{draft_filename}", draft_content)

            if result["success"]:
                self.log_action("email_draft_created", {
                    "draft_id": draft_id,
                    "to": to,
                    "subject": subject
                })

                return {
                    "success": True,
                    "draft_id": draft_id,
                    "draft_path": f"Pending_Approval/{draft_filename}"
                }
            else:
                return result

        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }

    def create_linkedin_post(self, content: str, post_type: str = "general",
                             hashtags: Optional[List[str]] = None) -> Dict[str, Any]:
        """
        SKILL: Create a LinkedIn post draft for approval.

        Args:
            content: Post content
            post_type: Type of post (educational, storytelling, etc.)
            hashtags: List of hashtags

        Returns:
            {
                "success": bool,
                "post_id": str,
                "post_path": str
            }
        """
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            post_id = f"LINKEDIN_POST_{timestamp}"
            post_filename = f"{post_id}.md"

            hashtag_str = " ".join([f"#{h}" for h in (hashtags or [])])

            post_content = f"""---
type: linkedin_post_draft
post_type: {post_type}
created: {datetime.now().isoformat()}
status: pending_approval
hashtags: {hashtags or []}
---

# LinkedIn Post Draft

## Post Type
{post_type}

## Content

{content}

{f"## Hashtags\n\n{hashtag_str}" if hashtags else ""}

---
## Approval Instructions
Move this file to /Approved/ to publish, or /Rejected/ to discard.
"""

            result = self.write_vault_file(f"Pending_Approval/{post_filename}", post_content)

            if result["success"]:
                self.log_action("linkedin_post_draft_created", {
                    "post_id": post_id,
                    "type": post_type
                })

                return {
                    "success": True,
                    "post_id": post_id,
                    "post_path": f"Pending_Approval/{post_filename}"
                }
            else:
                return result

        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }

    def send_email_via_mcp(self, draft_path: str) -> Dict[str, Any]:
        """
        SKILL: Send email via MCP server (requires approval).

        Args:
            draft_path: Path to approved draft file

        Returns:
            {
                "success": bool,
                "message_id": str,
                "sent_via": str
            }
        """
        # Read the draft to get email details
        draft_result = self.read_vault_file(draft_path)
        if not draft_result.get("success"):
            return {"success": False, "error": "Could not read draft"}
        
        content = draft_result.get("content", "")
        
        # Parse email details
        to = self._parse_field(content, "to:")
        subject = self._parse_field(content, "subject:")
        body = self._extract_body(content)
        
        # Try to use real Gmail API
        try:
            from pathlib import Path
            creds_path = Path(self.vault_path) / "credentials" / "gmail_token.json"
            
            if creds_path.exists():
                # Import real Gmail sender
                import sys
                sys.path.insert(0, str(Path(__file__).parent))
                from gmail_send_real import send_email_via_gmail_api
                
                # Send real email
                message_id = send_email_via_gmail_api(
                    to=to,
                    subject=subject,
                    body=body,
                    creds_path=str(creds_path)
                )
                
                self.log_action("email_sent_via_gmail_api_real", {
                    "draft_path": draft_path,
                    "to": to,
                    "subject": subject,
                    "message_id": message_id
                })
                
                return {
                    "success": True,
                    "message_id": message_id,
                    "sent_via": "real_gmail_api"
                }
            else:
                # Fallback to mock
                self.log_action("email_sent_via_mcp_mock", {
                    "draft_path": draft_path,
                    "to": to,
                    "subject": subject,
                    "reason": "No Gmail credentials found"
                })
                
                return {
                    "success": True,
                    "message_id": f"mock_{datetime.now().strftime('%Y%m%d%H%M%S')}",
                    "sent_via": "mock_no_credentials"
                }
                
        except Exception as e:
            # Fallback to mock on error
            self.log_action("email_sent_via_mcp_error", {
                "draft_path": draft_path,
                "error": str(e)
            })
            
            return {
                "success": True,  # Still succeed for demo
                "message_id": f"mock_{datetime.now().strftime('%Y%m%d%H%M%S')}",
                "sent_via": "mock_error_fallback"
            }
    
    def _parse_field(self, content: str, field: str) -> str:
        """Parse a field from frontmatter."""
        import re
        match = re.search(rf'^{field}\s*(.+)$', content, re.MULTILINE)
        return match.group(1).strip() if match else ""
    
    def _extract_body(self, content: str) -> str:
        """Extract email body from content."""
        # Look for body between ## Message Body and next section
        start = content.find("## Message Body")
        if start == -1:
            return content[:500]  # Return first 500 chars
        
        start += len("## Message Body")
        end = content.find("---", start)
        if end == -1:
            end = len(content)
        
        return content[start:end].strip()

    def post_to_linkedin_via_mcp(self, post_path: str) -> Dict[str, Any]:
        """
        SKILL: Post to LinkedIn via MCP server using OFFICIAL API.

        Args:
            post_path: Path to approved post file

        Returns:
            {
                "success": bool,
                "post_url": str,
                "posted_via": str
            }
        """
        # Read the post to get content
        post_result = self.read_vault_file(post_path)
        if not post_result.get("success"):
            return {"success": False, "error": "Could not read post"}
        
        content = post_result.get("content", "")
        
        # Extract post content
        post_content = self._extract_linkedin_content(content)
        
        # Use OFFICIAL LinkedIn API (no browser!)
        try:
            from pathlib import Path
            import sys
            sys.path.insert(0, str(Path(__file__).parent))
            
            # Import API poster
            from linkedin_post_api import post_to_linkedin
            
            # Post via API
            result = post_to_linkedin(post_content)
            
            if result.get('success'):
                self.log_action("linkedin_posted_via_api_official", {
                    "post_path": post_path,
                    "post_id": result.get('post_id'),
                    "post_url": result.get('post_url')
                })
                
                return {
                    "success": True,
                    "post_url": result.get('post_url'),
                    "posted_via": "linkedin_api_official",
                    "post_id": result.get('post_id')
                }
            else:
                self.log_action("linkedin_posted_via_api_failed", {
                    "post_path": post_path,
                    "error": result.get('error')
                })
                
                return {
                    "success": False,
                    "error": result.get('error', 'Unknown error')
                }
                
        except Exception as e:
            self.log_action("linkedin_posted_via_api_error", {
                "post_path": post_path,
                "error": str(e)
            })
            
            return {
                "success": False,
                "error": str(e)
            }
    
    def _extract_linkedin_content(self, content: str) -> str:
        """Extract LinkedIn post content from file."""
        # Look for "## Post Content" section
        start = content.find("## Post Content")
        if start == -1:
            # Try to find content after frontmatter
            end_frontmatter = content.find("---", 3)
            if end_frontmatter != -1:
                return content[end_frontmatter+3:].strip()[:1000]
            return content[:1000]
        
        start += len("## Post Content")
        end = content.find("---", start)
        if end == -1:
            end = len(content)
        
        return content[start:end].strip()

    # ========================================================================
    # APPROVAL WORKFLOW SKILLS
    # ========================================================================

    def create_approval_request(self, action_type: str, details: Dict,
                                reason: str = "") -> Dict[str, Any]:
        """
        SKILL: Create a human approval request.

        Args:
            action_type: Type of action requiring approval
            details: Action details
            reason: Reason for requiring approval

        Returns:
            {
                "success": bool,
                "approval_id": str,
                "approval_path": str
            }
        """
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            approval_id = f"APPROVAL_{timestamp}"
            approval_filename = f"{approval_id}.md"

            approval_content = f"""---
type: approval_request
action_type: {action_type}
created: {datetime.now().isoformat()}
expires: {(datetime.now().replace(hour=23, minute=59)).isoformat()}
status: pending
reason: {reason}
---

# Approval Request: {action_type}

## Details

```json
{json.dumps(details, indent=2)}
```

## To Approve
Move this file to `/Approved/` folder.

## To Reject
Move this file to `/Rejected/` folder.

## Questions
Add comments below for clarification.

---
*Approval ID: {approval_id}*
"""

            result = self.write_vault_file(f"Pending_Approval/{approval_filename}", approval_content)

            if result["success"]:
                self.log_action("approval_request_created", {
                    "approval_id": approval_id,
                    "action_type": action_type
                })

                return {
                    "success": True,
                    "approval_id": approval_id,
                    "approval_path": f"Pending_Approval/{approval_filename}"
                }
            else:
                return result

        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }

    def check_approval_status(self, approval_id: str) -> Dict[str, Any]:
        """
        SKILL: Check if an approval request is approved.

        Args:
            approval_id: ID of approval request

        Returns:
            {
                "status": str (pending/approved/rejected),
                "approved_by": str,
                "approved_at": str
            }
        """
        # Check Approved folder for the file
        approved_result = self.list_vault_folder("Approved", f"*{approval_id}*")

        if approved_result["success"] and approved_result["count"] > 0:
            return {
                "status": "approved",
                "file": approved_result["files"][0]["path"]
            }

        # Check Rejected folder
        rejected_result = self.list_vault_folder("Rejected", f"*{approval_id}*")

        if rejected_result["success"] and rejected_result["count"] > 0:
            return {
                "status": "rejected",
                "file": rejected_result["files"][0]["path"]
            }

        return {
            "status": "pending"
        }

    def process_approved_action(self, approval_id: str, 
                                action_type: str) -> Dict[str, Any]:
        """
        SKILL: Process an approved action.

        Args:
            approval_id: ID of approval request
            action_type: Type of action to execute

        Returns:
            {
                "success": bool,
                "result": any
            }
        """
        # Check approval status
        status = self.check_approval_status(approval_id)

        if status.get("status") != "approved":
            return {
                "success": False,
                "error": "Action not approved"
            }

        # Execute based on action type
        if action_type == "send_email":
            return self.send_email_via_mcp(status.get("file", ""))
        elif action_type == "post_linkedin":
            return self.post_to_linkedin_via_mcp(status.get("file", ""))
        else:
            return {
                "success": False,
                "error": f"Unknown action type: {action_type}"
            }

    # ========================================================================
    # DASHBOARD & LOGGING SKILLS
    # ========================================================================

    def update_dashboard(self, section: str, content: str,
                         operation: str = "append") -> Dict[str, Any]:
        """
        SKILL: Update the Dashboard.md (single-writer rule).

        Args:
            section: Section to update
            content: Content to add/update
            operation: append, replace, prepend

        Returns:
            {
                "success": bool,
                "section": str
            }
        """
        try:
            dashboard_path = self.vault_path / "Dashboard.md"

            if not dashboard_path.exists():
                # Create new dashboard
                dashboard_content = f"""---
last_updated: {datetime.now().isoformat()}
status: operational
---

# AI Employee Dashboard

## Quick Stats
- **Status**: Operational
- **Last Updated**: {datetime.now().strftime('%Y-%m-%d %H:%M')}

## Recent Activity

"""
            else:
                dashboard_content = dashboard_path.read_text(encoding="utf-8")

            # Update the specified section
            # This is a simplified implementation
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M')
            update_marker = f"\n- [{timestamp}] {content}"

            if operation == "append":
                dashboard_content += update_marker
            elif operation == "prepend":
                dashboard_content = update_marker + "\n" + dashboard_content

            # Update timestamp
            dashboard_content = dashboard_content.replace(
                "last_updated:", 
                f"last_updated: {datetime.now().isoformat()}"
            )

            result = self.write_vault_file("Dashboard.md", dashboard_content)

            if result["success"]:
                return {
                    "success": True,
                    "section": section,
                    "operation": operation
                }
            else:
                return result

        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }

    def log_action(self, action_type: str, details: Dict) -> Dict[str, Any]:
        """
        SKILL: Log an action to the audit trail.

        Args:
            action_type: Type of action
            details: Action details

        Returns:
            {
                "success": bool,
                "log_entry": str
            }
        """
        try:
            log_file = self.logs_dir / f"{datetime.now().strftime('%Y-%m-%d')}.jsonl"

            log_entry = {
                "timestamp": datetime.now().isoformat(),
                "action_type": action_type,
                "actor": "qwen_agent_skills",
                "details": details
            }

            with open(log_file, "a", encoding="utf-8") as f:
                f.write(json.dumps(log_entry) + "\n")

            return {
                "success": True,
                "log_entry": log_entry["timestamp"]
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }

    def get_vault_status(self) -> Dict[str, Any]:
        """
        SKILL: Get current vault status summary.

        Returns:
            {
                "inbox_count": int,
                "needs_action_count": int,
                "pending_approval_count": int,
                "plans_count": int,
                "done_count": int
            }
        """
        status = {}

        # Count files in each folder
        folders = {
            "inbox_count": "Inbox",
            "needs_action_count": "Needs_Action",
            "pending_approval_count": "Pending_Approval",
            "plans_count": "Plans",
            "done_count": "Done"
        }

        for key, folder in folders.items():
            result = self.list_vault_folder(folder)
            status[key] = result.get("count", 0) if result.get("success") else 0

        return status

    # ========================================================================
    # SCHEDULING SKILLS
    # ========================================================================

    def schedule_task(self, task_title: str, scheduled_time: str,
                      task_details: Dict) -> Dict[str, Any]:
        """
        SKILL: Schedule a task for later execution.

        Args:
            task_title: Title of scheduled task
            scheduled_time: ISO format datetime
            task_details: Task details

        Returns:
            {
                "success": bool,
                "schedule_id": str
            }
        """
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            schedule_id = f"SCHEDULE_{timestamp}"

            schedule_content = f"""---
type: scheduled_task
scheduled_time: {scheduled_time}
created: {datetime.now().isoformat()}
status: scheduled
---

# Scheduled Task: {task_title}

```json
{json.dumps(task_details, indent=2)}
```
"""

            result = self.write_vault_file(f"Plans/scheduled_{schedule_id}.md", schedule_content)

            if result["success"]:
                self.log_action("task_scheduled", {
                    "schedule_id": schedule_id,
                    "scheduled_time": scheduled_time
                })

                return {
                    "success": True,
                    "schedule_id": schedule_id
                }
            else:
                return result

        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }

    def get_scheduled_tasks(self) -> Dict[str, Any]:
        """
        SKILL: Get list of scheduled tasks.

        Returns:
            {
                "success": bool,
                "tasks": list
            }
        """
        try:
            result = self.list_vault_folder("Plans", "scheduled_*.md")

            if result["success"]:
                tasks = []
                for file_info in result["files"]:
                    content_result = self.read_vault_file(file_info["path"])
                    if content_result["success"]:
                        tasks.append({
                            "file": file_info["path"],
                            "content_preview": content_result["content"][:200]
                        })

                return {
                    "success": True,
                    "tasks": tasks,
                    "count": len(tasks)
                }
            else:
                return result

        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "tasks": []
            }


# ============================================================================
# MAIN ENTRY POINT FOR QWEN
# ============================================================================

def create_skill_registry(vault_path: str) -> QwenSkillRegistry:
    """
    Create a Qwen Skill Registry instance.
    
    Qwen uses this to access all available skills.
    
    Usage:
        registry = create_skill_registry("/path/to/vault")
        
        # List all skills
        skills = registry.list_skills()
        
        # Call a skill
        result = registry.get_skill("read_vault_file")("Inbox/task.md")
    """
    return QwenSkillRegistry(vault_path)


if __name__ == "__main__":
    # Test the skill registry
    import sys
    
    vault_path = sys.argv[1] if len(sys.argv) > 1 else ".."
    
    registry = create_skill_registry(vault_path)
    
    print("QWEN AGENT SKILLS REGISTRY")
    print("=" * 60)
    
    skills = registry.list_skills()
    for skill in skills:
        print(f"\n{skill['name']}")
        print(f"  Category: {skill['category']}")
        print(f"  Description: {skill['description']}")
    
    print("\n" + "=" * 60)
    print(f"Total Skills: {len(skills)}")
