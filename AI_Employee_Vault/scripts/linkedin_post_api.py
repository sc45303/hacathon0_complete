"""
Post to LinkedIn using Official API
Uses existing credentials/linkedin_token.json
No browser automation - direct API call!
"""

import requests
import json
from pathlib import Path
from datetime import datetime


def post_to_linkedin(text: str) -> dict:
    """
    Post text to LinkedIn using API.
    
    Args:
        text: Post content
    
    Returns:
        dict with success status and post URL
    """
    
    # Load token
    vault_path = Path(__file__).parent.parent
    token_file = vault_path / "credentials" / "linkedin_token.json"
    
    if not token_file.exists():
        return {
            "success": False,
            "error": "LinkedIn token not found"
        }
    
    with open(token_file, 'r', encoding='utf-8') as f:
        token_data = json.load(f)
    
    access_token = token_data['access_token']
    person_urn = token_data['person_urn']
    
    print(f"Posting as: {token_data.get('name', 'Unknown')}")
    print(f"Person URN: {person_urn}")
    
    # API endpoint
    url = "https://api.linkedin.com/v2/ugcPosts"
    
    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json",
        "X-Restli-Protocol-Version": "2.0.0"
    }
    
    data = {
        "author": person_urn,
        "lifecycleState": "PUBLISHED",
        "specificContent": {
            "com.linkedin.ugc.ShareContent": {
                "shareCommentary": {
                    "text": text
                },
                "shareMediaCategory": "NONE"
            }
        },
        "visibility": {
            "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
        }
    }
    
    print("\nSending POST request to LinkedIn API...")
    response = requests.post(url, headers=headers, json=data)
    
    if response.status_code == 201:
        post_id = response.json().get('id')
        print(f"\nSUCCESS!")
        print(f"Post ID: {post_id}")
        print(f"URL: https://www.linkedin.com/feed/update/{post_id}")
        
        return {
            "success": True,
            "post_id": post_id,
            "post_url": f"https://www.linkedin.com/feed/update/{post_id}",
            "posted_via": "linkedin_api_official",
            "timestamp": datetime.now().isoformat()
        }
    else:
        print(f"\nFAILED!")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
        
        return {
            "success": False,
            "error": response.text,
            "status_code": response.status_code
        }


if __name__ == "__main__":
    print("=" * 70)
    print("LINKEDIN API POSTER - Official API (No Browser)")
    print("=" * 70)
    print()
    
    # Test post
    test_content = """Test post from AI Employee! 

Just automated my entire workflow with AI. No more manual tasks!

#AI #Automation #Productivity"""

    print("Test Post Content:")
    print(test_content)
    print()
    print("=" * 70)
    print()
    
    result = post_to_linkedin(test_content)
    
    print()
    print("=" * 70)
    if result['success']:
        print("Posted successfully via LinkedIn API!")
    else:
        print(f"Failed: {result.get('error', 'Unknown error')}")
    print("=" * 70)
