from __future__ import annotations

from typing import Any


def build_action_note(candidate: dict[str, Any], classification: dict[str, Any]) -> dict[str, Any]:
    title = f"Draft reminder: {candidate.get('title')}"
    body = (
        "Draft-only reminder note. Review before any outbound communication.\n\n"
        f"Reason: {classification.get('reason')}\n"
        f"Suggested channel: {candidate.get('channel')}\n"
        f"Context note: {candidate.get('note')}"
    )
    return {
        "reminder_id": candidate.get("id"),
        "draft_only": True,
        "title": title,
        "body": body,
    }
