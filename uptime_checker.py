#!/usr/bin/env python3
"""Check if websites are up. Writes result to a status file.

Simple version I made for learning. Uses only Python standard
library, no pip install needed.
"""
import json
import sys
import urllib.request
import urllib.error
from datetime import datetime

def check_url(url, timeout=5):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "uptime-checker/1.0"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception:
        return None  # site down / no connection

def load_config(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def main(config_path="config.json", status_path="status.txt"):
    config = load_config(config_path)
    lines = []
    all_ok = True
    for url in config.get("urls", []):
        code = check_url(url)
        ok = code is not None and code < 400
        all_ok = all_ok and ok
        status = f"UP ({code})" if ok else f"DOWN ({code if code else 'no response'})"
        lines.append(f"{datetime.now():%Y-%m-%d %H:%M:%S}  {status:<22} {url}")
        print(lines[-1])
    with open(status_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return 0 if all_ok else 1

if __name__ == "__main__":
    cfg = sys.argv[1] if len(sys.argv) > 1 else "config.json"
    sys.exit(main(cfg))
