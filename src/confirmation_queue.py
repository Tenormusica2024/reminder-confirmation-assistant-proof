from __future__ import annotations

from typing import Any


def build_confirmation_item(candidate: dict[str, Any], classification: dict[str, Any], draft: dict[str, Any] | None = None) -> dict[str, Any]:
    return {
        "id": f"confirm-{candidate.get('id')}",
        "title": candidate.get("title"),
        "reminder_id": candidate.get("id"),
        "channel": candidate.get("channel"),
        "recommended_action": classification.get("recommended_action"),
        "reason": classification.get("reason"),
        "draft_title": None if draft is None else draft.get("title"),
        "side_effect_status": "not_executed",
        "requires_human_review": True,
    }
