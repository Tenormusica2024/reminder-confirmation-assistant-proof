from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from action_note import build_action_note
from confirmation_queue import build_confirmation_item


def load_json(path: str | Path) -> Any:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _number(value: Any, default: int = 0) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def _bool(value: Any) -> bool:
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        return value.strip().lower() in {"1", "true", "yes", "y", "on"}
    return bool(value)


def classify_reminder(candidate: dict[str, Any], rules: dict[str, Any]) -> dict[str, Any]:
    due_in_hours = _number(candidate.get("due_in_hours"), 999)
    importance = _number(candidate.get("importance"))
    context_ready = _bool(candidate.get("context_ready"))
    recipient_known = _bool(candidate.get("recipient_known"))
    already_done = _bool(candidate.get("already_done"))
    requires_confirmation = _bool(candidate.get("requires_confirmation"))

    if already_done:
        return {
            "category": "skip",
            "severity": "none",
            "reason": "candidate is already handled",
            "recommended_action": "do_not_send_reminder",
            "draft_note_candidate": False,
            "requires_external_action": False,
        }

    if not context_ready or not recipient_known:
        missing = "context" if not context_ready else "recipient"
        return {
            "category": "needs_context",
            "severity": "review",
            "reason": f"missing {missing} before a reminder can be reviewed",
            "recommended_action": "collect_context_before_reminder",
            "draft_note_candidate": False,
            "requires_external_action": False,
        }

    if requires_confirmation:
        return {
            "category": "needs_confirmation",
            "severity": "review",
            "reason": "outbound reminder requires human confirmation",
            "recommended_action": "review_draft_before_send",
            "draft_note_candidate": True,
            "requires_external_action": True,
        }

    if due_in_hours <= _number(rules.get("urgent_due_hours"), 6) or importance >= _number(rules.get("send_importance_threshold"), 4):
        return {
            "category": "send_candidate",
            "severity": "medium",
            "reason": f"due_in_hours={due_in_hours} / importance={importance} is reminder-worthy",
            "recommended_action": "prepare_draft_for_review",
            "draft_note_candidate": True,
            "requires_external_action": True,
        }

    if due_in_hours <= _number(rules.get("hold_due_hours"), 48):
        return {
            "category": "hold",
            "severity": "low",
            "reason": "not urgent enough for immediate reminder",
            "recommended_action": "hold_until_closer_to_due_time",
            "draft_note_candidate": False,
            "requires_external_action": False,
        }

    return {
        "category": "skip",
        "severity": "none",
        "reason": "low priority or too far from due time",
        "recommended_action": "skip_for_now",
        "draft_note_candidate": False,
        "requires_external_action": False,
    }


def build_report(candidates: list[dict[str, Any]], rules: dict[str, Any]) -> dict[str, Any]:
    rows: list[dict[str, Any]] = []
    queue: list[dict[str, Any]] = []
    drafts: list[dict[str, Any]] = []

    for candidate in candidates:
        classification = classify_reminder(candidate, rules)
        draft = build_action_note(candidate, classification) if classification.get("draft_note_candidate") else None
        rows.append({
            "reminder": {
                "id": candidate.get("id"),
                "title": candidate.get("title"),
                "channel": candidate.get("channel"),
                "due_in_hours": candidate.get("due_in_hours"),
            },
            "classification": classification,
            "note": candidate.get("note"),
        })
        if draft is not None:
            drafts.append(draft)
        if classification.get("requires_external_action"):
            queue.append(build_confirmation_item(candidate, classification, draft))

    counts: dict[str, int] = {}
    for row in rows:
        cat = row["classification"]["category"]
        counts[cat] = counts.get(cat, 0) + 1

    return {
        "summary": {
            "candidates_scanned": len(candidates),
            "counts": counts,
            "confirmation_queue_count": len(queue),
            "draft_note_count": len(drafts),
            "safety": rules.get("safety", "sample-first / draft-only / no-message-send"),
        },
        "items": rows,
        "draft_notes": drafts,
        "confirmation_queue": queue,
    }


def render_markdown(report: dict[str, Any]) -> str:
    lines = [
        "# Reminder Confirmation Assistant Proof Report",
        "",
        f"- scanned: `{report['summary']['candidates_scanned']}`",
        f"- safety: `{report['summary']['safety']}`",
        f"- confirmation queue: `{report['summary']['confirmation_queue_count']}`",
        f"- draft notes: `{report['summary']['draft_note_count']}`",
        "",
        "## Reviewer Highlights",
        "",
        "- Reminder candidates are triaged before any outbound communication.",
        "- Draft notes are not sent and are not send-ready by default.",
        "- Action-worthy reminders are represented as confirmation queue entries.",
        "- The report is generated from synthetic fixtures, not a live inbox or calendar.",
        "",
        "## Items",
        "",
    ]
    for row in report["items"]:
        reminder = row["reminder"]
        cls = row["classification"]
        lines.extend([
            f"### {reminder.get('title')}",
            f"- channel: `{reminder.get('channel')}` / due_in_hours: `{reminder.get('due_in_hours')}`",
            f"- category: `{cls.get('category')}` / severity: `{cls.get('severity')}`",
            f"- reason: {cls.get('reason')}",
            f"- recommended_action: `{cls.get('recommended_action')}`",
            f"- note: {row.get('note')}",
            "",
        ])

    lines.extend(["## Confirmation Queue", ""])
    for item in report["confirmation_queue"]:
        lines.append(f"- `{item['id']}` {item['title']} -> `{item['recommended_action']}`")
    if not report["confirmation_queue"]:
        lines.append("- none")

    lines.extend(["", "## Draft Notes", ""])
    for draft in report["draft_notes"]:
        lines.extend([
            f"### reminder `{draft['reminder_id']}`",
            f"- draft_only: `{draft['draft_only']}`",
            f"- title: {draft['title']}",
            "",
            draft["body"],
            "",
        ])
    if not report["draft_notes"]:
        lines.append("- none")

    return "\n".join(lines).rstrip() + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Sample-first reminder confirmation assistant proof")
    parser.add_argument("--candidates", required=True)
    parser.add_argument("--rules", required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument("--json-out", required=True)
    args = parser.parse_args(argv)

    report = build_report(load_json(args.candidates), load_json(args.rules))
    out = Path(args.out)
    json_out = Path(args.json_out)
    out.parent.mkdir(parents=True, exist_ok=True)
    json_out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render_markdown(report), encoding="utf-8", newline="\n")
    json_out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"wrote {out}")
    print(f"wrote {json_out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
