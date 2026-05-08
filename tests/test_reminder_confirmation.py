from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from reminder_confirmation import build_report, classify_reminder, load_json  # noqa: E402


def rules():
    return load_json(ROOT / "samples" / "reminder_rules.json")


def test_classifies_already_done_as_skip_first():
    candidate = {
        "id": "x",
        "title": "Already handled",
        "due_in_hours": 1,
        "importance": 5,
        "context_ready": True,
        "recipient_known": True,
        "already_done": True,
        "requires_confirmation": True,
    }

    result = classify_reminder(candidate, rules())

    assert result["category"] == "skip"
    assert result["requires_external_action"] is False


def test_classifies_expected_categories():
    candidates = load_json(ROOT / "samples" / "reminder_candidates.json")
    report = build_report(candidates, rules())
    categories = {row["classification"]["category"] for row in report["items"]}

    assert {"needs_confirmation", "send_candidate", "needs_context", "skip", "hold"}.issubset(categories)
    assert report["summary"]["confirmation_queue_count"] == 2
    assert report["summary"]["draft_note_count"] == 2


def test_confirmation_queue_has_no_executed_side_effects():
    report = build_report(load_json(ROOT / "samples" / "reminder_candidates.json"), rules())

    assert report["confirmation_queue"]
    assert all(item["side_effect_status"] == "not_executed" for item in report["confirmation_queue"])
    assert all(item["requires_human_review"] is True for item in report["confirmation_queue"])
