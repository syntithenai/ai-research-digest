# AI Research Daily Digest

Automated daily email (~2000 words, technical) summarising the latest AI & computing research, with emphasis on **model releases** and **agentic research**. Delivered to syntithenai@gmail.com at **07:00 Australia/Sydney** via a DSH scheduled task (`AI research digest — daily 7am`).

## Layout
- `SOURCES.md` — curated source catalogue + the discovery/scoring strategy the agent follows each morning.
- `digests/YYYY-MM-DD.md` — one digest per day (also the email body; used for cross-day dedup).
- `scripts/send_email.py` — markdown → multipart (text + HTML) email via Gmail SMTP; credentials read from the project `.env` (git-ignored; see `.env.example`), falling back to `~/projects/ai-art/.env`.

## Manual run
```bash
python3 scripts/send_email.py digests/2026-11-27.md            # send an existing digest
python3 scripts/send_email.py digests/2026-11-27.md --subject "Custom subject" --to someone@example.com
```

## Automation
DSH schedule `schedule-53a4f010-7a21-422e-9ebb-a48a519118f4`: daily 07:00 Australia/Sydney, fresh session in this workspace; prompt = collect → verify → write ~2000-word digest → save to `digests/` → email. Edit via the DSH scheduler (schedule_edit) or ask the agent in a session here.
