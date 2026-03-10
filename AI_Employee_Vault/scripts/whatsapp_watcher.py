"""
WhatsApp Watcher - Monitor WhatsApp Web for urgent messages
Creates action files in Needs_Action/whatsapp/ folder
Uses Playwright for browser automation
"""

import os
import sys
import time
import logging
import json
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Optional

try:
    from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeout
except ImportError:
    print("Installing Playwright...")
    os.system('pip install playwright')
    os.system('playwright install chromium')
    from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeout


class WhatsAppWatcher:
    """Monitor WhatsApp Web for urgent messages and create action files."""
    
    # Priority keywords
    PRIORITY_KEYWORDS = ['urgent', 'asap', 'invoice', 'payment', 'help', 
                         'deadline', 'important', 'money', 'bill']
    
    # WhatsApp Web URL
    WHATSAPP_WEB_URL = 'https://web.whatsapp.com'
    
    def __init__(self, vault_path: str, check_interval: int = 30, 
                 headless: bool = True, session_path: str = None):
        """
        Initialize WhatsApp Watcher.
        
        Args:
            vault_path: Path to AI Employee vault
            check_interval: Seconds between checks (default: 30 seconds)
            headless: Run browser in headless mode (default: True)
            session_path: Path to store browser session
        """
        self.vault_path = Path(vault_path)
        self.check_interval = check_interval
        self.headless = headless
        
        # Paths
        self.needs_action = self.vault_path / 'Needs_Action' / 'whatsapp'
        self.logs_dir = self.vault_path / 'Logs'
        self.cache_dir = self.vault_path.parent / 'cache'
        
        # Session path
        if session_path:
            self.session_path = Path(session_path)
        else:
            self.session_path = self.cache_dir / 'whatsapp_session'
        
        # Ensure directories exist
        self.needs_action.mkdir(parents=True, exist_ok=True)
        self.logs_dir.mkdir(parents=True, exist_ok=True)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.session_path.mkdir(parents=True, exist_ok=True)
        
        # Setup logging
        self._setup_logging()
        
        # Processed messages cache
        self.processed_messages = set()
        self._load_processed_cache()
        
        # Browser state
        self.browser = None
        self.page = None
        self.context = None
    
    def _setup_logging(self):
        """Setup logging to file and console."""
        log_file = self.logs_dir / 'whatsapp_watcher.log'
        
        # Create logger
        self.logger = logging.getLogger('WhatsAppWatcher')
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
    
    def _load_processed_cache(self):
        """Load previously processed message IDs."""
        cache_file = self.cache_dir / 'processed_whatsapp.json'
        if cache_file.exists():
            try:
                self.processed_messages = set(json.loads(cache_file.read_text()))
                self.logger.info(f"Loaded {len(self.processed_messages)} processed message IDs from cache")
            except Exception as e:
                self.logger.warning(f"Could not load cache: {e}")
                self.processed_messages = set()
    
    def _save_processed_cache(self):
        """Save processed message IDs to cache."""
        cache_file = self.cache_dir / 'processed_whatsapp.json'
        # Keep only last 500 messages
        ids_list = list(self.processed_messages)[-500:]
        cache_file.write_text(json.dumps(ids_list, indent=2))
    
    def _login(self):
        """Login to WhatsApp Web (scan QR code if needed)."""
        playwright = sync_playwright().start()
        
        # Launch browser with persistent context
        self.context = playwright.chromium.launch_persistent_context(
            self.session_path,
            headless=self.headless,
            args=[
                '--disable-blink-features=AutomationControlled',
                '--no-sandbox',
                '--disable-dev-shm-usage'
            ]
        )
        
        self.page = self.context.pages[0] if self.context.pages else self.context.new_page()
        
        self.logger.info("Navigating to WhatsApp Web...")
        self.page.goto(self.WHATSAPP_WEB_URL)
        
        try:
            # Wait for chat list (indicates logged in)
            self.logger.info("Checking if already logged in...")
            self.page.wait_for_selector('[data-testid="chat-list"]', timeout=10000)
            self.logger.info("Already logged in to WhatsApp Web")
        except PlaywrightTimeout:
            # Need to scan QR code
            self.logger.info("Not logged in. Waiting for QR code scan...")
            print("\n" + "="*60)
            print("SCAN QR CODE WITH WHATSAPP")
            print("1. Open WhatsApp on your phone")
            print("2. Go to Settings > Linked Devices")
            print("3. Tap 'Link a Device'")
            print("4. Scan the QR code shown in browser")
            print("="*60 + "\n")
            
            # Wait for QR code to be scanned (max 60 seconds)
            try:
                self.page.wait_for_selector('[data-testid="chat-list"]', timeout=60000)
                self.logger.info("QR code scanned successfully!")
            except PlaywrightTimeout:
                self.logger.error("QR code scan timed out")
                raise Exception("QR code scan timed out. Please run with --login again.")
        
        # Small delay to ensure page is fully loaded
        time.sleep(2)
    
    def login(self):
        """Public login method with error handling."""
        try:
            # Delete existing session if forced login
            if self.session_path.exists():
                import shutil
                shutil.rmtree(self.session_path)
                self.logger.info("Deleted existing session")
            
            self._login()
            self.logger.info("Login successful")
        except Exception as e:
            self.logger.error(f"Login failed: {e}")
            raise
    
    def check_for_updates(self) -> List[Dict]:
        """
        Check for new unread messages with priority keywords.
        
        Returns:
            List of message dicts
        """
        if not self.page:
            return []
        
        try:
            messages = []
            
            # Find unread chats
            try:
                # Look for unread message indicators
                unread_chats = self.page.query_selector_all('[aria-label*="unread"]')
                
                for chat in unread_chats:
                    try:
                        # Get chat name/number
                        chat_name = chat.inner_text()
                        
                        # Check for priority keywords
                        chat_lower = chat_name.lower()
                        matched_keywords = [kw for kw in self.PRIORITY_KEYWORDS if kw in chat_lower]
                        
                        if matched_keywords:
                            # Extract message preview
                            messages.append({
                                'text': chat_name,
                                'chat': chat_name,
                                'keywords': matched_keywords,
                                'timestamp': datetime.now().isoformat()
                            })
                    except Exception as e:
                        self.logger.debug(f"Error processing chat: {e}")
                        continue
                
                # Also try to get messages from open chat if available
                try:
                    message_elements = self.page.query_selector_all('[data-testid="message-in"]')
                    for msg_elem in message_elements[-5:]:  # Last 5 messages
                        try:
                            msg_text = msg_elem.inner_text()
                            msg_lower = msg_text.lower()
                            matched_keywords = [kw for kw in self.PRIORITY_KEYWORDS if kw in msg_lower]
                            
                            if matched_keywords and msg_text not in [m['text'] for m in messages]:
                                messages.append({
                                    'text': msg_text,
                                    'chat': 'Current chat',
                                    'keywords': matched_keywords,
                                    'timestamp': datetime.now().isoformat()
                                })
                        except:
                            continue
                except:
                    pass
                
            except Exception as e:
                self.logger.debug(f"Error finding unread messages: {e}")
            
            # Filter already processed
            new_messages = [m for m in messages if m['text'] not in self.processed_messages]
            
            self.logger.info(f"Found {len(new_messages)} new urgent messages")
            return new_messages
            
        except Exception as e:
            self.logger.error(f"Error checking messages: {e}")
            return []
    
    def _extract_sender(self, chat_name: str) -> str:
        """Extract sender name/number from chat."""
        # Try to extract phone number or name
        import re
        numbers = re.findall(r'\+?\d[\d -]{8,}\d', chat_name)
        if numbers:
            return numbers[0].replace(' ', '').replace('-', '')
        return chat_name.split('\n')[0] if '\n' in chat_name else chat_name
    
    def create_action_file(self, message: Dict) -> Optional[Path]:
        """
        Create action file for WhatsApp message.
        
        Args:
            message: Message dict
            
        Returns:
            Path to created file or None
        """
        try:
            # Determine priority
            priority = 'high' if len(message.get('keywords', [])) > 1 else 'normal'
            
            # Extract sender
            sender = self._extract_sender(message.get('chat', 'Unknown'))
            
            # Create content
            content = f"""---
type: whatsapp
from: {sender}
chat_name: {message.get('chat', 'Unknown')}
received: {message.get('timestamp', datetime.now().isoformat())}
priority: {priority}
status: pending
keywords: {json.dumps(message.get('keywords', []))}
---

## Message Content

{message.get('text', 'No content')}

## Suggested Actions

- [ ] Reply to sender on WhatsApp
- [ ] Take necessary action
- [ ] Mark as processed

## Notes

_Add your notes here_
"""
            
            # Create unique filename
            msg_hash = hash(message['text']) & 0xFFFFFFFF
            filepath = self.needs_action / f"WA_{msg_hash}.md"
            filepath.write_text(content, encoding='utf-8')
            
            # Mark as processed
            self.processed_messages.add(message['text'])
            self._save_processed_cache()
            
            # Log action
            self.logger.info(f"Created action file: {filepath.name}")
            
            # Create audit log entry
            self._log_action(message, filepath)
            
            return filepath
            
        except Exception as e:
            self.logger.error(f"Error creating action file: {e}")
            return None
    
    def _log_action(self, message: Dict, filepath: Path):
        """Create audit log entry."""
        try:
            log_file = self.logs_dir / f"{datetime.now().strftime('%Y-%m-%d')}.json"
            
            # Load existing logs
            if log_file.exists():
                logs = json.loads(log_file.read_text())
            else:
                logs = []
            
            # Add new entry
            entry = {
                "timestamp": datetime.now().isoformat(),
                "action_type": "whatsapp_message",
                "actor": "whatsapp_watcher",
                "target": message.get('chat', 'Unknown'),
                "parameters": {
                    "message": message.get('text', '')[:100],  # Truncate long messages
                    "keywords": message.get('keywords', []),
                    "priority": 'high' if len(message.get('keywords', [])) > 1 else 'normal'
                },
                "result": "success",
                "file_created": str(filepath)
            }
            
            logs.append(entry)
            log_file.write_text(json.dumps(logs, indent=2))
            
        except Exception as e:
            self.logger.error(f"Error logging action: {e}")
    
    def test_browser(self) -> bool:
        """Test Playwright browser setup."""
        try:
            playwright = sync_playwright().start()
            browser = playwright.chromium.launch(headless=True)
            page = browser.new_page()
            page.goto('https://www.google.com')
            title = page.title()
            browser.close()
            playwright.stop()
            
            self.logger.info(f"Playwright test successful. Page title: {title}")
            return True
            
        except Exception as e:
            self.logger.error(f"Browser test failed: {e}")
            return False
    
    def run(self, once: bool = False):
        """
        Run the WhatsApp watcher.
        
        Args:
            once: If True, run once and exit. Otherwise, run continuously.
        """
        self.logger.info("Starting WhatsApp Watcher")
        
        try:
            # Login to WhatsApp Web
            self._login()
            
            self.logger.info(f"Checking for messages every {self.check_interval} seconds")
            
            while True:
                # Check for new messages
                messages = self.check_for_updates()
                
                # Process each message
                for msg in messages:
                    self.create_action_file(msg)
                
                if once:
                    self.logger.info("Single run complete")
                    break
                
                # Sleep
                self.logger.info(f"Sleeping for {self.check_interval} seconds")
                time.sleep(self.check_interval)
                
        except KeyboardInterrupt:
            self.logger.info("WhatsApp Watcher stopped by user")
        except Exception as e:
            self.logger.error(f"Watcher error: {e}")
        finally:
            # Cleanup
            try:
                if self.context:
                    self.context.close()
                self.logger.info("WhatsApp Watcher shutdown complete")
            except:
                pass


def main():
    """Main entry point."""
    import argparse
    
    parser = argparse.ArgumentParser(description='WhatsApp Watcher for AI Employee')
    parser.add_argument('--vault', default=str(Path(__file__).parent.parent),
                       help='Path to vault folder')
    parser.add_argument('--interval', type=int, default=30,
                       help='Check interval in seconds')
    parser.add_argument('--headless', action='store_true', default=True,
                       help='Run in headless mode (default: True)')
    parser.add_argument('--no-headless', action='store_true',
                       help='Run with visible browser')
    parser.add_argument('--once', action='store_true',
                       help='Run once and exit')
    parser.add_argument('--login', action='store_true',
                       help='Force login (scan QR code)')
    parser.add_argument('--diagnostic', action='store_true',
                       help='Run diagnostic tests')
    
    args = parser.parse_args()
    
    # Create watcher
    watcher = WhatsAppWatcher(
        vault_path=args.vault,
        check_interval=args.interval,
        headless=not args.no_headless
    )
    
    if args.diagnostic:
        print("Running WhatsApp Watcher diagnostic...")
        print("Testing Playwright browser...")
        if watcher.test_browser():
            print("✓ Playwright browser working")
        else:
            print("✗ Playwright browser test failed")
            return
        print("\nRun with --login to set up WhatsApp Web session")
        return
    
    if args.login:
        print("Forcing new WhatsApp Web login...")
        watcher.login()
        print("Login complete!")
        return
    
    # Run watcher
    watcher.run(once=args.once)


if __name__ == '__main__':
    main()
