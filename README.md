# Reminder Confirmation Assistant Proof

A public-safe proof slice for an AI secretary that sorts sample reminder candidates without sending messages, notifications, or external updates.

## One-minute summary

This repository demonstrates a practical AI-secretary pattern:

```text
sample reminder candidates -> reminder triage -> draft-only action notes -> human confirmation queue
```

It is meant as a reusable proof for:

- follow-up reminder triage
- human-in-the-loop automation
- safe action boundaries before outbound communication
- deterministic Python implementation with synthetic fixtures and tests

## For reviewers

Review these first:

1. `outputs/reminder_report.md` — generated sample report
2. `src/reminder_confirmation.py` — classification logic without external side effects
3. `tests/` — safety and behavior checks
4. `docs/privacy-boundary.md` — what must not be published
5. `docs/showcase-copy.md` — how to describe this proof in public demo contexts

## What this proves

This proof shows that an AI secretary can help with reminder and follow-up management without directly contacting anyone. It can first:

- classify reminder candidates into send-candidate, hold, skip, needs-context, and needs-confirmation groups
- explain why each reminder is or is not ready
- create draft-only action notes where useful
- place outbound actions into a confirmation queue
- keep the default demo sample-first, deterministic, and public-safe

## Scope boundaries

This is not:

- a production reminder system
- a live email, chat, SMS, or calendar integration
- an autonomous message sender
- a hosted SaaS demo

It is a focused proof of the reminder triage and confirmation pattern.

## Quick demo

From this proof directory:

```powershell
python -X utf8 run_demo.py
```

Run tests:

```powershell
python -m pytest tests -q
python scripts/check_public_boundary.py
```

## Safety model

The default mode is:

- no external APIs
- no email sending
- no chat or SMS sending
- no calendar updates
- no automatic action execution
- no OAuth requirement for the demo

Action-worthy reminder candidates are represented as confirmation queue entries for human review.

## Public/private boundary

This repository uses synthetic fixtures only. It should not contain real contact details, message history, calendar entries, customer details, local absolute paths, tokens, secrets, credentials, or private knowledge-base outputs.

See:

- `docs/privacy-boundary.md`
- `docs/public-export-checklist.md`
- `docs/showcase-copy.md`
