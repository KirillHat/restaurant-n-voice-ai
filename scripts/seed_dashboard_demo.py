"""Seed the local SQLite with fictional calls + leads for portfolio screenshots.

Run:
    .venv/bin/python scripts/seed_dashboard_demo.py
"""

from __future__ import annotations

import asyncio
import uuid
from datetime import datetime, timedelta, timezone

from app.storage.db import init_db, session_scope
from app.storage.models import CallSession, Lead


def _sid() -> str:
    return f"CA{uuid.uuid4().hex[:30]}"


def _phone() -> str:
    return f"+1555{uuid.uuid4().hex[:7]}"


def _label_for(intent: str, party: int | None) -> str:
    if intent == "private_event":
        return "HOT" if (party or 0) >= 12 else "WARM"
    if intent == "reservation":
        return "HOT" if (party or 0) >= 6 else "WARM"
    if intent == "takeout":
        return "WARM"
    return "COLD"


def _transcript_anna() -> list[dict[str, str]]:
    return [
        {"role": "caller", "text": "здравствуйте, я бы хотела отметить день рождения у вас"},
        {"role": "assistant", "text": "Здравствуйте! Конечно, будем рады помочь с организацией. Как вас зовут?"},
        {"role": "caller", "text": "меня зовут Анна"},
        {"role": "assistant", "text": "Здравствуйте, Анна. Сколько человек планируете пригласить?"},
        {"role": "caller", "text": "нас будет шестеро"},
        {"role": "assistant", "text": "Какое число и время вас интересует для бронирования?"},
        {"role": "caller", "text": "в субботу в восемь вечера"},
        {"role": "assistant", "text": "Уточняю: частное мероприятие на 6 гостей на 9 мая в 8 вечера на имя Анна. Всё верно?"},
        {"role": "caller", "text": "да, всё верно"},
        {"role": "assistant", "text": "Спасибо, Анна. Я записала ваше частное мероприятие на 6 гостей на 9 мая в 8 вечера. Наша команда скоро свяжется для подтверждения."},
    ]


def _transcript_olga() -> list[dict[str, str]]:
    return [
        {"role": "caller", "text": "Hi, I'd like a table for four tomorrow at 8 pm"},
        {"role": "assistant", "text": "Hi there, happy to help with that reservation. May I have your name, please?"},
        {"role": "caller", "text": "My name is Olga"},
        {"role": "assistant", "text": "Just to confirm: a reservation for 4 guests on May 9 at 8 PM under Olga. Is that correct?"},
        {"role": "caller", "text": "Yes, that's correct"},
        {"role": "assistant", "text": "Thank you, Olga. I have your reservation for 4 guests on May 9 at 8 PM noted — our team will confirm shortly."},
    ]


async def main() -> None:
    await init_db()
    now = datetime.now(timezone.utc)

    leads_spec = [
        ("Margaret", "private_event", 30, "2026-05-13T19:00-07:00", 18),
        ("David",    "private_event", 25, "2026-05-14T19:30-07:00", 30),
        ("Maria",    "private_event", 15, "2026-05-08T19:00-07:00", 75),
        ("Anna",     "private_event", 6,  "2026-05-09T20:00-07:00", 105),
        ("Olga",     "reservation",   4,  "2026-05-08T20:00-07:00", 140),
        ("Sophia",   "reservation",   6,  "2026-05-09T21:00-07:00", 175),
        ("Diego",    "reservation",   2,  "2026-05-09T20:00-07:00", 210),
        ("Hannah",   "reservation",   2,  "2026-05-08T20:00-07:00", 240),
        ("Lucas",    "reservation",   3,  "2026-05-08T19:00-07:00", 275),
        ("Daniel",   "takeout",       None, None,                   310),
    ]
    calls_spec = leads_spec + [
        # FAQ-only calls (no booking)
        (None, "general", None, None, 90),
        (None, "general", None, None, 120),
        (None, "general", None, None, 200),
        (None, "general", None, None, 260),
        (None, "general", None, None, 320),
    ]

    async with session_scope() as db:
        # Wipe demo data so re-runs are clean.
        from sqlalchemy import delete
        await db.execute(delete(Lead))
        await db.execute(delete(CallSession))

        for name, intent, party, dt, mins_ago in calls_spec:
            sid = _sid()
            transcript: list[dict[str, str]] = []
            if name == "Anna":
                transcript = _transcript_anna()
            elif name == "Olga":
                transcript = _transcript_olga()
            elif name is None:
                transcript = [
                    {"role": "caller", "text": "Where can I park nearby?"},
                    {"role": "assistant", "text": "We offer valet parking right at the entrance for seventeen dollars. Street parking and city lots are also available nearby on Canon Drive and Brighton Way."},
                ]

            status = "qualified" if name else "in_progress"
            call = CallSession(
                call_sid=sid,
                caller_phone=_phone(),
                intent=intent,
                guest_name=name,
                party_size=party,
                reservation_datetime=dt,
                status=status,
                turn_count=len(transcript) // 2 or 1,
                transcript=transcript,
                created_at=now - timedelta(minutes=mins_ago),
                updated_at=now - timedelta(minutes=mins_ago - 1),
            )
            db.add(call)
            await db.flush()

            if name:
                summary = f"{intent} for {party or '—'} guests at {dt or '—'} under {name}"
                lead = Lead(
                    call_sid=sid,
                    caller_phone=call.caller_phone,
                    intent=intent,
                    guest_name=name,
                    party_size=party,
                    reservation_datetime=dt,
                    qualification_label=_label_for(intent, party),
                    summary=summary,
                    created_at=now - timedelta(minutes=mins_ago - 1),
                )
                db.add(lead)

    print(f"✅ seeded {len(calls_spec)} calls + {len(leads_spec)} leads")


if __name__ == "__main__":
    asyncio.run(main())
