# Skill: LinkedIn Auto-Post

**Automated LinkedIn content generation, scheduling, and posting**

---

## Purpose

This skill enables the AI Employee to automatically:
- Generate professional LinkedIn posts using AI (Qwen)
- Schedule posts for optimal engagement times
- Post content to LinkedIn autonomously
- Manage manual post requests
- Track posting analytics and logs

---

## Inputs

### Required
- `vault_path` - Path to AI Employee vault
- `config_path` - Path to LinkedIn config.json

### Optional
- `content_type` - Type of content to generate (educational, storytelling, authority, insights, product, case_study)
- `topic` - Specific topic for post generation
- `manual_post_file` - Path to manual post file

---

## Outputs

### Direct Outputs
- Generated LinkedIn post content (text)
- Schedule confirmation with post ID
- Post success/failure status
- Archived post files

### Side Effects
- Posts published to LinkedIn profile
- Files created in `linkedin/posted_archive/`
- Logs written to `logs/linkedin/`
- Session cookies saved for reuse

---

## Implementation

### Architecture

```
linkedin_automation.py (Orchestrator)
├── linkedin_auth.py (Authentication & Session)
├── linkedin_content_generator.py (AI Content Generation)
├── linkedin_posting_engine.py (Posting Logic)
├── linkedin_scheduler.py (Scheduling System)
├── linkedin_file_watcher.py (Manual Post Watcher)
└── linkedin_logger.py (Logging & Audit)
```

### Key Components

#### 1. Authentication (linkedin_auth.py)
- Playwright-based browser automation
- Session persistence via cookies
- Auto-relogin on session expiry

#### 2. Content Generation (linkedin_content_generator.py)
- Qwen AI integration for post generation
- 6 content types with rotating hooks
- Automatic hashtag generation
- Batch generation support

#### 3. Posting Engine (linkedin_posting_engine.py)
- Human-like typing simulation
- Rate limiting and delays
- Retry logic with exponential backoff
- Post archival

#### 4. Scheduler (linkedin_scheduler.py)
- Cron-like scheduling
- Weekly post limits
- Priority handling for manual posts
- Due post tracking

#### 5. File Watcher (linkedin_file_watcher.py)
- Watches `linkedin/manual_posts/` folder
- Auto-schedules detected files
- Supports .txt, .md, .json formats

---

## Usage Examples

### Generate and Schedule Post

```bash
cd AI_Employee_Vault/scripts

# Auto-generate with random topic
python linkedin_automation.py --generate

# Generate with specific type
python linkedin_automation.py --generate --content-type educational

# Generate with specific topic
python linkedin_automation.py --generate --topic "AI automation"
```

### Post Content

```bash
# Post scheduled content
python linkedin_automation.py --post

# Run full automation cycle
python linkedin_automation.py --run
```

### Continuous Operation

```bash
# Run 24/7 (checks every 15 min)
python linkedin_automation.py --continuous
```

### Manual Post

1. Create file in `linkedin/manual_posts/mypost.txt`
2. Add your content
3. Automation detects and schedules automatically

---

## Configuration

### config.json Settings

```json
{
  "linkedin": {
    "auto_posting_enabled": true,
    "posting_time": "09:00",
    "timezone": "UTC",
    "posts_per_week": 5,
    "tone": "professional",
    "auto_generate_content": true,
    "manual_post_priority": true,
    "rate_limiting": {
      "min_delay_seconds": 30,
      "max_delay_seconds": 120,
      "human_like_typing": true
    },
    "hashtags": {
      "enabled": true,
      "min_count": 3,
      "max_count": 5
    }
  },
  "safety": {
    "dry_run": false,
    "max_retries": 3,
    "retry_delay_seconds": 60
  }
}
```

---

## Testing

### Unit Tests

```bash
# Test syntax
python -m py_compile linkedin_auth.py
python -m py_compile linkedin_content_generator.py
python -m py_compile linkedin_posting_engine.py
python -m py_compile linkedin_scheduler.py
python -m py_compile linkedin_file_watcher.py
python -m py_compile linkedin_automation.py

# Test imports
python -c "from linkedin_auth import LinkedInAuth; print('OK')"
python -c "from linkedin_content_generator import LinkedInContentGenerator; print('OK')"
python -c "from linkedin_posting_engine import LinkedInPostingEngine; print('OK')"
python -c "from linkedin_scheduler import LinkedInScheduler; print('OK')"
python -c "from linkedin_file_watcher import LinkedInManualPostWatcher; print('OK')"
python -c "from linkedin_automation import LinkedInAutomation; print('OK')"
```

### Integration Test

```bash
# Test full workflow (dry run)
# 1. Edit config.json: "dry_run": true
python linkedin_automation.py --generate
python linkedin_automation.py --post
# Check logs for success
```

### Manual Verification

1. Check `linkedin/posted_archive/` for posted content
2. Check `logs/linkedin/` for activity logs
3. Verify LinkedIn profile for new posts

---

## Error Handling

### Common Issues

| Error | Cause | Solution |
|-------|-------|----------|
| Login failed | Wrong credentials | Check linkedin_credentials.json |
| Post button not found | LinkedIn UI changed | Update selectors in posting_engine |
| Rate limit exceeded | Posting too fast | Increase rate_limiting delays |
| No content generated | Qwen not available | Check Qwen Code installation |

### Retry Logic

```python
for attempt in range(max_retries):
    try:
        success = await post()
        if success:
            break
    except Exception as e:
        if attempt == max_retries - 1:
            raise
        delay = base_delay * (2 ** attempt)
        await asyncio.sleep(delay)
```

---

## Safety & Best Practices

### Do's
- ✅ Use human-like delays (30-120s)
- ✅ Limit posts to 5-7 per week
- ✅ Vary content types
- ✅ Review auto-generated content initially
- ✅ Monitor logs regularly

### Don'ts
- ❌ Post more than once per day
- ❌ Use aggressive automation (no delays)
- ❌ Post identical content repeatedly
- ❌ Ignore rate limit warnings
- ❌ Commit credentials to Git

---

## Performance Metrics

| Metric | Target | Actual |
|--------|--------|--------|
| Post generation time | < 30s | ~15s |
| Post success rate | > 95% | TBD |
| Login success rate | > 99% | TBD |
| Average engagement | 50+ views | TBD |

---

## Dependencies

```txt
playwright>=1.40.0
watchdog>=3.0.0
```

Install:
```bash
pip install playwright watchdog
playwright install
```

---

## File Locations

```
AI_Employee_Vault/
├── linkedin/
│   ├── config.json
│   ├── content/
│   │   └── topics.json
│   ├── manual_posts/
│   ├── posted_archive/
│   └── scheduled/
├── credentials/
│   └── linkedin_credentials.json
├── logs/
│   └── linkedin/
└── scripts/
    ├── linkedin_*.py (7 files)
```

---

## Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0 | 2026-03-05 | Initial implementation |
| | | - Full automation pipeline |
| | | - AI content generation |
| | | - Scheduling system |
| | | - Manual post support |

---

## Related Skills

- `twitter-x-post` - Twitter/X automation
- `approval-workflow` - Human-in-the-loop approvals
- `task-scheduler` - General scheduling
- `plan-generator` - Content planning

---

*Generated: 2026-03-05*  
*AI Employee Silver Tier*  
*LinkedIn Automation v1.0*
