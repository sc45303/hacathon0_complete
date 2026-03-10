"""
LinkedIn Content Generator
AI-powered content generation using Qwen model
"""

import json
import random
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Optional
import subprocess
import sys


class LinkedInContentGenerator:
    """Generate LinkedIn posts using Qwen AI."""

    CONTENT_TYPES = {
        "educational": {
            "description": "Teach something valuable",
            "hooks": [
                "Here's what I learned about {topic}...",
                "Most people don't know this about {topic}...",
                "The truth about {topic} that nobody tells you...",
                "I spent {time} learning {topic}. Here's what worked:",
                "Stop making this mistake with {topic}..."
            ]
        },
        "storytelling": {
            "description": "Share a personal or client story",
            "hooks": [
                "Last week, something happened that changed my perspective...",
                "I'll never forget the day when...",
                "Here's the story of how I...",
                "From {start} to {end}. Here's my journey:",
                "The biggest lesson I learned from {experience}..."
            ]
        },
        "authority": {
            "description": "Establish expertise and thought leadership",
            "hooks": [
                "After working with {number} clients, I've noticed...",
                "Here's my framework for {topic}...",
                "The {number}-step process I use for...",
                "Why I believe {contrarian_view}...",
                "Unpopular opinion: {statement}..."
            ]
        },
        "insights": {
            "description": "Share industry insights or trends",
            "hooks": [
                "The biggest trend in {industry} right now...",
                "What {year} means for {industry}...",
                "I analyzed {number} {things}. Here's what I found:",
                "The data shows something interesting about...",
                "Here's what {expert/company} just announced..."
            ]
        },
        "product": {
            "description": "Showcase products or services",
            "hooks": [
                "We just launched something exciting...",
                "Here's how {product} helps you...",
                "The problem with {old_way} vs our solution...",
                "What's new in {product} this month...",
                "Behind the scenes of building {product}..."
            ]
        },
        "case_study": {
            "description": "Share client success stories",
            "hooks": [
                "How we helped {client} achieve {result}...",
                "From {problem} to {solution}. Here's the case study:",
                "The exact strategy we used to get {result}...",
                "{client} was struggling with {problem}. Then...",
                "Case study: {number}% increase in {metric}..."
            ]
        }
    }

    def __init__(self, vault_path: str, config_path: str):
        self.vault_path = Path(vault_path)
        self.config_path = Path(config_path)
        self.content_dir = self.vault_path / "linkedin" / "content"
        self.content_dir.mkdir(parents=True, exist_ok=True)

        self.config = self._load_config()
        self.topics = self._load_topics()

    def _load_config(self) -> Dict:
        """Load configuration."""
        if self.config_path.exists():
            with open(self.config_path, "r", encoding="utf-8") as f:
                return json.load(f)
        return {}

    def _load_topics(self) -> List[str]:
        """Load topics from content folder."""
        topics_file = self.content_dir / "topics.json"
        if topics_file.exists():
            with open(topics_file, "r", encoding="utf-8") as f:
                return json.load(f)

        # Default topics if file doesn't exist
        return [
            "AI and automation",
            "Software development",
            "Career growth",
            "Leadership",
            "Productivity",
            "Technology trends",
            "Remote work",
            "Entrepreneurship"
        ]

    def _generate_with_qwen(self, prompt: str) -> str:
        """Generate content using Qwen model or fallback to templates."""
        try:
            # Try to use Qwen CLI
            cmd = [
                sys.executable,
                "-c",
                f"""
import subprocess
import sys

try:
    result = subprocess.run(
        ['qwen', '-p', '''{prompt}'''],
        capture_output=True,
        text=True,
        timeout=60
    )
    print(result.stdout)
except Exception as e:
    print(f"Error: {{e}}")
"""
            ]
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=90)
            if result.stdout and "Error:" not in result.stdout:
                return result.stdout.strip()
        except Exception as e:
            pass
        
        # Fallback to template-based generation
        return self._generate_fallback_content(prompt)
    
    def _generate_fallback_content(self, prompt: str) -> str:
        """Generate content using templates when Qwen is not available."""
        # Professional post templates
        templates = [
            """I've been thinking about this topic lately.

Here are my key insights:

1. Start with understanding the fundamentals
2. Practice consistently and deliberately
3. Learn from both successes and failures
4. Share your knowledge with others

The journey of mastery is ongoing.

What's your experience with this? I'd love to hear your thoughts in the comments.

#Professional #Growth #Learning""",
            
            """Just wrapped up an interesting project.

Key takeaways:
• Planning is crucial but flexibility is key
• Communication makes or breaks a team
• Small improvements compound over time
• Always focus on delivering value

Grateful for the learning opportunity.

What's the biggest lesson you've learned recently?

#Career #Development #Teamwork""",
            
            """Here's something I wish I knew earlier in my career.

Success isn't about working harder—it's about working smarter.

Focus on:
→ High-impact activities
→ Building strong relationships
→ Continuous learning
→ Work-life balance

The compound effect of small, consistent actions is powerful.

What advice would you give to your younger self?

#CareerAdvice #Success #Mindset""",
            
            """The landscape is changing faster than ever.

Adaptability is no longer optional—it's essential.

Stay relevant by:
1. Embracing lifelong learning
2. Building a diverse skill set
3. Networking with purpose
4. Staying curious and open-minded

Change is the only constant. Make it your ally.

How are you preparing for the future?

#FutureOfWork #Adaptability #Growth""",
            
            """Behind every success is a story of persistence.

I've learned that:
• Failure is feedback, not final
• Obstacles are opportunities in disguise
• Consistency beats intensity
• Your network is your net worth

Keep pushing forward. Your breakthrough is closer than you think.

What's keeping you motivated right now?

#Motivation #Persistence #Success"""
        ]
        
        return templates[hash(prompt) % len(templates)]

    def generate_post(self, content_type: Optional[str] = None, topic: Optional[str] = None) -> Dict:
        """
        Generate a LinkedIn post.

        Args:
            content_type: Type of content (educational, storytelling, etc.)
            topic: Specific topic to write about

        Returns:
            Dict with post content, hashtags, and metadata
        """
        # Select content type
        if not content_type:
            content_type = random.choice(list(self.CONTENT_TYPES.keys()))

        # Select topic
        if not topic:
            topic = random.choice(self.topics)

        # Get hook template
        content_info = self.CONTENT_TYPES.get(content_type, self.CONTENT_TYPES["educational"])
        hook_template = random.choice(content_info["hooks"])

        # Fill in template variables
        hook = hook_template.format(
            topic=topic,
            time=random.choice(["weeks", "months", "years"]),
            number=random.randint(3, 100),
            start=random.choice("struggling confused starting out"),
            end=random.choice("successful confident expert"),
            experience=topic,
            industry=topic,
            year=datetime.now().year,
            things=random.choice(["projects" "codebases" "teams"]),
            expert=random.choice("Google" "Microsoft" "OpenAI"),
            company=random.choice("Google" "Microsoft" "OpenAI"),
            client=random.choice("a client" "a startup" "an enterprise"),
            result=random.choice("10x growth" "amazing results" "success"),
            problem=random.choice("low engagement" "poor performance" "challenges"),
            solution=random.choice("our system" "the right approach" "automation"),
            old_way=random.choice("manual work" "traditional methods" "old tools"),
            product=random.choice("our platform" "our tool" "our service"),
            metric=random.choice("revenue" "engagement" "productivity"),
            contrarian_view=random.choice("hustle culture is dead" "more code != better"),
            statement=random.choice("meetings should be emails" "perfectionism is overrated")
        )

        # Generate body using Qwen
        body_prompt = f"""
Write a professional LinkedIn post body (3-5 short paragraphs) about {topic}.

Context: {content_info['description']}
Opening hook: {hook}

Requirements:
- Keep paragraphs short (1-3 sentences each)
- Use line breaks for readability
- Include specific examples or actionable advice
- End with a question or call-to-action
- Professional but conversational tone
- No emojis
- Total length: 150-300 words

Write the post body only (no hashtags):
"""

        body = self._generate_with_qwen(body_prompt)

        # Generate hashtags
        hashtags = self._generate_hashtags(topic, content_type)

        # Combine post
        full_post = f"{hook}\n\n{body}\n\n{hashtags}"

        return {
            "content": full_post,
            "hook": hook,
            "body": body,
            "hashtags": hashtags,
            "content_type": content_type,
            "topic": topic,
            "generated_at": datetime.now().isoformat(),
            "character_count": len(full_post)
        }

    def _generate_hashtags(self, topic: str, content_type: str) -> str:
        """Generate relevant hashtags."""
        config_hashtags = self.config.get("linkedin", {}).get("hashtags", {})

        if not config_hashtags.get("enabled", True):
            return ""

        min_count = config_hashtags.get("min_count", 3)
        max_count = config_hashtags.get("max_count", 5)

        # Topic-based hashtags
        topic_tags = [
            f"#{topic.replace(' ', '')}",
            f"#{topic.replace(' ', '')}Tips",
            f"#{topic.replace(' ', '')}Expert"
        ]

        # Content type hashtags
        type_tags = {
            "educational": ["#Learning", "#Education", "#Skills"],
            "storytelling": ["#Storytelling", "#Journey", "#Experience"],
            "authority": ["#ThoughtLeadership", "#Expertise", "#Leadership"],
            "insights": ["#Insights", "#Trends", "#Analysis"],
            "product": ["#Product", "#Innovation", "#Tech"],
            "case_study": ["#CaseStudy", "#Results", "#Success"]
        }

        # General LinkedIn hashtags
        general_tags = [
            "#LinkedIn", "#Professional", "#Career", "#Growth",
            "#Networking", "#Business", "#Success", "#Motivation"
        ]

        # Combine and select
        all_tags = topic_tags + type_tags.get(content_type, []) + general_tags
        selected = random.sample(all_tags, min(max_count, len(all_tags)))

        return " ".join(selected[:max_count])

    def save_post(self, post: Dict, filename: Optional[str] = None) -> Path:
        """Save generated post to file."""
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"post_{timestamp}.json"

        post_file = self.content_dir / filename
        with open(post_file, "w", encoding="utf-8") as f:
            json.dump(post, f, indent=2, ensure_ascii=False)

        return post_file

    def generate_batch(self, count: int = 5) -> List[Dict]:
        """Generate multiple posts."""
        posts = []
        used_types = set()

        for i in range(count):
            # Rotate content types
            available_types = list(self.CONTENT_TYPES.keys())
            remaining_types = [t for t in available_types if t not in used_types]

            if remaining_types:
                content_type = random.choice(remaining_types)
            else:
                content_type = random.choice(available_types)
                used_types.clear()

            used_types.add(content_type)

            post = self.generate_post(content_type=content_type)
            posts.append(post)
            self.save_post(post)

        return posts
