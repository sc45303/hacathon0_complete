#!/usr/bin/env python3
"""Test Facebook Page Access Token permissions."""

import requests
import json

# Your credentials
ACCESS_TOKEN = "EAANZAMbuZBZBa4BQ8GZBhKJepoVLa0eLdhjU3nkjxfxOQlPYXanCcyAElZBh1ElKUEFaSk9DZBWU8rV9GfdNKOZBzL1SjxKvWblPeBeyDNKjKu2ZB9VjZAMcyi3jGjReZCc9XHiqQe9VAgRQHGruvF7LZCFrb9Pva9pjO0Hh68EIhfTWXk2aVI0ZCaJ9pehkDVRgbi1ZBhSnGSCuAuYtilEudodDCChsfitWSPnf2FbtpTgQZB937tCZAzGXZCOS6ZAM4qAzyIKBuzjudknsgK1UZD"
PAGE_ID = "999949029872562"

print("=" * 70)
print("FACEBOOK PAGE ACCESS TOKEN TEST")
print("=" * 70)

# Test 1: Check token info
print("\n1. Checking token info...")
response = requests.get(
    f'https://graph.facebook.com/v25.0/me/permissions',
    params={'access_token': ACCESS_TOKEN}
)
if response.status_code == 200:
    permissions = response.json()
    print("   Your permissions:")
    for perm in permissions.get('data', []):
        status = perm.get('status', 'unknown')
        print(f"   - {perm.get('permission')}: {status}")
else:
    print(f"   Error: {response.status_code}")
    print(f"   {response.text}")

# Test 2: Check page info
print("\n2. Checking page info...")
response = requests.get(
    f'https://graph.facebook.com/v25.0/{PAGE_ID}',
    params={
        'access_token': ACCESS_TOKEN,
        'fields': 'id,name,access_token'
    }
)
if response.status_code == 200:
    page_data = response.json()
    print(f"   Page ID: {page_data.get('id')}")
    print(f"   Page Name: {page_data.get('name')}")
    if 'access_token' in page_data:
        print(f"   ✓ Page has access token")
        print(f"   Page Token: {page_data['access_token'][:50]}...")
    else:
        print(f"   ✗ No page access token in response")
else:
    print(f"   Error: {response.status_code}")
    print(f"   {response.text}")

# Test 3: Try to get page conversations (messages)
print("\n3. Testing conversations (messages)...")
response = requests.get(
    f'https://graph.facebook.com/v25.0/{PAGE_ID}/conversations',
    params={
        'access_token': ACCESS_TOKEN,
        'limit': '1',
        'fields': 'messages{from,message}'
    }
)
if response.status_code == 200:
    print(f"   ✓ SUCCESS! Can access conversations")
    data = response.json()
    print(f"   Found {len(data.get('data', []))} conversations")
else:
    print(f"   ✗ Error: {response.status_code}")
    try:
        error = response.json()
        print(f"   Message: {error.get('error', {}).get('message', 'Unknown')}")
    except:
        print(f"   {response.text}")

# Test 4: Try to get page feed (for comments)
print("\n4. Testing feed (for comments)...")
response = requests.get(
    f'https://graph.facebook.com/v25.0/{PAGE_ID}/feed',
    params={
        'access_token': ACCESS_TOKEN,
        'limit': '1',
        'fields': 'message,created_time'
    }
)
if response.status_code == 200:
    print(f"   ✓ SUCCESS! Can access feed")
    data = response.json()
    print(f"   Found {len(data.get('data', []))} posts")
else:
    print(f"   ✗ Error: {response.status_code}")
    try:
        error = response.json()
        print(f"   Message: {error.get('error', {}).get('message', 'Unknown')}")
    except:
        print(f"   {response.text}")

# Test 5: Check Instagram connection
print("\n5. Testing Instagram connection...")
response = requests.get(
    f'https://graph.facebook.com/v25.0/{PAGE_ID}?fields=instagram_business_account',
    params={'access_token': ACCESS_TOKEN}
)
if response.status_code == 200:
    data = response.json()
    if 'instagram_business_account' in data:
        print(f"   ✓ Instagram connected!")
        print(f"   Instagram ID: {data['instagram_business_account'].get('id')}")
    else:
        print(f"   ✗ Instagram not connected to this page")
else:
    print(f"   ✗ Error: {response.status_code}")
    try:
        error = response.json()
        print(f"   Message: {error.get('error', {}).get('message', 'Unknown')}")
    except:
        print(f"   {response.text}")

print("\n" + "=" * 70)
print("TEST COMPLETE")
print("=" * 70)
