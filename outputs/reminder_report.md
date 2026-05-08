# Reminder Confirmation Assistant Proof Report

- scanned: `6`
- safety: `sample-first / draft-only / no-message-send / confirmation-required`
- confirmation queue: `2`
- draft notes: `2`

## Reviewer Highlights

- Reminder candidates are triaged before any outbound communication.
- Draft notes are not sent and are not send-ready by default.
- Action-worthy reminders are represented as confirmation queue entries.
- The report is generated from synthetic fixtures, not a live inbox or calendar.

## Items

### Project status follow-up
- channel: `email` / due_in_hours: `2`
- category: `needs_confirmation` / severity: `review`
- reason: outbound reminder requires human confirmation
- recommended_action: `review_draft_before_send`
- note: Confirm wording before sending a status follow-up.

### Draft review reminder
- channel: `chat` / due_in_hours: `8`
- category: `send_candidate` / severity: `medium`
- reason: due_in_hours=8 / importance=4 is reminder-worthy
- recommended_action: `prepare_draft_for_review`
- note: Useful reminder candidate, but still draft-only.

### Missing requirement clarification
- channel: `email` / due_in_hours: `4`
- category: `needs_context` / severity: `review`
- reason: missing context before a reminder can be reviewed
- recommended_action: `collect_context_before_reminder`
- note: Need the missing requirement before any reminder.

### Optional reading nudge
- channel: `none` / due_in_hours: `72`
- category: `needs_context` / severity: `review`
- reason: missing recipient before a reminder can be reviewed
- recommended_action: `collect_context_before_reminder`
- note: Low value and no recipient.

### Completed invoice check
- channel: `email` / due_in_hours: `1`
- category: `skip` / severity: `none`
- reason: candidate is already handled
- recommended_action: `do_not_send_reminder`
- note: Already handled; do not remind.

### Weekly planning prompt
- channel: `calendar_note` / due_in_hours: `24`
- category: `hold` / severity: `low`
- reason: not urgent enough for immediate reminder
- recommended_action: `hold_until_closer_to_due_time`
- note: Hold until the planning window is closer.

## Confirmation Queue

- `confirm-rem-001` Project status follow-up -> `review_draft_before_send`
- `confirm-rem-002` Draft review reminder -> `prepare_draft_for_review`

## Draft Notes

### reminder `rem-001`
- draft_only: `True`
- title: Draft reminder: Project status follow-up

Draft-only reminder note. Review before any outbound communication.

Reason: outbound reminder requires human confirmation
Suggested channel: email
Context note: Confirm wording before sending a status follow-up.

### reminder `rem-002`
- draft_only: `True`
- title: Draft reminder: Draft review reminder

Draft-only reminder note. Review before any outbound communication.

Reason: due_in_hours=8 / importance=4 is reminder-worthy
Suggested channel: chat
Context note: Useful reminder candidate, but still draft-only.
