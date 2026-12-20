"""Post new Jobiba jobs from an RSS feed to a Discord channel through a webhook.

1. In Discord: Channel settings → Integrations → Webhooks → New webhook → copy its URL.
2. Run it once an hour: it posts only jobs it has not posted before.

    DISCORD_WEBHOOK_URL=https://discord.com/api/webhooks/... JOBIBA_WORD=remote python discord_jobs_webhook.py

Python 3.8+, standard library only. Guide: https://jobiba.com/developers/jobs-api#rss-bots
"""
import json
import os
import pathlib
import time
import urllib.request
import xml.etree.ElementTree as ET

WORD = os.environ.get("JOBIBA_WORD", "latest")
WEBHOOK = os.environ["DISCORD_WEBHOOK_URL"]
SEEN_FILE = pathlib.Path(os.environ.get("SEEN_FILE", f"discord-posted-{WORD}.json"))
MAX_POSTS = int(os.environ.get("MAX_POSTS", "10"))


def feed_items():
    request = urllib.request.Request(
        f"https://jobiba.com/rss/jobs/{WORD}", headers={"User-Agent": "discord-jobs-webhook/1.0"}
    )
    with urllib.request.urlopen(request, timeout=30) as answer:
        return list(ET.fromstring(answer.read()).iter("item"))


def post(item):
    place = next((c.text for c in item.findall("category") if c.get("domain") == "location"), None)
    embed = {
        "title": (item.findtext("title") or "")[:256],
        "url": item.findtext("link"),
        "description": (item.findtext("description") or "")[:300],
        "footer": {"text": "Source: Jobiba.com"},
    }
    if place:
        embed["fields"] = [{"name": "Where", "value": place[:1024], "inline": True}]
    data = json.dumps({"embeds": [embed]}).encode()
    request = urllib.request.Request(WEBHOOK, data=data, headers={"Content-Type": "application/json", "User-Agent": "discord-jobs-webhook/1.0"})
    urllib.request.urlopen(request, timeout=30).read()


def main():
    order = json.loads(SEEN_FILE.read_text()) if SEEN_FILE.exists() else []
    seen = set(order)
    first_run = not seen
    posted = 0
    for item in reversed(feed_items()):
        guid = item.findtext("guid")
        if not guid or guid in seen:
            continue
        seen.add(guid)
        order.append(guid)
        if first_run or posted >= MAX_POSTS:
            continue
        post(item)
        posted += 1
        time.sleep(2)
    SEEN_FILE.write_text(json.dumps(order[-2000:]))  # the newest 2,000 posted or skipped
    print(f"Posted {posted} new jobs" + (" (first run: remembered the current jobs)" if first_run else ""))


if __name__ == "__main__":
    main()
