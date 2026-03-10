"""
File System Watcher for AI Employee - Bronze Tier

This watcher monitors the /Inbox folder for new files and moves them
to /Needs_Action for processing by the AI agent.

Bronze Tier: File system monitoring only (no Gmail/WhatsApp APIs)
"""

import time
import logging
from pathlib import Path
from datetime import datetime
import shutil

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/filesystem_watcher.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger('FileSystemWatcher')


class FileSystemWatcher:
    """
    Monitors a folder for new files and creates action items in Needs_Action.
    
    Bronze Tier Implementation:
    - Watches /Inbox folder
    - Moves files to /Needs_Action with metadata
    - Creates .md metadata file for each dropped file
    """
    
    def __init__(self, vault_path: str, check_interval: int = 10):
        """
        Initialize the file system watcher.
        
        Args:
            vault_path: Path to the Obsidian vault root
            check_interval: Seconds between checks (default: 10)
        """
        self.vault_path = Path(vault_path)
        self.inbox = self.vault_path / 'Inbox'
        self.needs_action = self.vault_path / 'Needs_Action'
        self.check_interval = check_interval
        self.processed_files = set()
        
        # Ensure folders exist
        self.inbox.mkdir(parents=True, exist_ok=True)
        self.needs_action.mkdir(parents=True, exist_ok=True)
        
        logger.info(f"FileSystemWatcher initialized")
        logger.info(f"Watching: {self.inbox}")
        logger.info(f"Output: {self.needs_action}")
    
    def check_for_updates(self) -> list:
        """
        Check inbox for new files.
        
        Returns:
            List of new file paths to process
        """
        new_files = []
        
        try:
            # Get all files in inbox
            for file_path in self.inbox.iterdir():
                if file_path.is_file() and file_path not in self.processed_files:
                    new_files.append(file_path)
                    self.processed_files.add(file_path)
        except Exception as e:
            logger.error(f"Error checking inbox: {e}")
        
        return new_files
    
    def create_action_file(self, file_path: Path) -> Path:
        """
        Create a metadata .md file in Needs_Action for the dropped file.
        
        Args:
            file_path: Path to the original file
            
        Returns:
            Path to the created metadata file
        """
        try:
            # Copy file to Needs_Action
            dest_path = self.needs_action / file_path.name
            shutil.copy2(file_path, dest_path)
            
            # Create metadata file
            metadata_path = self.needs_action / f"FILE_{file_path.stem}.md"
            
            # Get file info
            file_size = file_path.stat().st_size
            file_modified = datetime.fromtimestamp(file_path.stat().st_mtime)
            
            content = f"""---
type: file_drop
original_name: {file_path.name}
size: {file_size}
received: {datetime.now().isoformat()}
status: pending
priority: medium
---

# File Drop for Processing

## File Information
- **Original Name:** {file_path.name}
- **Size:** {self.format_size(file_size)}
- **Received:** {file_modified.strftime('%Y-%m-%d %H:%M:%S')}
- **Location:** `{dest_path.name}`

## Processing Instructions
1. Read the file content
2. Determine the type of request/task
3. Create a Plan.md if multi-step processing needed
4. Execute required actions (with approval if needed)
5. Move to /Done when complete

## Suggested Actions
- [ ] Read and categorize file content
- [ ] Determine required actions
- [ ] Request approval if needed
- [ ] Execute actions
- [ ] Move to /Done

---
*Created by FileSystemWatcher - Bronze Tier*
"""
            
            metadata_path.write_text(content, encoding='utf-8')
            
            # Remove original from inbox
            file_path.unlink()
            
            logger.info(f"Created action file: {metadata_path.name}")
            return metadata_path
            
        except Exception as e:
            logger.error(f"Error creating action file for {file_path.name}: {e}")
            return None
    
    def format_size(self, size: int) -> str:
        """Format file size in human-readable format."""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024:
                return f"{size:.1f} {unit}"
            size /= 1024
        return f"{size:.1f} TB"
    
    def run(self):
        """
        Main loop - continuously monitor inbox.
        
        Run until interrupted (Ctrl+C).
        """
        logger.info(f"Starting FileSystemWatcher (interval: {self.check_interval}s)")
        
        try:
            while True:
                try:
                    items = self.check_for_updates()
                    for item in items:
                        self.create_action_file(item)
                except Exception as e:
                    logger.error(f"Error in watch cycle: {e}")
                
                time.sleep(self.check_interval)
        except KeyboardInterrupt:
            logger.info("FileSystemWatcher stopped by user")


def main():
    """
    Entry point for running the file system watcher.

    Usage:
        python filesystem_watcher.py [vault_path]
    
    If vault_path not provided, uses parent directory (for running from scripts folder).
    """
    import sys

    # Get vault path from command line or use parent directory
    if len(sys.argv) > 1:
        vault_path = sys.argv[1]
    else:
        # Default to parent directory when running from scripts folder
        vault_path = '..'
        print(f"[INFO] No vault path specified, using parent directory: {vault_path}")
        print(f"[INFO] To use a different path, run: python filesystem_watcher.py <path>")

    # Create watcher and run
    watcher = FileSystemWatcher(vault_path)
    watcher.run()


if __name__ == '__main__':
    main()
