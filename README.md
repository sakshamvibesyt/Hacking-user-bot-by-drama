# Video Hub (safe fixed version)

## Render setup
- Runtime: Python
- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app --bind 0.0.0.0:$PORT`

## Environment variables
- `BOT_TOKEN` — Telegram bot token from BotFather
- `WEBSITE_URL` — optional public URL of this website
- `BOT_USERNAME` — optional bot username (without @)

The web app exposes `/health`. The Telegram bot starts polling in a background thread when `BOT_TOKEN` is configured.

This version intentionally removes the OTP/code collection endpoint and login-code form. Never collect Telegram login codes, 2FA passwords, or reusable session strings from users.
