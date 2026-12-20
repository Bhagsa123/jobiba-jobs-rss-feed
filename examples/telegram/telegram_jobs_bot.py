"""Post new Jobiba jobs from an RSS feed to a Telegram channel or group.

1. Make a bot with @BotFather and copy its token. Add the bot to your channel as an admin.
2. Set TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID (@yourchannel, or the group's numeric id).
3. Run it once an hour (cron, a scheduled task): it posts only jobs it has not posted before.

    TELEGRAM_BOT_TOKEN=... TELEGRAM_CHAT_ID=@yourchannel JOBIBA_WORD=nurse python telegram_jobs_bot.py

Python 3.8+, standard library only. Every post links to the job on Jobiba and says "Source: Jobiba.com".
Guide: https://jobiba.com/developers/jobs-api#rss-bots
"""
import html
import json
import os
import pathlib
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

WORD = os.environ.get("JOBIBA_WORD", "latest")
TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
CHAT = os.environ["TELEGRAM_CHAT_ID"]
SEEN_FILE = pathlib.Path(os.environ.get("SEEN_FILE", f"posted-{WORD}.json"))
MAX_POSTS = int(os.environ.get("MAX_POSTS", "10"))  # a run posts at most this many


def feed_items():
    request = urllib.request.Request(
        f"https://jobiba.com/rss/jobs/{WORD}", headers={"User-Agent": "telegram-jobs-bot/1.0"}
    )
    with urllib.request.urlopen(request, timeout=30) as answer:
        root = ET.fromstring(answer.read())
    return list(root.iter("item"))


def post(text):
    body = urllib.parse.urlencode(
        {"chat_id": CHAT, "text": text, "parse_mode": "HTML", "disable_web_page_preview": "true"}
    ).encode()
    urllib.request.urlopen(f"https://api.telegram.org/bot{TOKEN}/sendMessage", data=body, timeout=30).read()


def main():
    order = json.loads(SEEN_FILE.read_text()) if SEEN_FILE.exists() else []
    seen = set(order)
    first_run = not seen
    posted = 0
    for item in reversed(feed_items()):  # oldest first
        guid = item.findtext("guid")
        if not guid or guid in seen:
            continue
        seen.add(guid)
        order.append(guid)
        if first_run:
            continue  # the first run only remembers today's jobs, so the channel is not flooded
        if posted >= MAX_POSTS:
            continue
        place = next((c.text for c in item.findall("category") if c.get("domain") == "location"), "")
        title = html.escape(item.findtext("title") or "")
        link = html.escape(item.findtext("link") or "")
        post(f'<b>{title}</b>\n{html.escape(place)}\n<a href="{link}">View the job</a>\nSource: Jobiba.com')
        posted += 1
        time.sleep(3)
    SEEN_FILE.write_text(json.dumps(order[-2000:]))  # the newest 2,000 posted or skipped
    print(f"Posted {posted} new jobs" + (" (first run: remembered the current jobs)" if first_run else ""))


if __name__ == "__main__":
    main()
