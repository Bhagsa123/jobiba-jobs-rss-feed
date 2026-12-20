"""Read a Jobiba RSS feed with Python's standard library.

    python read_feed.py nurse
    python read_feed.py latest

Read each feed at most once an hour. Guide: https://jobiba.com/developers/jobs-api#rss
"""
import sys
import urllib.request
import xml.etree.ElementTree as ET

DC = "{http://purl.org/dc/elements/1.1/}"


def read(word="latest"):
    request = urllib.request.Request(
        f"https://jobiba.com/rss/jobs/{word}",
        headers={"User-Agent": "my-feed-reader/1.0 (+https://example.com)"},
    )
    with urllib.request.urlopen(request, timeout=20) as answer:
        root = ET.fromstring(answer.read())
    for item in root.iter("item"):
        categories = {c.get("domain"): c.text for c in item.findall("category")}
        yield {
            "guid": item.findtext("guid"),  # one copy per guid
            "title": item.findtext("title"),
            "link": item.findtext("link"),
            "published": item.findtext("pubDate"),
            "company": item.findtext(f"{DC}creator"),
            "location": categories.get("location"),
            "type": categories.get("employment_type"),
            "summary": (item.findtext("description") or "").strip(),
        }


if __name__ == "__main__":
    for job in read(sys.argv[1] if len(sys.argv) > 1 else "latest"):
        print(f"- {job['title']}\n  {job['link']}")
    print("Source: Jobiba.com")
