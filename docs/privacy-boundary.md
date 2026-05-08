# Privacy Boundary

This repository is designed to be public-safe by default.

## Allowed

- Synthetic reminder candidates
- Generic reminder reasons and draft-only action notes
- Deterministic sample outputs
- Local-only Python logic
- Documentation about the no-send safety model

## Not allowed

- Real contact details
- Real email, chat, SMS, or calendar content
- Real customer, vendor, or employer data
- OAuth tokens, API keys, secrets, credentials, or refresh tokens
- Local absolute paths
- Private knowledge-base outputs
- Internal project names that are not meant for public demonstration

## Default behavior

The demo does not connect to email, chat, SMS, calendar, or any other external system. It reads sample JSON files and writes local report files only.

Any item that would require outbound communication is represented as a confirmation queue entry for human review.
