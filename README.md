<h3 align="center">AI Voice Receptionist</h3>

<p align="center"><em>24/7 phone host that answers, qualifies, records, and books — with a YAML-driven scenario harness so you don't need a phone to test it.</em></p>

<p align="center">
  <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/python-3.10+-blue.svg" alt="Python 3.10+"></a>
  <a href="https://fastapi.tiangolo.com/"><img src="https://img.shields.io/badge/FastAPI-0.121-009688?logo=fastapi&logoColor=white" alt="FastAPI"></a>
  <a href="https://www.twilio.com/voice"><img src="https://img.shields.io/badge/Twilio-Voice-F22F46?logo=twilio&logoColor=white" alt="Twilio Voice"></a>
  <a href="https://platform.openai.com/"><img src="https://img.shields.io/badge/OpenAI-streaming-412991?logo=openai&logoColor=white" alt="OpenAI"></a>
  <a href="https://elevenlabs.io/"><img src="https://img.shields.io/badge/ElevenLabs-TTS-000000" alt="ElevenLabs"></a>
  <a href="https://deepgram.com/"><img src="https://img.shields.io/badge/Deepgram-STT-13ef93" alt="Deepgram"></a>
  <a href="Dockerfile"><img src="https://img.shields.io/badge/Docker-ready-2496ed?logo=docker&logoColor=white" alt="Docker"></a>
  <img src="https://img.shields.io/badge/tests-107%20passing-brightgreen" alt="107 tests passing">
  <img src="https://img.shields.io/badge/scenarios-32%20YAML-blue" alt="32 YAML scenarios">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License: MIT"></a>
</p>

Production-style **AI voice receptionist** for upscale hospitality (modelled on *Restaurant N Beverly Hills*, a fictional venue used for portfolio demo):

- answers inbound calls 24/7 in **English / Spanish / Russian** with mid-call language switching
- qualifies caller intent (`reservation` / `private_event` / `takeout`) and captures structured lead details
- pushes leads to Slack / CRM / Sevenrooms (when wired)
- records the call, persists metadata, and exposes per-call transcripts + a manager dashboard
- ships with a **scenario harness** — 32 YAML scenarios run end-to-end through the WebSocket layer in ≈45 seconds, no phone calls or Twilio bills required

---

## 📸 Screenshots

<table>
  <tr>
    <td align="center" width="50%"><img src="screenshots/01_dashboard.png" width="100%"><br><sub><b>Manager dashboard</b><br>leads, calls, funnel, phrase metrics</sub></td>
    <td align="center" width="50%"><img src="screenshots/02_call_detail.png" width="100%"><br><sub><b>Per-call detail</b><br>localized transcript bubbles + embedded recording player</sub></td>
  </tr>
  <tr>
    <td align="center" width="50%"><img src="screenshots/03_slack_lead.png" width="100%"><br><sub><b>Slack lead alert</b><br>real-time push when a call qualifies</sub></td>
    <td align="center" width="50%"><img src="screenshots/04_funnel.png" width="100%"><br><sub><b>Conversion funnel</b><br>booking callers vs FAQ-only, drop-off by stage</sub></td>
  </tr>
  <tr>
    <td align="center" width="50%"><img src="screenshots/05_scenarios_report.png" width="100%"><br><sub><b>YAML scenario report</b><br>32 scenarios driven through the live WebSocket</sub></td>
    <td align="center" width="50%"><img src="screenshots/06_yaml_scenario.png" width="100%"><br><sub><b>Scenario source</b><br>declarative en/ru/es turns + captured-field assertions</sub></td>
  </tr>
</table>

---

## ✨ Features

### Voice flow
- Twilio Voice webhook → `<Connect><ConversationRelay>` TwiML
- WebSocket loop at `/ws/conversationrelay` with **ElevenLabs TTS + Deepgram STT**
- Caller-side **interruption handling** (barge-in) and **silence-timeout** nudge / graceful end
- **Mid-call language switching** (`en-US` / `es-US` / `ru-RU`)
- Streaming OpenAI Chat Completions, deterministic fallbacks, **deterministic confirmation** on the completion turn (no LLM hallucinations on the final number / date)
- Multi-turn qualification state machine with SQLite persistence + **read-back loop** before saving the lead

### Conversational polish
- `services/prosody.py` — natural fillers ("of course", "let me see", "так", "a ver"), thinking pauses ("Mmm,", "Так,"), localized holding phrases, name-prefix scrubber, hold-request detection
- `services/turn_taking.py` — pause and holding-phrase delay scale with the caller's utterance length
- `services/caller_profile.py` — preferred language, speech pace, formality, intent histogram, **returning-caller greeting** with last-known name on the second visit

### Multilingual NLU (no LLM in the path)
- `services/datetime_nlu.py` — spoken datetime → ISO-8601 in business timezone (en/ru/es), day-month-name parsing (*"May 9"* / *"9 мая"* / *"9 de mayo"*), PM/AM modifiers, restaurant-context PM heuristic, midnight handler, year roll-forward
- `services/qualifier.py` — intent priority (`private_event > takeout > reservation`), state-aware extraction of name / party-size / datetime, **mixed adults+kids** party math, mid-call correction detection ("actually make it six")
- `services/faq.py` — deterministic FAQ matcher (hours / valet / DJ / dress code / private dining / smoking / wifi / pets / parking / corkage / wine list / kids menu) with **booking-intent guard**
- `services/menu.py` — fuzzy menu lookup ("do you have tomahawk", "Сколько стоит томагавк", "¿Tienen aglio e olio?") + allergen-safe filter for nut / shellfish / dairy / gluten / fish / egg
- `services/business_hours.py` — closed-state greeting, late-night Thu–Sat window respected

### Manager-facing
- Web dashboard at `/dashboard` — leads, calls, funnel, phrase usage, **per-call audio player** (Twilio recording streamed through a server-side proxy with auth, so the browser doesn't need Twilio creds)
- `/analytics/summary`, `/analytics/calls`, `/analytics/calls/{call_sid}`, `/analytics/funnel`, `/analytics/phrase-usage`
- Optional **daily Slack digest** (cron-style task in lifespan, configurable hour)
- **CA two-party-consent disclosure** prepended to the welcome greeting whenever recording is on

### Test surface
- 107 pytest tests
- 32 YAML scenarios — declarative caller turns + captured-field assertions, drive the real WebSocket via in-process FastAPI TestClient (no LLM/Twilio cost)
- `scripts/scenario_report.py` writes a human-readable Markdown transcript of every scenario

---

## 🧱 Stack

| Layer | Tool |
|---|---|
| Language / runtime | Python 3.10+, asyncio |
| Web | FastAPI 0.121, Uvicorn |
| Telephony | Twilio Voice + ConversationRelay (WebSocket) |
| STT | Deepgram (via ConversationRelay) |
| TTS | ElevenLabs (via ConversationRelay) |
| LLM | OpenAI Chat Completions (streaming) + Whisper for call analysis |
| DB | SQLite + SQLAlchemy 2.0 async + aiosqlite |
| Slack | Webhook (`/services/slack_client.py`) |
| Deploy | Docker, Render (`render.yaml`), Railway |
| Tests | pytest, httpx test client, ruff |

---

## 🏗 Architecture

```
                                ┌──────────────────────┐
   Caller (PSTN) ───────────────│  Twilio Voice        │
                                │  + ConversationRelay │
                                └──────┬───────────────┘
                                       │ webhook + WebSocket
                                       ▼
   ┌──────────────────────────────────────────────────────┐
   │  FastAPI app (this repo)                              │
   │  ├─ /webhooks/voice/incoming    (TwiML response)      │
   │  ├─ /ws/conversationrelay       (real-time loop)      │
   │  ├─ qualifier  → datetime_nlu / faq / menu / prosody  │
   │  ├─ llm_stream → OpenAI (streamed)                    │
   │  └─ SQLite ←─ CallSession / Lead / CallerProfile      │
   └──────┬─────────────────┬────────────────┬─────────────┘
          │                 │                │
          ▼                 ▼                ▼
       Slack lead       CRM webhook     Sevenrooms (stub)
                                            │
                                            ▼
                                      Manager: /dashboard
```

---

## 🚀 Quickstart

```bash
git clone https://github.com/KirillHat/ai-voice-receptionist.git
cd ai-voice-receptionist
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env  # fill in TWILIO/OPENAI/ELEVENLABS keys
uvicorn app.main:app --reload --port 8000
```

In another terminal:

```bash
ngrok http 8000
```

Set the Twilio Voice phone number's webhook URL to `https://<your-ngrok-domain>/webhooks/voice/incoming` (POST). Open `http://localhost:8000/dashboard` for the manager view.

---

## 🧪 Tests

```bash
# Unit + WebSocket integration (107 tests, ~55s)
pytest -v

# Just the 32 YAML scenarios driven through the real WebSocket
pytest tests/test_scenarios.py -v
```

Or generate a Markdown transcript review of every scenario:

```bash
python scripts/scenario_report.py
# writes scenarios_report.md with one section per scenario:
#   - the full caller / agent transcript
#   - captured fields (intent / name / party / datetime / label)
#   - any failed assertions
```

To run scenarios against a deployed instance instead of in-process:

```bash
SCENARIO_WS_URL=wss://your-prod-domain/ws/conversationrelay \
SCENARIO_HTTP_URL=https://your-prod-domain \
pytest tests/test_scenarios.py -v
```

---

## 🎙 Real-call analysis

Every call is recorded by default (with CA two-party-consent disclosure in the greeting). To Whisper-transcribe and review the last N production calls:

```bash
python scripts/analyze_real_calls.py --limit 6
# downloads MP3s, runs OpenAI Whisper, pulls the in-app transcript and
# Twilio per-call notifications, and writes docs/reports/real_calls_report.md
```

For a single call, `scripts/transcribe.py CA<call_sid>` does the same one at a time.

---

## 🔑 Environment variables

See `.env.example`. The important ones:

| Var | Purpose | Default |
|---|---|---|
| `TWILIO_ACCOUNT_SID` / `TWILIO_AUTH_TOKEN` | Twilio creds | — |
| `TWILIO_VOICE_FROM` | The phone number callers dial | — |
| `APP_BASE_URL` | Public base URL for callbacks (Railway / Render domain) | `http://localhost:8000` |
| `VOICE_MODE` | `conversationrelay` (recommended) or `twiml_gather` | `twiml_gather` |
| `CONVERSATIONRELAY_TTS_PROVIDER` / `_STT_PROVIDER` | TTS/STT vendors | `ElevenLabs` / `Deepgram` |
| `CONVERSATIONRELAY_TTS_VOICE` / `_VOICE_EN/_ES/_RU` | Optional voice key per locale | empty |
| `OPENAI_API_KEY`, `OPENAI_MODEL` | LLM streaming config | — / `gpt-4o-mini` |
| `VOICE_HOLDING_PHRASE_DELAY_FAST_MS` / `_SLOW_MS` | When the agent emits "One moment, please" if LLM stalls | 8000 / 12000 |
| `VOICE_DISFLUENCY_RATE` | Probability (0–1) of prepending a soft acknowledgement | 0.18 |
| `VOICE_SILENCE_NUDGE_SEC` / `_ENDCALL_SEC` | Silent-caller nudge + graceful end | 15 / 35 |
| `RECORD_CALLS` | Auto-start a recording on each call (also enables CA two-party disclosure) | `true` |
| `CRM_WEBHOOK_URL` / `SLACK_WEBHOOK_URL` | Lead fan-out targets | — |
| `DAILY_DIGEST_ENABLED` + `DAILY_DIGEST_HOUR_LOCAL` | Daily Slack digest cron | off / 23 |
| `ENABLE_SEVENROOMS` (+ `SEVENROOMS_*`) | Sevenrooms reservation handoff (stubbed) | off |

---

## 🌐 API endpoints

| Method | Path | Purpose |
|---|---|---|
| POST | `/webhooks/voice/incoming` | Twilio voice webhook |
| POST | `/webhooks/voice/collect` | Twilio Gather turn (legacy mode) |
| POST | `/webhooks/voice/relay-action` | ConversationRelay action callback |
| WS  | `/ws/conversationrelay` | Real-time ConversationRelay socket |
| POST | `/webhooks/voice/recording-status` | Recording lifecycle |
| GET  | `/dashboard` | Manager web view |
| GET  | `/dashboard/call/{sid}` | Per-call detail page (transcript + audio) |
| GET  | `/dashboard/recording/{sid}` | Server-side audio proxy (Twilio auth) |
| GET  | `/analytics/summary` | Aggregate stats |
| GET  | `/analytics/calls` | Most recent calls |
| GET  | `/analytics/calls/{call_sid}` | Full transcript + captured fields |
| GET  | `/analytics/funnel` | Booking funnel + drop-off |
| GET  | `/analytics/phrase-usage` | Canonical phrase emission counter |
| POST | `/admin/digest/run` | Trigger the daily Slack digest immediately |
| GET  | `/healthz` | Health check |
| GET  | `/metrics` | Prometheus-style request metrics |

---

## 📦 Deploy

Two deploy paths are wired in:

- **Render** — `render.yaml` defines a web service + a persistent disk for SQLite. Push to the connected repo and Render auto-builds the Dockerfile.
- **Railway** — `Dockerfile` + `railway.yaml` style env-var config. `railway up --detach` ships the current working tree.

Set `APP_BASE_URL` to the public domain so Twilio callback signing works.

---

## 📁 Project structure

```
app/
  main.py                       — FastAPI app, lifespan, observability middleware
  config.py                     — pydantic-settings, env-var schema
  services/
    conversationrelay_twiml.py  — TwiML for <ConversationRelay>
    qualifier.py                — intent + state machine + multilingual extractors
    datetime_nlu.py             — multilingual datetime → ISO-8601
    faq.py                      — deterministic FAQ matcher (en/ru/es)
    menu.py                     — fuzzy menu lookup + allergen filter
    business_hours.py           — closed-state awareness
    language_router.py          — language detection, localized prompts
    llm_stream.py               — OpenAI streaming + system prompt
    prosody.py                  — fillers, holding phrases, hold-request detection
    turn_taking.py              — adaptive pause / holding-phrase timing
    caller_profile.py           — per-phone preferences, returning-caller branch
    funnel.py                   — analytics aggregator
    dashboard.py                — manager HTML view
    digest.py                   — daily Slack digest cron
    phrase_metrics.py           — canonical-phrase emission counter
    crm_client.py / slack_client.py / sevenrooms_client.py
  storage/
    db.py / models.py           — async SQLAlchemy: CallSession, Lead, CallerProfile
  webhooks/voice.py             — all Twilio HTTP + WebSocket handlers

scenarios/                       — 32 YAML scenarios (en/ru/es)
scripts/
  simulate_call.py              — CLI WebSocket simulator
  scenario_report.py            — non-failing harness → docs/reports/scenarios_report.md
  seed_demo_calls.py            — drive synthetic calls against a deployed instance
  transcribe.py                 — Whisper one call + merge with app transcript
  analyze_real_calls.py         — Whisper N recent calls + Markdown report
  scrape_menu.py                — WordPress menu scraper (example URL)
data/menu.json                  — fictional demo menu (48 items)
docs/                           — architecture / case study / setup / roadmap / brand profile
screenshots/                    — README screenshots + render script
tests/                          — 107 tests + scenario discovery
```

---

## License

MIT © Kirill Hat
