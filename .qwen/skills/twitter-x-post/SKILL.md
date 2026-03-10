---
name: twitter-x-post
description: |
  Post tweets and generate Twitter/X summaries.
  Uses Twitter API v2 for posting tweets, threads, and generating
  periodic summaries of Twitter activity. Integrates with business
  updates for cross-platform social media presence.
---

# Twitter/X Post Skill

Post tweets and generate activity summaries on Twitter/X.

## Prerequisites

1. Twitter API credentials in `credentials/twitter_config.json`
2. Python 3.13+ with required packages
3. Twitter/X account in good standing

## Installation

```bash
# Install required packages
pip install tweepy requests
```

## Configuration

Credentials location:
```
credentials/twitter_config.json    # Twitter API credentials
```

Required credentials:
- `api_key` (Consumer Key)
- `api_secret` (Consumer Secret)
- `access_token`
- `access_token_secret`
- `bearer_token`

## Usage

### Post Tweet

```bash
# Navigate to scripts folder
cd AI_Employee_Vault/scripts

# Post a tweet
python twitter_poster.py --tweet "Your tweet content here"
```

### Post Thread

```bash
# Post a thread (multiple connected tweets)
python twitter_poster.py --thread "First tweet" "Second tweet" "Third tweet"
```

### Generate Summary

```bash
# Generate weekly Twitter summary
python twitter_poster.py --generate-summary
```

### Cross-Post from LinkedIn

```bash
# Cross-post from LinkedIn content
python twitter_poster.py --crosspost-from-linkedin
```

## How It Works

1. **Reads business updates** from vault
2. **Generates tweet content** (280 characters max per tweet)
3. **Creates approval file** in Pending_Approval/
4. **Posts to Twitter** after approval
5. **Generates summaries** of Twitter activity
6. **Logs all actions** for audit trail

## Tweet Templates

### Business Update Template

```
🎉 Update: {content}

Key points:
• {point1}
• {point2}

#{hashtag1} #{hashtag2}
```

### Thread Template

```
1/🧵 Thread: {topic}

2/ {point1}

3/ {point2}

4/ {point3}

5/ Summary: {conclusion}

#{hashtag}
```

### Announcement Template

```
📢 Announcing: {announcement}

This is exciting because:
→ {reason1}
→ {reason2}

Learn more: {link}

#{hashtag}
```

## File Locations

| Location | Purpose |
|----------|---------|
| `Pending_Approval/TWITTER_*.md` | Tweets awaiting approval |
| `Logs/twitter_poster.log` | Poster activity logs |
| `Logs/YYYY-MM-DD.json` | Audit logs |
| `Done/social/twitter/` | Posted content archive |
| `Briefings/twitter_summary_*.md` | Twitter summaries |

## Approval Workflow

For sensitive tweets, the skill creates an approval file:

```markdown
---
type: social_media_post
platform: Twitter/X
content: [Tweet content]
is_thread: false
scheduled: 2026-03-01T10:00:00Z
status: pending_approval
---

## Tweet Preview

```
{content}
```

Character count: 245/280

## To Approve
Move this file to /Approved folder.

## To Reject
Move this file to /Rejected folder.
```

## Integration with Orchestrator

```
Business Update → Generate Tweet → Pending_Approval → Approval → Post to Twitter
```

## Auto-Post Rules

Tweets that auto-post (no approval needed):

- Regular business updates (< 280 chars)
- Tips and educational content
- Industry news shares
- Retweets of partner content

Tweets requiring approval:

- Client-specific content
- Financial information
- Controversial topics
- Thread posts (> 3 tweets)

## Twitter Summary Generation

Weekly summary includes:

- Number of tweets posted
- Engagement metrics (likes, retweets, replies)
- Top performing tweets
- Follower growth
- Hashtag performance

### Summary Template

```markdown
---
generated: 2026-03-01T08:00:00Z
period: 2026-02-23 to 2026-03-01
platform: Twitter/X
---

# Twitter Weekly Summary

## Metrics

| Metric | This Week | Last Week | Change |
|--------|-----------|-----------|--------|
| Tweets | 12 | 8 | +50% |
| Likes | 245 | 180 | +36% |
| Retweets | 45 | 32 | +41% |
| Replies | 28 | 22 | +27% |
| Followers | 1,245 | 1,220 | +25 |

## Top Tweets

1. "Business update..." - 89 likes, 23 retweets
2. "Tips thread..." - 67 likes, 18 retweets
3. "Announcement..." - 54 likes, 12 retweets

## Best Performing Hashtags

1. #BusinessGrowth - 234 impressions
2. #Success - 189 impressions
3. #Entrepreneurship - 156 impressions

## Recommendations

- Post more threads (higher engagement)
- Use #BusinessGrowth more often
- Best posting time: 10 AM weekdays
```

## Error Handling

| Error | Solution |
|-------|----------|
| Authentication failed | Refresh Twitter tokens |
| Tweet too long | Truncate to 280 characters |
| Rate limit exceeded | Wait 15 minutes |
| Duplicate content | Modify content slightly |
| Network error | Check internet connection |

## Testing

```bash
# Test Twitter connection
python -c "from twitter_poster import TwitterPoster; p = TwitterPoster('..'); p.test_connection()"

# Test tweet generation
python twitter_poster.py --test-generate
```

## Best Practices

### Tweet Frequency
- Minimum: 3 tweets per week
- Optimal: 1-3 tweets per day
- Maximum: 15 tweets per day

### Best Times to Post
- Weekdays: 9 AM - 1 PM
- Wednesday: Best overall day
- Weekends: Lower engagement (B2B)

### Content Mix
- 40% Educational content
- 30% Business updates
- 20% Engagement (replies, retweets)
- 10% Promotional

### Hashtag Strategy
- Use 1-3 hashtags per tweet
- Mix popular and niche tags
- Create branded hashtag
- Research trending hashtags

## Security Notes

- **NEVER** commit credentials to git
- Use app-specific passwords if 2FA enabled
- Rotate credentials monthly
- Review Twitter security settings
- Enable login verification

## Example Output

```
[2026-03-01 10:30:15] INFO: Starting Twitter Poster
[2026-03-01 10:30:16] INFO: Connected to Twitter API v2
[2026-03-01 10:30:17] INFO: Generated tweet from business update
[2026-03-01 10:30:18] INFO: Created approval file: Pending_Approval/TWITTER_20260301.md
[2026-03-01 10:35:00] INFO: Approval detected, posting to Twitter
[2026-03-01 10:35:02] INFO: Tweet successful! ID: 1234567890123456789
[2026-03-01 10:35:03] INFO: Archived to Done/social/twitter/
```

## Related Skills

- `linkedin-auto-post` - Cross-post to LinkedIn
- `browsing-with-playwright` - Fallback for Twitter automation
- `approval-workflow` - Handle approval requests
- `plan-generator` - Create content plans

## Twitter API v2 Endpoints Used

| Endpoint | Purpose |
|----------|---------|
| POST /2/tweets | Create new tweet |
| GET /2/users/:id/tweets | Get user tweets |
| GET /2/tweets/:id | Get tweet details |
| GET /2/users/:id/followers | Get follower count |
| GET /2/tweets/:id/likes | Get tweet likes |

## Troubleshooting

### Tweets not posting
1. Check logs: `type Logs\twitter_poster.log`
2. Verify credentials in twitter_config.json
3. Test API connection manually

### Authentication errors
1. Check token expiration
2. Regenerate API keys in Twitter Developer Portal
3. Verify app permissions (Read/Write)

### Rate limit issues
1. Check rate limit status
2. Wait for reset (usually 15 minutes)
3. Reduce posting frequency

### Summary generation fails
1. Ensure API has read permissions
2. Check date range is valid
3. Verify Twitter user ID is correct

---

*Silver Tier Skill - Twitter/X Integration*
*For business updates and engagement tracking*
