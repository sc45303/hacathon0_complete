---
type: email
from: "Adrian | JS Mastery" <contact@jsmastery.pro>
to: sc3078745@gmail.com
subject: Books can talk now. Build the voice AI version in Next.js
received: 2026-03-11T21:35:51.567553
priority: normal
category: Client Request
status: needs_action
gmail_id: 19cd84b1e4e54f4b
needs_reply: true
---

## Email Content

**From:** "Adrian | JS Mastery" <contact@jsmastery.pro>  
**To:** sc3078745@gmail.com  
**Subject:** Books can talk now. Build the voice AI version in Next.js  
**Date:** Tue, 10 Mar 2026 15:08:47 +0000

---

Real voice, ElevenLabs personas, persistent convos. Full-stack walk-through.

͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏
  ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏
  ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏
  ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏
  ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏
  ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏
  ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­͏   ­
Hey suhail khan 👋

PDFs don't talk. They just sit there, alone in silence.

Most devs call it a day after search + highlight. But imagine your book actually answering in a voice that doesn't sound like a
robot reading a script.
 
In the new video, I drop the full build: upload any PDF, extract the content cleanly, wire it to Vapi
[https://docs.vapi.ai/quickstart/introduction]for sub-600ms voice turns, layer on ElevenLabs personas
[https://elevenlabs.io/docs/eleven-agents/guides/quickstarts/next-js] so the tone actually matches the book's vibe, persist
sessions and transcripts in MongoDB, lock it down with Clerk, and wrap everything in Next.js 15.
 
You walk away with production-grade voice AI: secure auth, real streaming audio, conversation state that doesn't forget what you
said two turns ago, and architecture that won't embarrass you in six months.
 



 
Here's what nobody tells you about building this. 👇

PDF text isn't stored the way you think. PDFs don't store content linearly they store coordinates. So "page 1, paragraph 1" can
come out as scrambled chunks depending on layout. Naive extraction works fine on plain docs and breaks silently on everything
else. The video covers a combination approach using pdf-parse [https://www.npmjs.com/package/pdf-parse] and pdfjs-dist
[https://www.npmjs.com/package/pdfjs-dist] that handles most real-world cases without choking.
 
Voice agents don't remember anything by default. If you don't explicitly pass session context on every turn, your AI starts
answering like it just woke up mid-conversation. MongoDB here isn't a nice-to-have it's what keeps the conversation coherent
across turns. Skip it and your "book buddy" has the memory of a goldfish.
 
Getting under 600ms on voice responses is an architectural decision, not a luck decision. The chain is STT → LLM → TTS → stream
back to client. Each hop adds latency. You'll see exactly where the bottlenecks are and how to make deliberate choices at each
step.
 
Now, one thing I did differently in this build, and you'll see it throughout the video. 🎬
 

https://www.youtube.com/watch?vNiwawEe92Co

 
Rather than reviewing code at the end, I ran every major PR through CodeRabbit [https://coderabbit.link/jm-q1]as we built. When
the file upload and book management system came together MongoDB, PDF parsing, Vercel Blob, Clerk, toast notifications all in one
PR it was genuinely complex. Before debugging anything, I pulled up the sequence diagram CodeRabbit generates to visualize the
full flow. That single step made everything click. It's a habit worth stealing for any multi-service build.
 
The Vapi voice agent PR was massive. Before touching deployment, I went through every flag CodeRabbit raised. When you're about to
push real-time voice functionality to production, that's not the moment to wing it.
 

https://coderabbit.link/jm-q1

 
The one that actually surprised me was the subscription system PR.
 
CodeRabbit [https://coderabbit.link/jm-q1] flagged a critical security vulnerability in how plan limits were being enforced
server-side, the kind of issue that's invisible during development and very visible the moment someone exploits it. Easy fix once
it's caught. Not fun if it isn't ;)
 
That's the actual value of treating code review as part of the build, not a gate at the end of it.
 
Ready to make books talk? 👉 Build Bookified – AI Voice Conversations [https://www.youtube.com/watch?vNiwawEe92Co]
 
Code along. Deploy it. Break it. Fix it. You'll have something people actually use 🚀
 
Talk soon,
Adrian
 
P.S. Hit a wall with voice latency, interruptions, or PDF parsing before? Reply with the nastiest one. I read them all and steal
the best pain points for future deep dives.
You are receiving this email because you opted-in to receive updates from JS Mastery
JS Mastery, Mladenici 14, Viskovo, 51216, Rijeka, Croatia
Unsubscribe [https://app.loops.so/unsubscribe/cmmkqwer536b7013l8z2o32v4/9a890f52aa20e1bd032b6a45fe2c6892706ea25a009bc5b3d5a915edce2f241a24a5e7950819e51e0198d289c777cf521b385ee4530c17af5f731769]


---

## AI Suggestions

### Analysis:
- **Priority:** NORMAL
- **Category:** Client Request
- **Reply Needed:** Yes

### Recommended Actions:

1. **AI Auto-Reply** - AI will send a professional reply automatically
2. **Manual Reply** - You will write and send the reply yourself
3. **Custom Reply** - Add your exact reply below, AI will send it

### AI-Suggested Reply:

```
Dear "Adrian | JS Mastery" <contact,

Thank you for reaching out. I've received your request and will get back to you shortly with the details you need.

Best regards,
Suhail Khan
```

---

## User Actions

### Selected Option: [AUTO_REPLY | MANUAL_REPLY | CUSTOM_REPLY | ARCHIVE]
[Select one option above]

### Custom Reply (if CUSTOM_REPLY):
[Write your exact reply here if using CUSTOM_REPLY option]

### Additional Instructions:
[Any additional instructions for Qwen]

---

## Approval Required: [YES | NO]

If YES: Move to Pending_Approval/ before sending
If NO: Process immediately

---

## Instructions for Qwen

Based on the selected option above:
- If AUTO_REPLY: Generate and send professional reply
- If MANUAL_REPLY: Wait for user to send manually
- If CUSTOM_REPLY: Send the exact reply written above
- If ARCHIVE: Move to Done without sending

