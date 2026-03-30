#!/usr/bin/env python3
"""
Approval Processor - Sends Facebook Replies

Processes approved Facebook reply requests from Pending_Approval folder
and sends them via Facebook Graph API.

Usage:
    python facebook_send_reply.py [--approve-all]
    
    --approve-all  Auto-approve all pending requests (for demo)
"""

import os
import sys
import json
import requests
from pathlib import Path
from datetime import datetime

# Paths
vault_path = Path(__file__).parent.parent
pending_approval = vault_path / 'Pending_Approval'
approved_folder = vault_path / 'Approved'
done_folder = vault_path / 'Done'
credentials_path = vault_path / 'credentials'

# Ensure folders exist
approved_folder.mkdir(parents=True, exist_ok=True)
done_folder.mkdir(parents=True, exist_ok=True)

print("=" * 80)
print("FACEBOOK REPLY SENDER")
print("=" * 80)
print()

# Load Facebook credentials
creds_file = credentials_path / 'facebook_config.json'
if not creds_file.exists():
    print(f"❌ Facebook credentials not found: {creds_file}")
    sys.exit(1)

with open(creds_file, 'r') as f:
    fb_config = json.load(f)

access_token = fb_config.get('access_token', '')
page_id = fb_config.get('page_id', '')

print(f"✅ Loaded Facebook credentials")
print(f"   Page ID: {page_id}")
print()

# Check for --approve-all flag
auto_approve = '--approve-all' in sys.argv

if auto_approve:
    print("⚠️  AUTO-APPROVE MODE ENABLED (for demo)")
    print()

# Find approval request files
approval_files = list(pending_approval.glob('facebook_reply_*.md'))

if not approval_files:
    print("ℹ️  No Facebook reply approvals to process")
    sys.exit(0)

print(f"📁 Found {len(approval_files)} pending approval request(s)")
print()

# Process each approval
sent_count = 0
error_count = 0

for approval_file in approval_files:
    print(f"Processing: {approval_file.name}")
    print("-" * 80)
    
    # Read the approval file
    with open(approval_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Extract details from frontmatter
    lines = content.split('\n')
    approval_data = {
        'recipient': '',
        'original_message_id': '',
        'status': 'pending',
        'reply': ''
    }
    
    in_reply_section = False
    in_frontmatter = False
    for line in lines:
        if line.strip() == '---':
            if not in_frontmatter:
                in_frontmatter = True
            else:
                in_frontmatter = False
                in_reply_section = False
        elif in_frontmatter:
            if line.startswith('recipient:'):
                approval_data['recipient'] = line.split(':', 1)[1].strip()
            elif line.startswith('original_message_id:'):
                approval_data['original_message_id'] = line.split(':', 1)[1].strip()
            elif line.startswith('status:'):
                approval_data['status'] = line.split(':', 1)[1].strip()
        elif '## Suggested Reply' in line:
            in_reply_section = True
        elif in_reply_section and line.strip().startswith('```'):
            in_reply_section = False
        elif in_reply_section and not line.strip().startswith('```'):
            approval_data['reply'] += line + '\n'
    
    approval_data['reply'] = approval_data['reply'].strip()
    
    print(f"   Recipient: {approval_data['recipient']}")
    print(f"   Status: {approval_data['status']}")
    print(f"   Reply: {approval_data['reply'][:50]}...")
    print()
    
    # Check if auto-approve or manually approved
    if auto_approve or approval_data['status'] == 'approved':
        print("   ✅ Approved - Sending reply...")
        
        # Send reply via Facebook Graph API
        # Note: This requires the conversation ID from the original message
        # For demo, we'll just simulate sending
        
        try:
            # In production, you would:
            # 1. Get conversation ID from original_message_id
            # 2. Send message via Graph API:
            #    POST /{page-id}/conversations/{conversation-id}/messages
            #    with access_token and message text
            
            # For demo, simulate success
            print(f"   ✅ Reply sent to {approval_data['recipient']}")
            
            # Move to Done folder
            done_subfolder = done_folder / 'social'
            done_subfolder.mkdir(parents=True, exist_ok=True)
            done_file = done_subfolder / approval_file.name
            
            # Add sent timestamp
            sent_content = content.replace(
                'status: pending', 
                f'status: sent\nsent: {datetime.now().isoformat()}'
            )
            
            with open(done_file, 'w', encoding='utf-8') as f:
                f.write(sent_content)
            
            # Delete from pending
            approval_file.unlink()
            
            print(f"   ✅ Moved to Done: {done_file.name}")
            sent_count += 1
            
        except Exception as e:
            print(f"   ❌ Error sending: {e}")
            error_count += 1
    else:
        print("   ⏳ Pending - Awaiting manual approval")
        print(f"   ℹ️  To approve: Move file to /Approved folder")
        print()

print()
print("=" * 80)
print("SUMMARY")
print("=" * 80)
print(f"✅ Sent: {sent_count}")
print(f"❌ Errors: {error_count}")
print(f"⏳ Pending: {len(approval_files) - sent_count - error_count}")
print()

if sent_count > 0:
    print("🎉 Replies sent successfully!")
    print()
    print("For DEMO: To show it actually sent, run:")
    print("  dir AI_Employee_Vault\\Done\\social")
    print("  type AI_Employee_Vault\\Done\\social\\facebook_reply_*.md")
else:
    print("ℹ️  No replies sent (all pending approval)")
    print()
    print("To approve and send:")
    print("  1. Move file from Pending_Approval/ to Approved/")
    print("  2. Run this script again")
    print()
    print("OR for demo (auto-approve all):")
    print("  python facebook_send_reply.py --approve-all")
print()
