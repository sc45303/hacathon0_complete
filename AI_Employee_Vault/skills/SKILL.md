# Agent Skills - Bronze Tier

## Overview

This document defines the Agent Skills implemented for the Bronze Tier of the AI Employee. All AI functionality is implemented as [Agent Skills](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) that Claude Code can invoke.

---

## Skill 1: File Reading

### Skill Name
`read_vault_file`

### Purpose
Read any Markdown file from the Obsidian vault and return its content for processing.

### Inputs
- `file_path` (required): Relative path within vault (e.g., "Needs_Action/FILE_example.md")
- `include_metadata` (optional): Include file metadata like size, modified date (default: true)

### Outputs
- `content`: Full text content of the file
- `metadata`: File information (size, created, modified)
- `error`: Error message if file not found or unreadable

### Implementation
```python
def read_vault_file(file_path: str, include_metadata: bool = True) -> dict:
    """
    Read a file from the vault.
    
    Args:
        file_path: Path relative to vault root
        include_metadata: Whether to include file metadata
    
    Returns:
        Dictionary with content and metadata
    """
    from pathlib import Path
    from datetime import datetime
    
    vault_root = Path.cwd()  # Assuming running from vault
    full_path = vault_root / file_path
    
    if not full_path.exists():
        return {"error": f"File not found: {file_path}"}
    
    try:
        content = full_path.read_text(encoding='utf-8')
        result = {"content": content}
        
        if include_metadata:
            stat = full_path.stat()
            result["metadata"] = {
                "size": stat.st_size,
                "created": datetime.fromtimestamp(stat.st_ctime).isoformat(),
                "modified": datetime.fromtimestamp(stat.st_mtime).isoformat()
            }
        
        return result
    except Exception as e:
        return {"error": str(e)}
```

### Testing
```bash
# Test reading a file
claude "Read the file Needs_Action/FILE_test.md using read_vault_file skill"
```

---

## Skill 2: File Writing

### Skill Name
`write_vault_file`

### Purpose
Create or update a Markdown file in the Obsidian vault.

### Inputs
- `file_path` (required): Relative path within vault
- `content` (required): Text content to write
- `overwrite` (optional): Allow overwriting existing files (default: false)

### Outputs
- `success`: Boolean indicating if write succeeded
- `path`: Full path to written file
- `error`: Error message if write failed

### Implementation
```python
def write_vault_file(file_path: str, content: str, overwrite: bool = False) -> dict:
    """
    Write a file to the vault.
    
    Args:
        file_path: Path relative to vault root
        content: Content to write
        overwrite: Whether to overwrite existing files
    
    Returns:
        Dictionary with success status and path
    """
    from pathlib import Path
    
    vault_root = Path.cwd()
    full_path = vault_root / file_path
    
    # Check if file exists
    if full_path.exists() and not overwrite:
        return {"error": f"File already exists: {file_path}. Use overwrite=true to replace."}
    
    try:
        # Create parent directories if needed
        full_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Write content
        full_path.write_text(content, encoding='utf-8')
        
        return {"success": True, "path": str(full_path)}
    except Exception as e:
        return {"error": str(e)}
```

### Testing
```bash
# Test writing a file
claude "Create a new file Plans/PLAN_test.md with content '# Test Plan' using write_vault_file skill"
```

---

## Skill 3: File Movement

### Skill Name
`move_vault_file`

### Purpose
Move a file from one vault folder to another (e.g., Needs_Action → Done).

### Inputs
- `source_path` (required): Current file path relative to vault
- `dest_path` (required): Destination path relative to vault
- `preserve_metadata` (optional): Keep original file timestamps (default: true)

### Outputs
- `success`: Boolean indicating if move succeeded
- `source`: Original path
- `destination`: New path
- `error`: Error message if move failed

### Implementation
```python
def move_vault_file(source_path: str, dest_path: str, preserve_metadata: bool = True) -> dict:
    """
    Move a file within the vault.
    
    Args:
        source_path: Source path relative to vault root
        dest_path: Destination path relative to vault root
        preserve_metadata: Whether to preserve file timestamps
    
    Returns:
        Dictionary with success status and paths
    """
    from pathlib import Path
    import shutil
    
    vault_root = Path.cwd()
    source = vault_root / source_path
    dest = vault_root / dest_path
    
    if not source.exists():
        return {"error": f"Source file not found: {source_path}"}
    
    try:
        # Create destination directory if needed
        dest.parent.mkdir(parents=True, exist_ok=True)
        
        # Move file
        if preserve_metadata:
            shutil.copy2(source, dest)
            source.unlink()
        else:
            source.rename(dest)
        
        return {
            "success": True,
            "source": source_path,
            "destination": dest_path
        }
    except Exception as e:
        return {"error": str(e)}
```

### Testing
```bash
# Test moving a file
claude "Move FILE_test.md from Needs_Action to Done using move_vault_file skill"
```

---

## Skill 4: List Folder Contents

### Skill Name
`list_vault_folder`

### Purpose
List all files in a vault folder with optional filtering.

### Inputs
- `folder_path` (required): Folder path relative to vault
- `filter_extension` (optional): Filter by file extension (e.g., ".md")
- `include_subfolders` (optional): Include files in subfolders (default: false)

### Outputs
- `files`: List of file names
- `count`: Total number of files
- `error`: Error message if folder not found

### Implementation
```python
def list_vault_folder(folder_path: str, filter_extension: str = None, include_subfolders: bool = False) -> dict:
    """
    List files in a vault folder.
    
    Args:
        folder_path: Folder path relative to vault root
        filter_extension: Filter by extension (e.g., ".md")
        include_subfolders: Whether to include subfolder contents
    
    Returns:
        Dictionary with file list and count
    """
    from pathlib import Path
    
    vault_root = Path.cwd()
    folder = vault_root / folder_path
    
    if not folder.exists() or not folder.is_dir():
        return {"error": f"Folder not found: {folder_path}"}
    
    try:
        if include_subfolders:
            files = [f.name for f in folder.rglob('*') if f.is_file()]
        else:
            files = [f.name for f in folder.iterdir() if f.is_file()]
        
        # Apply extension filter
        if filter_extension:
            files = [f for f in files if f.endswith(filter_extension)]
        
        return {
            "files": sorted(files),
            "count": len(files)
        }
    except Exception as e:
        return {"error": str(e)}
```

### Testing
```bash
# Test listing folder
claude "List all .md files in Needs_Action folder using list_vault_folder skill"
```

---

## Skill 5: Create Plan

### Skill Name
`create_action_plan`

### Purpose
Create a Plan.md file for multi-step task execution.

### Inputs
- `task_name` (required): Name/identifier for the task
- `objective` (required): Clear statement of what needs to be accomplished
- `steps` (required): List of action items (checkboxes)
- `requires_approval` (optional): List of steps needing human approval

### Outputs
- `success`: Boolean indicating if plan created
- `plan_path`: Path to created Plan.md
- `error`: Error message if creation failed

### Implementation
```python
def create_action_plan(task_name: str, objective: str, steps: list, requires_approval: list = None) -> dict:
    """
    Create a Plan.md file for task execution.
    
    Args:
        task_name: Name identifier for the task
        objective: What needs to be accomplished
        steps: List of action items
        requires_approval: Steps needing human approval
    
    Returns:
        Dictionary with success status and plan path
    """
    from pathlib import Path
    from datetime import datetime
    
    # Generate plan content
    timestamp = datetime.now().isoformat()
    safe_name = task_name.replace(' ', '_').replace('/', '_')
    
    content = f"""---
type: action_plan
task_name: {task_name}
created: {timestamp}
status: pending
---

# Action Plan: {task_name}

## Objective
{objective}

## Steps
"""
    
    for i, step in enumerate(steps, 1):
        approval_note = " (REQUIRES APPROVAL)" if step in (requires_approval or []) else ""
        content += f"- [ ] {i}. {step}{approval_note}\n"
    
    content += f"""
## Notes
- Created: {timestamp}
- Tier: Bronze (draft-only, approval required for sensitive actions)

---
*Generated by AI Employee - Bronze Tier*
"""
    
    # Write plan file
    plan_filename = f"PLAN_{safe_name}.md"
    plan_path = Path.cwd() / 'Plans' / plan_filename
    
    try:
        plan_path.parent.mkdir(parents=True, exist_ok=True)
        plan_path.write_text(content, encoding='utf-8')
        
        return {
            "success": True,
            "plan_path": str(plan_path)
        }
    except Exception as e:
        return {"error": str(e)}
```

### Testing
```bash
# Test creating a plan
claude "Create a plan for processing invoice request with steps: 1) Read request, 2) Generate invoice, 3) Send for approval using create_action_plan skill"
```

---

## Skill 6: Request Approval

### Skill Name
`request_human_approval`

### Purpose
Create an approval request file for human review (Human-in-the-Loop pattern).

### Inputs
- `action_type` (required): Type of action (e.g., "email_send", "payment", "file_delete")
- `description` (required): Clear description of what will be done
- `details` (required): Full details including recipients, amounts, etc.
- `expiry_hours` (optional): Hours until request expires (default: 24)

### Outputs
- `success`: Boolean indicating if request created
- `approval_path`: Path to approval request file
- `instructions`: Instructions for human to approve/reject

### Implementation
```python
def request_human_approval(action_type: str, description: str, details: dict, expiry_hours: int = 24) -> dict:
    """
    Create an approval request file for human review.
    
    Args:
        action_type: Type of action requiring approval
        description: Brief description
        details: Full details dictionary
        expiry_hours: Hours until expiration
    
    Returns:
        Dictionary with success status and approval path
    """
    from pathlib import Path
    from datetime import datetime, timedelta
    
    now = datetime.now()
    expiry = now + timedelta(hours=expiry_hours)
    
    # Generate safe filename
    timestamp = now.strftime('%Y%m%d_%H%M%S')
    safe_desc = description[:30].replace(' ', '_')
    filename = f"APPROVAL_{action_type}_{safe_desc}_{timestamp}.md"
    
    # Build details section
    details_text = "\n".join([f"- **{k}**: {v}" for k, v in details.items()])
    
    content = f"""---
type: approval_request
action: {action_type}
created: {now.isoformat()}
expires: {expiry.isoformat()}
status: pending
---

# Approval Request: {description}

## Action Type
{action_type}

## Description
{description}

## Details
{details_text}

## Instructions

### To Approve
1. Review the details above
2. Move this file to the `/Approved` folder
3. The AI will execute the action automatically

### To Reject
1. Move this file to the `/Rejected` folder
2. Add a comment explaining why (optional)

### To Request Changes
1. Add comments below with questions
2. Move file back to `/Pending_Approval`

## Comments
<!-- Add comments below -->

---
*Created by AI Employee - Bronze Tier*
*Expires: {expiry.strftime('%Y-%m-%d %H:%M')}*
"""
    
    # Write approval request
    approval_path = Path.cwd() / 'Pending_Approval' / filename
    
    try:
        approval_path.parent.mkdir(parents=True, exist_ok=True)
        approval_path.write_text(content, encoding='utf-8')
        
        return {
            "success": True,
            "approval_path": str(approval_path),
            "instructions": "Move to /Approved to approve, /Rejected to reject"
        }
    except Exception as e:
        return {"error": str(e)}
```

### Testing
```bash
# Test approval request
claude "Create an approval request to send email to client@example.com with subject 'Invoice' using request_human_approval skill"
```

---

## Skill 7: Update Dashboard

### Skill Name
`update_dashboard`

### Purpose
Update the Dashboard.md with new activity or status information.

### Inputs
- `section` (required): Section to update (e.g., "Recent Activity", "Alerts")
- `content` (required): Content to add
- `priority` (optional): Priority level for alerts (low, medium, high)

### Outputs
- `success`: Boolean indicating if update succeeded
- `message`: Confirmation message
- `error`: Error message if update failed

### Implementation
```python
def update_dashboard(section: str, content: str, priority: str = "medium") -> dict:
    """
    Update Dashboard.md with new information.
    
    Args:
        section: Section to update
        content: Content to add
        priority: Priority level (for alerts)
    
    Returns:
        Dictionary with success status
    """
    from pathlib import Path
    from datetime import datetime
    
    dashboard_path = Path.cwd() / 'Dashboard.md'
    
    if not dashboard_path.exists():
        return {"error": "Dashboard.md not found"}
    
    try:
        content_lines = content.split('\n')
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M')
        
        # Format content based on section
        if section == "Recent Activity":
            formatted = f"- [{timestamp}] {content}"
        elif section == "Alerts":
            icon = "⚠️" if priority in ["high", "medium"] else "ℹ️"
            formatted = f"- {icon} {content}"
        else:
            formatted = content
        
        # Read current dashboard
        dashboard_content = dashboard_path.read_text(encoding='utf-8')
        lines = dashboard_content.split('\n')
        
        # Find section and add content
        new_lines = []
        added = False
        
        for i, line in enumerate(lines):
            new_lines.append(line)
            if line.startswith(f'## {section}') and not added:
                new_lines.append(formatted)
                added = True
        
        if not added:
            return {"error": f"Section '{section}' not found in Dashboard"}
        
        # Write updated dashboard
        dashboard_path.write_text('\n'.join(new_lines), encoding='utf-8')
        
        return {
            "success": True,
            "message": f"Dashboard updated: {section}"
        }
    except Exception as e:
        return {"error": str(e)}
```

### Testing
```bash
# Test dashboard update
claude "Update Dashboard Recent Activity with 'Processed FILE_invoice.md' using update_dashboard skill"
```

---

## Skill 8: Log Action

### Skill Name
`log_action`

### Purpose
Log an action to the audit log for compliance and review.

### Inputs
- `action_type` (required): Type of action (e.g., "file_read", "email_draft")
- `details` (required): Description of what was done
- `status` (required): success, failed, pending
- `result` (optional): Outcome details

### Outputs
- `success`: Boolean indicating if log written
- `log_path`: Path to log file
- `error`: Error message if logging failed

### Implementation
```python
def log_action(action_type: str, details: str, status: str, result: str = "") -> dict:
    """
    Log an action to the audit log.
    
    Args:
        action_type: Type of action
        details: Description of action
        status: success, failed, or pending
        result: Outcome details
    
    Returns:
        Dictionary with success status and log path
    """
    from pathlib import Path
    from datetime import datetime
    import json
    
    logs_folder = Path.cwd() / 'Logs'
    logs_folder.mkdir(parents=True, exist_ok=True)
    
    today = datetime.now().strftime('%Y-%m-%d')
    log_file = logs_folder / f"{today}.json"
    
    # Load existing logs or create new list
    if log_file.exists():
        try:
            logs = json.loads(log_file.read_text(encoding='utf-8'))
        except:
            logs = []
    else:
        logs = []
    
    # Create log entry
    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "action_type": action_type,
        "actor": "claude_code",
        "details": details,
        "status": status,
        "result": result,
        "tier": "bronze"
    }
    logs.append(log_entry)
    
    try:
        log_file.write_text(json.dumps(logs, indent=2), encoding='utf-8')
        
        return {
            "success": True,
            "log_path": str(log_file)
        }
    except Exception as e:
        return {"error": str(e)}
```

### Testing
```bash
# Test logging
claude "Log action 'file_processed' with details 'Processed FILE_test.md' status 'success' using log_action skill"
```

---

## Usage Instructions

### Loading Skills in Claude Code

To use these skills with Claude Code:

1. **Option 1: Include in prompt**
   ```
   You have access to these skills: read_vault_file, write_vault_file, 
   move_vault_file, list_vault_folder, create_action_plan, 
   request_human_approval, update_dashboard, log_action
   
   Use them to complete tasks in the Obsidian vault.
   ```

2. **Option 2: Create skill definitions**
   - Save each skill as a separate `.md` file in `/skills/` folder
   - Reference skills folder when starting Claude

3. **Option 3: Use Claude Code custom instructions**
   - Add skill definitions to `.claude/settings.md`
   - Skills automatically available in all sessions

### Example Workflow

```bash
# Start Claude with task
claude "Process all files in Needs_Action folder"

# Claude will:
1. Use list_vault_folder to see pending files
2. Use read_vault_file to read each file
3. Use create_action_plan for multi-step tasks
4. Use request_human_approval for sensitive actions
5. Use move_vault_file to move completed items to Done
6. Use update_dashboard to record activity
7. Use log_action to audit all actions
8. Use generate_invoice to create invoices (when needed)
```

---

## Skill 9: Generate Invoice

### Skill Name
`generate_invoice`

### Purpose
Create a new invoice file using the template in /Templates/Invoice_Template.md.

### Inputs
- `client_name` (required): Name of the client
- `client_email` (required): Client's email address
- `amount` (required): Invoice amount
- `description` (required): Description of services/products
- `invoice_number` (optional): Custom invoice number (auto-generated if not provided)
- `due_days` (optional): Days until due (default: 15)

### Outputs
- `success`: Boolean indicating if invoice created
- `invoice_path`: Path to created invoice file
- `invoice_number`: Generated or provided invoice number
- `error`: Error message if creation failed

### Implementation
```python
def generate_invoice(client_name: str, client_email: str, amount: float, 
                     description: str, invoice_number: str = None, 
                     due_days: int = 15) -> dict:
    """
    Generate an invoice using the template.
    
    Args:
        client_name: Name of the client
        client_email: Client's email address
        amount: Invoice amount
        description: Description of services
        invoice_number: Custom invoice number (optional)
        due_days: Days until due (default: 15)
    
    Returns:
        Dictionary with success status and invoice path
    """
    from pathlib import Path
    from datetime import datetime, timedelta
    
    # Generate invoice number if not provided
    if not invoice_number:
        today = datetime.now()
        invoice_number = f"INV-{today.year}-{today.month:02d}-{today.day:02d}"
    
    # Read template
    template_path = Path.cwd() / 'Templates' / 'Invoice_Template.md'
    if not template_path.exists():
        return {"error": "Invoice template not found"}
    
    template = template_path.read_text(encoding='utf-8')
    
    # Calculate dates
    today = datetime.now()
    due_date = today + timedelta(days=due_days)
    
    # Replace placeholders (simplified - full implementation in skill)
    invoice_content = template.replace('[Client Name]', client_name)
    invoice_content = invoice_content.replace('INV-2026-001', invoice_number)
    invoice_content = invoice_content.replace('$[Amount]', f'${amount:.2f}')
    invoice_content = invoice_content.replace('[Service/Product Description]', description)
    
    # Save invoice
    invoice_filename = f"INV_{client_name.replace(' ', '_')}_{today.strftime('%Y-%m')}.md"
    invoice_path = Path.cwd() / 'Invoices' / invoice_filename
    
    try:
        invoice_path.parent.mkdir(parents=True, exist_ok=True)
        invoice_path.write_text(invoice_content, encoding='utf-8')
        
        return {
            "success": True,
            "invoice_path": str(invoice_path),
            "invoice_number": invoice_number,
            "amount": amount,
            "due_date": due_date.strftime('%Y-%m-%d')
        }
    except Exception as e:
        return {"error": str(e)}
```

### Testing
```bash
# Test invoice generation
claude "Generate an invoice for Client A for $1,500 for 'Web Development Services' using generate_invoice skill"
```

---

## Skill Development Guidelines

When creating new skills for future tiers:

1. **Follow the template structure** (Name, Purpose, Inputs, Outputs, Implementation, Testing)
2. **Keep skills atomic** - one responsibility per skill
3. **Include error handling** - always return error information
4. **Document thoroughly** - clear inputs and outputs
5. **Test each skill** - provide example usage
6. **Maintain backward compatibility** - don't break existing skills

---

## Version History

| Version | Date | Skills Added | Tier |
|---------|------|--------------|------|
| 0.1 | 2026-02-28 | 9 Bronze skills (read, write, move, list, plan, approval, dashboard, log, invoice) | Bronze |

---

*All AI functionality in Bronze Tier is implemented through these 9 Agent Skills.*
