#!/usr/bin/env python3
"""Debug and validate Facebook token."""

import json
import requests

# Load credentials
with open('../credentials/facebook_config.json', 'r') as f:
    config = json.load(f)

token = config['access_token']
page_id = config['page_id']

print("=" * 70)
print("TOKEN DEBUGGER")
print("=" * 70)

print(f"\nToken length: {len(token)}")
print(f"Token starts with: {token[:20]}...")
print(f"Token ends with: ...{token[-20:]}")

# Check for common issues
print("\n--- Checking for issues ---")

if ' ' in token:
    print("❌ Token contains SPACES")
else:
    print("✅ No spaces in token")

if '\n' in token or '\r' in token:
    print("❌ Token contains NEWLINES")
else:
    print("✅ No newlines in token")

if '\t' in token:
    print("❌ Token contains TABS")
else:
    print("✅ No tabs in token")

if token.startswith('EAAN') or token.startswith('EAA'):
    print("✅ Token starts with correct prefix (EAAN or EAA)")
else:
    print("❌ Token doesn't start with EAAN or EAA")

# Try to debug token with Facebook
print("\n--- Testing with Facebook ---")
response = requests.get(
    'https://graph.facebook.com/v25.0/debug_token',
    params={
        'input_token': token,
        'access_token': f'{config["app_id"]}|{config["app_secret"]}'
    }
)

if response.status_code == 200:
    data = response.json()
    print(f"✅ Facebook responded!")
    print(f"Token valid: {data.get('data', {}).get('is_valid', False)}")
    if 'error' in data:
        print(f"Error: {data['error']}")
else:
    print(f"❌ Facebook API error: {response.status_code}")
    print(response.text)

# Try to get page info
print("\n--- Testing Page Access ---")
response = requests.get(
    f'https://graph.facebook.com/v25.0/{page_id}',
    params={
        'access_token': token,
        'fields': 'id,name'
    }
)

if response.status_code == 200:
    page_data = response.json()
    print(f"✅ Page accessible!")
    print(f"Page ID: {page_data.get('id')}")
    print(f"Page Name: {page_data.get('name')}")
else:
    print(f"❌ Page access failed: {response.status_code}")
    try:
        error = response.json()
        print(f"Error: {error.get('error', {}).get('message', 'Unknown')}")
    except:
        print(f"Raw response: {response.text[:200]}")

print("\n" + "=" * 70)
