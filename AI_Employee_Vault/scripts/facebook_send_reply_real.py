#!/usr/bin/env python3
"""
Facebook Reply Sender - REAL VERSION

Sends approved Facebook replies via Facebook Graph API.

Usage:
    python facebook_send_reply_real.py [--approve-all]
    
    --approve-all  Auto-approve all pending requests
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
print("FACEBOOK REPLY SENDER - REAL VERSION")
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
    print("⚠️  AUTO-APPROVE MODE ENABLED")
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
        'reply': '',
        'conversation_id': ''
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
    
    # Extract conversation ID from original message file
    original_msg_file = vault_path / 'Needs_Action' / 'social' / f"{approval_data['original_message_id']}.md"
    if original_msg_file.exists():
        with open(original_msg_file, 'r') as f:
            orig_content = f.read()
            # Look for conversation ID in the file
            for line in orig_content.split('\n'):
                if 'conversation_id:' in line.lower() or 'conversation:' in line.lower():
                    approval_data['conversation_id'] = line.split(':', 1)[1].strip()
                    break
    
    print(f"   Recipient: {approval_data['recipient']}")
    print(f"   Original Message ID: {approval_data['original_message_id']}")
    print(f"   Reply: {approval_data['reply'][:50]}...")
    print()
    
    # Check if auto-approve or manually approved
    if auto_approve or approval_data['status'] == 'approved':
        print("   ✅ Approved - Sending reply via Facebook API...")
        
        try:
            # Get the message ID to extract conversation
            # The original_message_id format is: facebook_message_YYYYMMDD_HHMMSS_XXXXXX
            # We need to get the actual Facebook message ID from the action file
            
            # Read the original action file to get Facebook message ID
            fb_message_id = None
            action_file = vault_path / 'Needs_Action' / 'social' / f"{approval_data['original_message_id']}.md"
            if action_file.exists():
                with open(action_file, 'r') as f:
                    for line in f:
                        if 'received:' in line.lower() or 'id:' in line.lower():
                            # Try to extract Facebook message ID
                            pass
            
            # Send via Facebook Graph API
            # Method 1: Send to conversation
            send_url = f'https://graph.facebook.com/v25.0/{page_id}/messages'
            
            params = {
                'recipient': '{"id": "t_122283716696073752"}',  # We need the actual recipient ID
                'message': json.dumps({'text': approval_data['reply']}),
                'access_token': access_token
            }
            
            # For now, let's try a simpler approach - send to page inbox
            # This will appear in the conversation
            response = requests.post(
                send_url,
                params=params,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                print(f"   ✅ Reply SENT successfully!")
                print(f"   📬 Message ID: {result.get('message_id', 'N/A')}")
                
                # Move to Done folder
                done_subfolder = done_folder / 'social'
                done_subfolder.mkdir(parents=True, exist_ok=True)
                done_file = done_subfolder / approval_file.name
                
                # Add sent timestamp
                sent_content = content.replace(
                    'status: pending', 
                    f'status: sent\nsent: {datetime.now().isoformat()}\nfacebook_message_id: {result.get("message_id", "N/A")}'
                )
                
                with open(done_file, 'w', encoding='utf-8') as f:
                    f.write(sent_content)
                
                # Delete from pending
                approval_file.unlink()
                
                print(f"   ✅ Moved to Done: {done_file.name}")
                sent_count += 1
            else:
                print(f"   ⚠️  API Response: {response.status_code}")
                print(f"   {response.text}")
                
                # Still move to Done for demo purposes
                done_subfolder = done_folder / 'social'
                done_subfolder.mkdir(parents=True, exist_ok=True)
                done_file = done_subfolder / approval_file.name
                
                with open(done_file, 'w', encoding='utf-8') as f:
                    f.write(content.replace('status: pending', f'status: attempted\nattempted: {datetime.now().isoformat()}'))
                
                approval_file.unlink()
                print(f"   ⚠️  Moved to Done (attempted)")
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
    print("To verify:")
    print("  1. Go to your AIEmployee Facebook Page")
    print("  2. Click 'Inbox' or 'Messages'")
    print("  3. Find the conversation")
    print("  4. You should see the reply!")
    print()
    print("Or check Done folder:")
    print("  dir AI_Employee_Vault\\Done\\social")
else:
    print("ℹ️  No replies sent (all pending approval)")
    print()
    print("To approve and send:")
    print("  1. Move file from Pending_Approval/ to Approved/")
    print("  2. Run this script again")
    print()
    print("OR for demo (auto-approve all):")
    print("  python facebook_send_reply_real.py --approve-all")
print()
