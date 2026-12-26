# Uptime Checker

## Architecture

[![uptime-checker architecture diagram](https://gitdiagram.com/mohamed-ashfak/uptime-checker/diagram.png)](https://gitdiagram.com/mohamed-ashfak/uptime-checker)

Python script that checks if websites are up or down and saves
result in `status.txt` with date and time.

I made this because monitoring is main DevOps work. Before learning
big tools like Prometheus, I wanted to understand basic idea myself.

Personal learning project, simple version.

## How to run

Edit `config.json` and add your websites:

```json
{
  "urls": ["https://example.com", "https://github.com/mohamed-ashfak"]
}
```

Then run:

```bash
python3 uptime_checker.py
cat status.txt
```

Example output:

```
2026-12-23 10:15:00  UP (200)               https://example.com
```

If any site is down, script exit code is 1. That is useful in
cron or CI, they can detect failure.

## Tests

```bash
python3 -m unittest discover tests -v
```

Tests use mock, so no internet needed for testing.

## What I learned

- `urllib.request` to call a website from Python
- HTTP status codes: 200 ok, 404 not found, 500 server error
- Timeout is important, otherwise script will hang long time
- Exit codes (0 success, 1 failure) - how Linux tools talk to each other

## Limitations

It checks one time only, no alert message. Next I want to run it
every 5 minutes with cron and learn how alerting works.
