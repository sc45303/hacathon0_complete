#!/usr/bin/env python3
"""Get the actual Page Access Token."""

import requests

# Your current token (User token with page permissions)
USER_TOKEN = "EAANZAMbuZBZBa4BQ8GZBhKJepoVLa0eLdhjU3nkjxfxOQlPYXanCcyAElZBh1ElKUEFaSk9DZBWU8rV9GfdNKOZBzL1SjxKvWblPeBeyDNKjKu2ZB9VjZAMcyi3jGjReZCc9XHiqQe9VAgRQHGruvF7LZCFrb9Pva9pjO0Hh68EIhfTWXk2aVI0ZCaJ9pehkDVRgbi1ZBhSnGSCuAuYtilEudodDCChsfitWSPnf2FbtpTgQZB937tCZAzGXZCOS6ZAM4qAzyIKBuzjudknsgK1UZD"
PAGE_ID = "999949029872562"

print("Getting Page Access Token...")

response = requests.get(
    f'https://graph.facebook.com/v25.0/{PAGE_ID}',
    params={
        'access_token': USER_TOKEN,
        'fields': 'access_token'
    }
)

if response.status_code == 200:
    data = response.json()
    page_token = data.get('access_token')
    
    print("\n" + "=" * 70)
    print("YOUR PAGE ACCESS TOKEN:")
    print("=" * 70)
    print(page_token)
    print("=" * 70)
    print("\nCopy this token and update facebook_config.json!")
else:
    print(f"Error: {response.status_code}")
    print(response.text)
