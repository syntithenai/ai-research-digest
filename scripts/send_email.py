#!/usr/bin/env python3
"""Send a research digest (markdown file) by email via Gmail SMTP.

Usage:
    python3 scripts/send_email.py digests/2026-11-27.md [--subject "..."] [--to addr]

Credentials are read from the project .env (repo root), falling back to
~/projects/ai-art/.env:
    GMAIL_ADDRESS, GMAIL_APP_PASSWORD, GMAIL_DEFAULT_TO
"""
import argparse
import os
import re
import smtplib
import sys
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.utils import formatdate, make_msgid

_PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV_PATH = os.path.join(_PROJECT_ROOT, ".env")
if not os.path.exists(ENV_PATH):
    ENV_PATH = os.path.expanduser("~/projects/ai-art/.env")
SMTP_HOST, SMTP_PORT = "smtp.gmail.com", 587


def load_env(path: str) -> dict:
    env = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, _, v = line.partition("=")
            env[k.strip()] = v.strip().strip('"').strip("'")
    return env


def md_to_html(md_text: str) -> str:
    try:
        import markdown
        body = markdown.markdown(md_text, extensions=["tables", "fenced_code", "sane_lists"])
    except ImportError as e:  # pragma: no cover
        import html as h
        print(f"WARNING: markdown lib unavailable ({e}); sending escaped plain text", file=sys.stderr)
        body = "<pre>" + h.escape(md_text) + "</pre>"
    style = (
        "body{font-family:-apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif;"
        "max-width:860px;margin:0 auto;padding:16px;line-height:1.55;color:#1f2937;font-size:15px}"
        "h1{font-size:1.5em;border-bottom:2px solid #2563eb;padding-bottom:.3em}"
        "h2{font-size:1.2em;margin-top:1.4em;color:#1e40af}"
        "h3{font-size:1.05em;margin-top:1.2em}"
        "a{color:#2563eb;text-decoration:none} code{background:#f3f4f6;padding:1px 4px;border-radius:3px}"
        "pre{background:#f3f4f6;padding:10px;border-radius:6px;overflow-x:auto}"
        "table{border-collapse:collapse} td,th{border:1px solid #d1d5db;padding:4px 8px}"
        "blockquote{border-left:3px solid #93c5fd;margin-left:0;padding-left:12px;color:#374151}"
    )
    return f"<html><head><meta charset='utf-8'><style>{style}</style></head><body>{body}</body></html>"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("file", help="Markdown digest file to send")
    ap.add_argument("--subject", default=None)
    ap.add_argument("--to", default=None)
    args = ap.parse_args()

    with open(args.file, encoding="utf-8") as f:
        md_text = f.read()

    env = load_env(ENV_PATH)
    user = env.get("GMAIL_ADDRESS")
    password = env.get("GMAIL_APP_PASSWORD")
    to_addr = args.to or env.get("GMAIL_DEFAULT_TO") or user
    if not (user and password and to_addr):
        print("ERROR: missing GMAIL_ADDRESS / GMAIL_APP_PASSWORD / GMAIL_DEFAULT_TO in " + ENV_PATH, file=sys.stderr)
        return 1

    subject = args.subject
    if not subject:
        m = re.search(r"(\d{4}-\d{2}-\d{2})", os.path.basename(args.file))
        date = m.group(1) if m else "digest"
        subject = f"AI Research Digest — {date}"

    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = user
    msg["To"] = to_addr
    msg["Date"] = formatdate(localtime=True)
    msg["Message-ID"] = make_msgid()
    msg.attach(MIMEText(md_text, "plain", "utf-8"))
    msg.attach(MIMEText(md_to_html(md_text), "html", "utf-8"))

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=60) as s:
        s.starttls()
        s.login(user, password)
        s.sendmail(user, [to_addr], msg.as_string())
    print(f"Sent '{subject}' to {to_addr} ({len(md_text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
