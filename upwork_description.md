# Upwork portfolio description (ready-to-paste)

## Title (under 70 chars)
> **24/7 AI Voice Receptionist (Twilio + FastAPI + OpenAI, EN/ES/RU)**

Alternative shorter variants:
- *Multilingual AI Voice Receptionist for Restaurants (Twilio + FastAPI)*
- *Production AI Phone Agent — Booking, Qualification, Slack/CRM*
- *Voice AI Receptionist with Live Manager Dashboard (Twilio + OpenAI)*

## Description (~230 words)

Built a production-style **24/7 AI voice receptionist** for upscale hospitality — modeled on a fictional *Restaurant N Beverly Hills* (real architecture, anonymized brand). The agent answers inbound phone calls, holds a real conversation in **English / Spanish / Russian** with mid-call language switching, qualifies the caller's intent (`reservation` / `private_event` / `takeout`), captures structured lead details, and writes them to Slack, CRM, and a manager dashboard.

🔥 **What's in the box:**
- 🎙 Twilio Voice + ConversationRelay (real-time WebSocket), ElevenLabs TTS, Deepgram STT, OpenAI streaming
- 🌍 Multilingual NLU (en/ru/es) — spoken date/time → ISO, party-size with "adults + kids" math, intent priority, FAQ matcher
- 🍽 Fuzzy menu lookup + allergen-safe filter (nut / shellfish / dairy / gluten / fish / egg) with cross-lingual lookup ("Сколько стоит томагавк?")
- 💬 Read-back confirmation before saving + mid-call corrections ("actually make it six")
- 📞 Recording with **CA two-party-consent disclosure** in the welcome greeting + embedded audio player in the dashboard
- 📊 Manager web dashboard at `/dashboard` — leads, calls, conversion funnel, phrase metrics
- 🤖 32 YAML end-to-end scenarios run through the real WebSocket in ~45 seconds — no Twilio bill, no LLM cost to verify a change

📈 **Verifiable numbers:**
- **107 pytest tests** + 32 YAML scenarios passing
- 3 languages, 6 intents, ~12 FAQ topics, 48-item demo menu
- ~5 200 LOC Python, fully typed, async SQLAlchemy
- Deploys via Docker → Render or Railway

**Demo evidence:** dashboard screenshots, per-call detail screenshots, and 32 YAML scenarios included in the repo. Sandbox / live walkthrough available on request — Twilio sandbox setup takes ~5 minutes.
**Code:** https://github.com/KirillHat/restaurant-n-voice-ai

## Skills / tags
`Python` · `FastAPI` · `Twilio` · `Twilio Voice` · `Twilio ConversationRelay` · `OpenAI` · `OpenAI streaming Chat Completions` · `Whisper` · `ElevenLabs` · `Deepgram` · `STT` · `TTS` · `Voice AI` · `Conversational AI` · `WebSocket` · `SQLAlchemy` · `SQLite` · `async Python` · `Slack API` · `CRM webhooks` · `Sevenrooms` · `pytest` · `Docker` · `Render` · `Railway`

## Suggested cover & gallery images

- **Cover image:** `screenshots/all_screens.png` — grid of dashboard + per-call view + Slack lead + funnel
- **Gallery (6 shots in this order):**
  1. `screenshots/01_dashboard.png` — manager dashboard with leads, funnel, phrase metrics
  2. `screenshots/02_call_detail.png` — per-call page with transcript bubbles + audio player
  3. `screenshots/03_slack_lead.png` — Slack lead alert card
  4. `screenshots/04_funnel.png` — conversion funnel diagram
  5. `screenshots/05_scenarios_report.png` — 32-scenario report Markdown rendered
  6. `screenshots/06_yaml_scenario.png` — YAML scenario source with assertions

## Suggested rate / pricing

- **Hourly rate:** $50 – $80 / hr
- **Fixed-price (1-language MVP, 1 venue):** $2 800 – $4 200
- **Fixed-price (full stack, 3 languages, CRM + Slack):** $5 500 – $8 500
- **Add-ons:**
  - Sevenrooms / OpenTable live integration: $800 – $1 400
  - SMS confirmation + 24h reminder loop: $400 – $700
  - Human-handoff escalation flow: $500 – $900
  - White-label dashboard with custom branding: $600 – $1 200

## Pinned first reply to a client

> Hey {{name}}, thanks for reaching out! Quick look-around:
> – Code & full README: https://github.com/KirillHat/restaurant-n-voice-ai
> – Live demo / dashboard: happy to share a sandbox endpoint on a call (no public phone number — Twilio sandbox spins up in ~5 min)
> – 32 YAML scenarios I run on every change (so you can read a transcript instead of dialing in)
>
> The build covers Twilio Voice + ConversationRelay, OpenAI streaming, ElevenLabs/Deepgram, and a manager dashboard with recording playback. EN/ES/RU out of the box.
>
> Happy to jump on a 20-min call and walk through your specific stack (Sevenrooms / OpenTable / your CRM). What time zone are you in?
