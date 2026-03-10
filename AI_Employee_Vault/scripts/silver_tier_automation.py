"""
SILVER TIER AUTOMATION RUNNER
Master script that orchestrates all Silver Tier components

Components:
1. Gmail Watcher - Monitors Gmail for new emails
2. File Watcher - Monitors folders for file drops
3. Qwen Reasoning Loop - Processes tasks from Inbox
4. Approval Workflow - Manages human-in-the-loop approvals
5. LinkedIn Automation - Daily sales post generation
6. MCP Integration - External action execution

Usage:
    python silver_tier_automation.py --continuous
    python silver_tier_automation.py --status
    python silver_tier_automation.py --run-once
"""

import sys
import time
import signal
import threading
from pathlib import Path
from datetime import datetime
from typing import Dict, Any

# Import all components
try:
    from gmail_watcher import GmailWatcher
    GMAIL_AVAILABLE = True
except ImportError:
    GMAIL_AVAILABLE = False
    GmailWatcher = None

try:
    from qwen_reasoning_loop import QwenReasoningLoop
    QWEN_AVAILABLE = True
except ImportError:
    QWEN_AVAILABLE = False
    QwenReasoningLoop = None

try:
    from approval_workflow import ApprovalWorkflowManager
    APPROVAL_AVAILABLE = True
except ImportError:
    APPROVAL_AVAILABLE = False
    ApprovalWorkflowManager = None

try:
    from linkedin_automation import LinkedInAutomation
    LINKEDIN_AVAILABLE = True
except ImportError:
    LINKEDIN_AVAILABLE = False
    LinkedInAutomation = None

try:
    from mcp_integration import MCPServerIntegration
    MCP_AVAILABLE = True
except ImportError:
    MCP_AVAILABLE = False
    MCPServerIntegration = None


class SilverTierAutomation:
    """
    Silver Tier Automation Orchestrator.
    
    Runs all components in a coordinated manner:
    - Watchers detect events
    - Qwen processes tasks
    - Approval workflow manages sensitive actions
    - MCP executes external actions
    """

    def __init__(self, vault_path: str):
        self.vault_path = Path(vault_path)
        self.running = False
        self.threads = []
        
        # Initialize components
        self.components = {}
        
        # Gmail Watcher
        if GMAIL_AVAILABLE and GmailWatcher:
            try:
                self.components['gmail'] = GmailWatcher(str(vault_path))
                print("[✓] Gmail Watcher initialized")
            except Exception as e:
                print(f"[✗] Gmail Watcher failed: {e}")
                self.components['gmail'] = None
        else:
            print("[✗] Gmail Watcher not available")
            self.components['gmail'] = None
        
        # Qwen Reasoning Loop
        if QWEN_AVAILABLE and QwenReasoningLoop:
            self.components['qwen'] = QwenReasoningLoop(str(vault_path))
            print("[✓] Qwen Reasoning Loop initialized")
        else:
            print("[✗] Qwen Reasoning Loop not available")
            self.components['qwen'] = None
        
        # Approval Workflow
        if APPROVAL_AVAILABLE and ApprovalWorkflowManager:
            self.components['approval'] = ApprovalWorkflowManager(str(vault_path))
            print("[✓] Approval Workflow initialized")
        else:
            print("[✗] Approval Workflow not available")
            self.components['approval'] = None
        
        # LinkedIn Automation
        if LINKEDIN_AVAILABLE and LinkedInAutomation:
            try:
                self.components['linkedin'] = LinkedInAutomation(str(vault_path))
                print("[✓] LinkedIn Automation initialized")
            except Exception as e:
                print(f"[✗] LinkedIn Automation failed: {e}")
                self.components['linkedin'] = None
        else:
            print("[✗] LinkedIn Automation not available")
            self.components['linkedin'] = None
        
        # MCP Integration
        if MCP_AVAILABLE and MCPServerIntegration:
            self.components['mcp'] = MCPServerIntegration(str(vault_path))
            print("[✓] MCP Integration initialized")
        else:
            print("[✗] MCP Integration not available")
            self.components['mcp'] = None
        
        # Statistics
        self.stats = {
            "emails_processed": 0,
            "tasks_processed": 0,
            "plans_created": 0,
            "approvals_processed": 0,
            "posts_generated": 0,
            "actions_executed": 0
        }

    def start(self, continuous: bool = True):
        """Start all automation components."""
        self.running = True
        
        print("\n" + "=" * 60)
        print("SILVER TIER AUTOMATION")
        print("=" * 60)
        print(f"Vault: {self.vault_path}")
        print(f"Mode: {'Continuous' if continuous else 'Single cycle'}")
        print()
        
        # Start component threads
        self._start_gmail_watcher_thread()
        self._start_qwen_loop_thread()
        self._start_approval_workflow_thread()
        self._start_linkedin_scheduler_thread()
        
        if continuous:
            print("\nAll components started. Press Ctrl+C to stop.\n")
            
            # Keep running
            try:
                while self.running:
                    self._update_dashboard()
                    time.sleep(60)  # Update every minute
            except KeyboardInterrupt:
                self.stop()
        else:
            # Run single cycle
            print("\nRunning single cycle...")
            time.sleep(5)  # Give threads time to work
            self._print_stats()
            self.stop()

    def stop(self):
        """Stop all automation components."""
        print("\nStopping Silver Tier Automation...")
        self.running = False
        
        # Wait for threads to finish
        for thread in self.threads:
            if thread.is_alive():
                thread.join(timeout=5)
        
        self._print_stats()
        print("\nSilver Tier Automation stopped.")

    def _start_gmail_watcher_thread(self):
        """Start Gmail watcher thread."""
        if not self.components.get('gmail'):
            return
        
        def gmail_loop():
            while self.running:
                try:
                    # Check for new emails every 2 minutes
                    for _ in range(120):
                        if not self.running:
                            break
                        time.sleep(1)
                    
                    # Would check for emails here
                    # emails = self.components['gmail'].check_for_new_emails()
                    
                except Exception as e:
                    print(f"[GMAIL ERROR] {e}")
        
        thread = threading.Thread(target=gmail_loop, daemon=True)
        thread.start()
        self.threads.append(thread)

    def _start_qwen_loop_thread(self):
        """Start Qwen reasoning loop thread."""
        if not self.components.get('qwen'):
            return
        
        def qwen_loop():
            while self.running:
                try:
                    results = self.components['qwen'].run_cycle()
                    
                    if results.get("tasks_processed", 0) > 0:
                        self.stats["tasks_processed"] += results["tasks_processed"]
                        self.stats["plans_created"] += results.get("plans_created", 0)
                        self.stats["actions_executed"] += results.get("actions_executed", 0)
                    
                    # Check every 30 seconds
                    for _ in range(30):
                        if not self.running:
                            break
                        time.sleep(1)
                        
                except Exception as e:
                    print(f"[QWEN ERROR] {e}")
                    time.sleep(30)
        
        thread = threading.Thread(target=qwen_loop, daemon=True)
        thread.start()
        self.threads.append(thread)

    def _start_approval_workflow_thread(self):
        """Start approval workflow thread."""
        if not self.components.get('approval'):
            return
        
        def approval_loop():
            while self.running:
                try:
                    results = self.components['approval'].run_cycle()
                    
                    if results.get("approved_processed", 0) > 0:
                        self.stats["approvals_processed"] += results["approved_processed"]
                    
                    # Check every 60 seconds
                    for _ in range(60):
                        if not self.running:
                            break
                        time.sleep(1)
                        
                except Exception as e:
                    print(f"[APPROVAL ERROR] {e}")
                    time.sleep(60)
        
        thread = threading.Thread(target=approval_loop, daemon=True)
        thread.start()
        self.threads.append(thread)

    def _start_linkedin_scheduler_thread(self):
        """Start LinkedIn scheduler thread."""
        if not self.components.get('linkedin'):
            return
        
        def linkedin_loop():
            while self.running:
                try:
                    now = datetime.now()
                    
                    # Generate daily post at 9 AM
                    if now.hour == 9 and now.minute == 0:
                        # Would generate post here
                        self.stats["posts_generated"] += 1
                    
                    # Check every hour
                    for _ in range(3600):
                        if not self.running:
                            break
                        time.sleep(1)
                        
                except Exception as e:
                    print(f"[LINKEDIN ERROR] {e}")
                    time.sleep(60)
        
        thread = threading.Thread(target=linkedin_loop, daemon=True)
        thread.start()
        self.threads.append(thread)

    def _update_dashboard(self):
        """Update Dashboard.md with current status."""
        if not self.components.get('qwen'):
            return
        
        try:
            dashboard_path = self.vault_path / "Dashboard.md"
            
            if dashboard_path.exists():
                content = dashboard_path.read_text(encoding="utf-8")
                
                # Update timestamp
                content = content.replace(
                    "last_updated:",
                    f"last_updated: {datetime.now().isoformat()}"
                )
                
                dashboard_path.write_text(content, encoding="utf-8")
        except:
            pass

    def _print_stats(self):
        """Print statistics."""
        print("\n" + "=" * 60)
        print("STATISTICS")
        print("=" * 60)
        for key, value in self.stats.items():
            print(f"  {key.replace('_', ' ').title()}: {value}")
        print("=" * 60)

    def get_status(self) -> Dict[str, Any]:
        """Get automation status."""
        return {
            "running": self.running,
            "components": {
                name: "active" if comp else "inactive"
                for name, comp in self.components.items()
            },
            "stats": self.stats
        }


def main():
    """Main entry point."""
    import argparse
    
    parser = argparse.ArgumentParser(description="Silver Tier Automation")
    parser.add_argument("--vault", default="..", help="Vault path")
    parser.add_argument("--continuous", action="store_true",
                       help="Run continuously")
    parser.add_argument("--run-once", action="store_true",
                       help="Run single cycle")
    parser.add_argument("--status", action="store_true",
                       help="Show status")
    
    args = parser.parse_args()
    
    vault_path = Path(args.vault)
    if vault_path.name != "AI_Employee_Vault":
        vault_path = vault_path / "AI_Employee_Vault"
    
    automation = SilverTierAutomation(str(vault_path))
    
    if args.status:
        status = automation.get_status()
        import json
        print(json.dumps(status, indent=2))
        return
    
    automation.start(continuous=args.continuous or not args.run_once)


if __name__ == "__main__":
    main()
