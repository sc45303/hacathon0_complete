# LinkedIn Automation System

**Fully automated LinkedIn posting with AI content generation**

---

## 🚀 Features

- ✅ **AI-Powered Content Generation** - Qwen generates professional LinkedIn posts
- ✅ **Daily Automated Posting** - Schedule and post automatically
- ✅ **Manual Post Support** - Drop a file, it gets posted automatically
- ✅ **Content Strategy** - Rotates between content types for variety
- ✅ **Safety & Rate Limiting** - Human-like delays and retry logic
- ✅ **Complete Logging** - Track all posts and errors
- ✅ **Configurable** - Customize posting time, tone, frequency

---

## 📁 Folder Structure

```
AI_Employee_Vault/linkedin/
├── config.json           # Configuration settings
├── content/
│   ├── topics.json       # Topics for AI generation
│   └── posts/            # Generated posts archive
├── manual_posts/         # Drop manual posts here
├── posted_archive/       # Successfully posted content
└── scheduled/            # Scheduled posts queue
```

---

## ⚙️ Configuration

Edit `linkedin/config.json`:

```json
{
  "linkedin": {
    "auto_posting_enabled": true,      // Enable/disable auto posting
    "posting_time": "09:00",           // When to post (24h format)
    "timezone": "UTC",                 // Your timezone
    "posts_per_week": 5,               // Max posts per week
    "tone": "professional",            // professional/bold/educational
    "auto_generate_content": true,     // AI generate posts
    "manual_post_priority": true,      // Manual posts go first
    "rate_limiting": {
      "min_delay_seconds": 30,
      "max_delay_seconds": 120
    }
  }
}
```

---

## 🔑 Setup

### 1. Install Dependencies

```bash
pip install playwright
playwright install
pip install watchdog
```

### 2. Configure LinkedIn Credentials

Create `credentials/linkedin_credentials.json`:

```json
{
  "email": "your.email@example.com",
  "password": "your-password"
}
```

**⚠️ Security:** Never commit this file to Git!

### 3. Test Connection

```bash
cd scripts
python linkedin_automation.py --status
```

---

## 📝 Usage

### Generate a Post

```bash
# Auto-generate with random topic
python linkedin_automation.py --generate

# Generate with specific content type
python linkedin_automation.py --generate --content-type educational

# Generate with specific topic
python linkedin_automation.py --generate --topic "AI automation"
```

### Post Content

```bash
# Post scheduled content now
python linkedin_automation.py --post

# Run single automation cycle
python linkedin_automation.py --run
```

### Continuous Mode

```bash
# Run continuously (checks every 15 min)
python linkedin_automation.py --continuous

# Custom interval
python linkedin_automation.py --continuous --interval 30
```

### Check Status

```bash
python linkedin_automation.py --status
```

---

## 📬 Manual Posts

### Quick Post

1. Create a text file in `linkedin/manual_posts/`
2. Name it anything (e.g., `my_post.txt`)
3. Add your content
4. Automation will detect and schedule it

### With Metadata

Create a JSON file:

```json
{
  "content": "Your post content here...",
  "metadata": {
    "campaign": "product_launch",
    "priority": "high"
  }
}
```

### Template

Use `manual_posts/TEMPLATE.json` as a starting point.

---

## 🎯 Content Types

The AI rotates between these content types:

| Type | Purpose | Example Hook |
|------|---------|--------------|
| **Educational** | Teach something | "Here's what I learned about..." |
| **Storytelling** | Share a story | "Last week, something happened..." |
| **Authority** | Show expertise | "After working with 100+ clients..." |
| **Insights** | Industry trends | "The biggest trend in AI right now..." |
| **Product** | Showcase offerings | "We just launched something..." |
| **Case Study** | Success stories | "How we helped achieve 10x growth..." |

---

## 📊 Logging

All activity is logged to `logs/linkedin/`:

- `linkedin_YYYY-MM-DD.log` - Daily activity log
- `posts.jsonl` - Post history (JSONL format)
- `actions.jsonl` - Action audit trail

View recent logs:

```bash
# Today's log
type ..\logs\linkedin\linkedin_*.log

# Post history
type ..\logs\linkedin\posts.jsonl
```

---

## 🔄 Scheduling

### How It Works

1. **Check Time** - Compares current time to `posting_time`
2. **Check Limits** - Ensures under `posts_per_week` limit
3. **Post or Generate** - Posts scheduled content or generates new
4. **Archive** - Moves posted content to archive

### Schedule Priority

1. Manual posts (if `manual_post_priority: true`)
2. Scheduled posts (due posts first)
3. Auto-generated posts

---

## 🛡️ Safety Features

- **Rate Limiting** - Random delays between actions (30-120s)
- **Human-like Typing** - Simulates natural typing speed
- **Retry Logic** - Retries failed posts (max 3 attempts)
- **Dry Run Mode** - Test without posting (`"dry_run": true`)
- **Session Management** - Reuses login sessions

---

## 📈 Content Strategy

### Best Practices

1. **Mix Content Types** - Don't post the same type twice in a row
2. **Vary Hooks** - AI avoids repeating similar openings
3. **Relevant Hashtags** - 3-5 hashtags per post
4. **Engaging CTAs** - End with questions or calls-to-action
5. **Optimal Length** - 150-300 words per post

### Topics

Edit `content/topics.json` to customize AI topics:

```json
[
  "Your expertise area 1",
  "Your expertise area 2",
  "Industry you're in"
]
```

---

## 🐛 Troubleshooting

### Login Failed

```
Error: Login failed
```

**Solution:** Check credentials in `credentials/linkedin_credentials.json`

### Post Not Appearing

```
Warning: Could not find post button
```

**Solution:** LinkedIn may have updated UI. Check browser in non-headless mode:

```python
# In linkedin_auth.py, change headless=False
await self.auth.login(headless=False)
```

### Rate Limit Error

```
Error: Too many requests
```

**Solution:** Increase `rate_limiting` delays in config

---

## 📋 Examples

### Example 1: Daily Auto-Post

```bash
# Add to Task Scheduler (Windows)
# Run every day at 9 AM
python linkedin_automation.py --run
```

### Example 2: Generate Week of Content

```bash
# Generate 5 posts for the week
python -c "
from linkedin_content_generator import LinkedInContentGenerator
gen = LinkedInContentGenerator('..', 'linkedin/config.json')
gen.generate_batch(5)
"
```

### Example 3: Quick Manual Post

```bash
# Create post file
echo "Just shipped a major feature! Here's what I learned..." > linkedin/manual_posts/quick.txt

# Automation will detect and post within 5 minutes
```

---

## 🔗 Integration

### With Main Automation Runner

Add to `automation_runner.py`:

```python
# LinkedIn automation (every 15 min)
subprocess.Popen([
    sys.executable,
    'linkedin_automation.py',
    '--continuous',
    '--interval', '15'
])
```

### With Task Scheduler

See `task_scheduler.py` for cron-like scheduling.

---

## 📝 License

Part of Personal AI Employee project.

---

## 🎉 Success!

Your LinkedIn automation is ready! Check `posted_archive/` for successful posts.

**Next Steps:**
1. Configure your topics in `content/topics.json`
2. Set your preferred posting time in `config.json`
3. Run `--generate` to create your first post
4. Run `--continuous` for 24/7 automation
