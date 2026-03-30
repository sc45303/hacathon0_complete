#!/usr/bin/env python3
"""
Debug Facebook Messages - See what Facebook is actually returning
"""

import requests
import json
from datetime import datetime, timedelta

# Load credentials
with open('../credentials/facebook_config.json', 'r') as f:
    config = json.load(f)

token = config['access_token']
page_id = config['page_id']

print("=" * 80)
print("FACEBOOK MESSAGES DEBUG")
print("=" * 80)

# Test 1: Get conversations
print("\n[TEST 1] Getting Conversations...")
print("-" * 80)

response = requests.get(
    f'https://graph.facebook.com/v25.0/{page_id}/conversations',
    params={
        'access_token': token,
        'limit': 10,
        'fields': 'id,updated_time,messages{from,message,created_time,id}'
    }
)

if response.status_code == 200:
    data = response.json()
    print(f"✅ Success! Got {len(data.get('data', []))} conversations")
    
    if 'data' in data and data['data']:
        print(f"\n📋 CONVERSATIONS:")
        for i, conv in enumerate(data['data'][:5]):
            print(f"\n  Conversation {i+1}:")
            print(f"    ID: {conv.get('id')}")
            print(f"    Updated: {conv.get('updated_time')}")
            
            messages = conv.get('messages', {}).get('data', [])
            print(f"    Messages: {len(messages)}")
            
            for msg in messages[:3]:
                print(f"      - From: {msg.get('from', {}).get('name', 'Unknown')}")
                print(f"        Message: {msg.get('message', '')[:100]}")
                print(f"        Time: {msg.get('created_time')}")
                print(f"        ID: {msg.get('id')}")
else:
    print(f"❌ Failed: {response.status_code}")
    print(response.text)

# Test 2: Check time window
print("\n[TEST 2] Time Window Check")
print("-" * 80)

now = datetime.now()
five_min_ago = now - timedelta(minutes=5)
print(f"Current time: {now.isoformat()}")
print(f"5 minutes ago: {five_min_ago.isoformat()}")
print(f"Script looks for messages AFTER: {five_min_ago.isoformat()}")

# Test 3: Get all messages without time filter
print("\n[TEST 3] Recent Messages (Last 24 Hours)")
print("-" * 80)

response = requests.get(
    f'https://graph.facebook.com/v25.0/{page_id}/conversations',
    params={
        'access_token': token,
        'limit': 5,
        'fields': 'id,updated_time,messages{from,message,created_time,id}'
    }
)

if response.status_code == 200:
    data = response.json()
    
    if 'data' in data and data['data']:
        for conv in data['data'][:3]:
            messages = conv.get('messages', {}).get('data', [])
            for msg in messages[:2]:
                msg_time_str = msg.get('created_time', '')
                print(f"\n  Message:")
                print(f"    From: {msg.get('from', {}).get('name', 'Unknown')}")
                print(f"    Text: {msg.get('message', '')[:100]}")
                print(f"    Time: {msg_time_str}")
                
                # Parse time
                try:
                    msg_time = datetime.fromisoformat(msg_time_str.replace('Z', '+00:00'))
                    print(f"    Parsed: {msg_time}")
                    
                    # Check if it's in the last 5 minutes
                    age = now - msg_time.replace(tzinfo=None)
                    print(f"    Age: {age.total_seconds() / 60:.1f} minutes ago")
                    
                    if age.total_seconds() / 60 < 5:
                        print(f"    ✅ This message SHOULD be detected!")
                    else:
                        print(f"    ⚠️ Message is older than 5 minutes (script window)")
                        
                except Exception as e:
                    print(f"    ⚠️ Could not parse time: {e}")
else:
    print(f"❌ Failed: {response.status_code}")

print("\n" + "=" * 80)
print("DEBUG COMPLETE")
print("=" * 80)
print("""
If you see messages but they're older than 5 minutes:
  - The script is working correctly (only shows NEW messages)
  - Send a NEW test message and run again

If you see NO messages at all:
  - Check if messages were sent to the correct Page
  - Verify the Page Access Token has messaging permissions
""")
