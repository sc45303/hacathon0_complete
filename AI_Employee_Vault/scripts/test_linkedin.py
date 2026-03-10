"""
LinkedIn Automation Test Script
Quick test for all LinkedIn automation features
"""

import sys
from pathlib import Path

# Add scripts to path
sys.path.insert(0, str(Path(__file__).parent))

from linkedin_logger import LinkedInLogger
from linkedin_scheduler import LinkedInScheduler
from linkedin_content_generator import LinkedInContentGenerator
from linkedin_file_watcher import LinkedInManualPostWatcher

def test_all():
    """Test all LinkedIn automation components."""
    
    vault_path = ".."
    config_path = "../linkedin/config.json"
    
    print("="*60)
    print("LINKEDIN AUTOMATION - TEST SUITE")
    print("="*60)
    
    # Test 1: Logger
    print("\n[TEST 1] Logger...")
    try:
        logger = LinkedInLogger(vault_path)
        logger.info("Test log entry")
        print("  ✓ Logger working")
    except Exception as e:
        print(f"  ✗ Logger failed: {e}")
        return False
    
    # Test 2: Scheduler
    print("\n[TEST 2] Scheduler...")
    try:
        scheduler = LinkedInScheduler(vault_path, config_path)
        summary = scheduler.get_schedule_summary()
        print(f"  ✓ Scheduler working")
        print(f"    - Scheduled: {summary['scheduled']}")
        print(f"    - Posted: {summary['posted']}")
        print(f"    - Next post: {summary['next_post']}")
    except Exception as e:
        print(f"  ✗ Scheduler failed: {e}")
        return False
    
    # Test 3: Content Generator
    print("\n[TEST 3] Content Generator...")
    try:
        generator = LinkedInContentGenerator(vault_path, config_path)
        post = generator.generate_post()
        print(f"  ✓ Content generator working")
        print(f"    - Type: {post['content_type']}")
        print(f"    - Topic: {post['topic']}")
        print(f"    - Length: {post['character_count']} chars")
        print(f"\n    Preview: {post['content'][:100]}...")
    except Exception as e:
        print(f"  ✗ Content generator failed: {e}")
        return False
    
    # Test 4: File Watcher
    print("\n[TEST 4] File Watcher...")
    try:
        watcher = LinkedInManualPostWatcher(vault_path, config_path, scheduler)
        count = watcher.process_existing_files()
        print(f"  ✓ File watcher working")
        print(f"    - Processed: {count} file(s)")
    except Exception as e:
        print(f"  ✗ File watcher failed: {e}")
        return False
    
    # Test 5: Schedule Check
    print("\n[TEST 5] Schedule Status...")
    try:
        should_post = scheduler.should_post_now()
        next_post = scheduler.get_posting_time()
        print(f"  ✓ Schedule check working")
        print(f"    - Should post now: {should_post}")
        print(f"    - Next post time: {next_post}")
    except Exception as e:
        print(f"  ✗ Schedule check failed: {e}")
        return False
    
    print("\n" + "="*60)
    print("ALL TESTS PASSED ✓")
    print("="*60)
    print("\nNext steps:")
    print("1. Add credentials to credentials/linkedin_credentials.json")
    print("2. Run: python linkedin_automation.py --continuous")
    print("3. Drop files in linkedin/manual_posts/ to auto-post")
    
    return True


if __name__ == "__main__":
    success = test_all()
    sys.exit(0 if success else 1)
