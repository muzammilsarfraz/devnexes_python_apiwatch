# Security Policy

## Secret Handling

- API keys must never be hardcoded.
- Secrets must be stored in environment variables.
- The `.env` file must never be committed.
- Logs must not contain API keys, tokens, or passwords.

## Repository Rules

- Commit only `.env.example`.
- Add `.env` to `.gitignore`.
- Never expose sensitive information in reports or screenshots.