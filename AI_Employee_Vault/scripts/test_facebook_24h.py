#!/usr/bin/env python3
"""
Facebook Message Test - 24 Hour Window

This script checks for Facebook messages from the last 24 hours
(useful for testing when you sent a message earlier in the day)

Usage:
    python test_facebook_24h.py
"""

import json
import requests
from pathlib import Path
from datetime import datetime, timedelta, timezone

# Load credentials
vault_path = Path(__file__).parent.parent
creds_file = vault_path / 'credentials' / 'facebook_config.json'

with open(creds_file, 'r') as f:
    config = json.load(f)

token = config['access_token']
page_id = config['page_id']

print("=" * 80)
print("FACEBOOK MESSAGE TEST - 24 HOUR WINDOW")
print("=" * 80)
print()

# Get current time
now_utc = datetime.now(timezone.utc)
check_time = now_utc - timedelta(hours=24)  # Check last 24 hours

print(f"Current UTC time: {now_utc.isoformat()}")
print(f"Checking messages after: {check_time.isoformat()} (last 24 hours)")
print()

# Get conversations
response = requests.get(
    f'https://graph.facebook.com/v25.0/{page_id}/conversations',
    params={
        'access_token': token,
        'limit': 10,
        'fields': 'id,updated_time,messages{from,message,created_time,id}'
    }
)

if response.status_code != 200:
    print(f"❌ API Error: {response.status_code}")
    print(response.text)
    exit(1)

data = response.json()
conversations = data.get('data', [])

print(f"✅ Found {len(conversations)} conversation(s)\n")

if not conversations:
    print("No conversations found!")
    exit(0)

# Process messages
new_messages = []
for conv in conversations:
    messages = conv.get('messages', {}).get('data', [])
    for msg in messages:
        msg_time_str = msg.get('created_time', '')
        
        try:
            msg_time = datetime.fromisoformat(msg_time_str.replace('Z', '+00:00'))
        except Exception as e:
            print(f"⚠️ Could not parse time '{msg_time_str}': {e}")
            continue
        
        if msg_time.tzinfo is None:
            msg_time = msg_time.replace(tzinfo=timezone.utc)
        
        # Check if message is in last 24 hours
        if msg_time > check_time:
            age_hours = (now_utc - msg_time).total_seconds() / 3600
            new_messages.append({
                'conversation_id': conv.get('id'),
                'from': msg.get('from', {}).get('name', 'Unknown'),
                'message': msg.get('message', ''),
                'created_time': msg_time_str,
                'parsed_time': msg_time.isoformat(),
                'id': msg.get('id'),
                'age_hours': age_hours
            })
            print(f"✅ MESSAGE (age: {age_hours:.1f} hours)")
            print(f"   From: {msg.get('from', {}).get('name')}")
            print(f"   Text: {msg.get('message', '')[:80]}")
            print(f"   Time: {msg_time_str}")
            print()
        else:
            age_days = (now_utc - msg_time).total_seconds() / 86400
            print(f"⚠️ Old message (age: {age_days:.1f} days) - skipping")

print("\n" + "=" * 80)
print(f"SUMMARY: Found {len(new_messages)} message(s) in last 24 hours")
print("=" * 80)
print()

if new_messages:
    print("💡 These messages are NEW (within 24 hours)")
    print()
    print("To process them into action files, run:")
    print("  python facebook_instagram_watcher.py --once")
    print()
    print("⚠️  But the watcher only checks last 60 minutes!")
    print("   So if your message is older than 60 minutes, it won't be picked up.")
    print()
    print("SOLUTION: Send a NEW message and run watcher within 60 minutes!")
else:
    print("⚠️  No messages in last 24 hours")
    print()
    print("This means:")
    print("  1. No one sent a message, OR")
    print("  2. Messages were sent to your personal profile (not Page), OR")
    print("  3. Messages are older than 24 hours")
    print()
    print("To test:")
    print("  1. Send a message to your Facebook Page NOW")
    print("  2. Wait 1 minute")
    print("  3. Run: python facebook_instagram_watcher.py --once")
    print("  4. Must run within 60 minutes of sending!")
print()
