# Jobiba Jobs RSS feed: free RSS job feeds by keyword

[![RSS 2.0](https://img.shields.io/badge/RSS-2.0-f97316)](https://jobiba.com/rss/jobs/latest)
[![Free](https://img.shields.io/badge/price-free-059669)](https://jobiba.com/developers/jobs-api#rss)
[![No key](https://img.shields.io/badge/auth-none-0f172a)](https://jobiba.com/developers/jobs-api#rss)
[![Jobs API](https://img.shields.io/badge/JSON-jobs%20API-0f172a)](https://github.com/Bhagsa123/jobiba-jobs-api)

The newest jobs on [Jobiba](https://jobiba.com) as RSS 2.0, for **any word**: a job title, a skill or a place. Add a feed
to a feed reader, a Telegram, Discord or Slack bot, a WhatsApp channel tool or a newsletter, and every new job arrives by
itself. No key, no sign-up.

```text
https://jobiba.com/rss/jobs/latest          the newest jobs, any word
https://jobiba.com/rss/jobs/remote          the newest remote jobs
https://jobiba.com/rss/jobs/nurse           jobs with "nurse" in the title or place
https://jobiba.com/rss/jobs/mumbai          jobs in Mumbai
https://jobiba.com/rss/jobs/data-analyst    two words: "data analyst"
```

- Guide: **https://jobiba.com/developers/jobs-api#rss**
- Search and filter as JSON instead: **[jobiba-jobs-api](https://github.com/Bhagsa123/jobiba-jobs-api)**
- A sample of a feed: [`sample-feed.xml`](./sample-feed.xml)

## Contents

- [Feed addresses](#feed-addresses)
- [What a feed holds](#what-a-feed-holds)
- [Example item](#example-item)
- [Use it in a feed reader](#use-it-in-a-feed-reader)
- [Post jobs to Telegram, Discord, Slack or WhatsApp](#post-jobs-to-telegram-discord-slack-or-whatsapp)
- [A weekly jobs email](#a-weekly-jobs-email)
- [Code examples](#code-examples)
- [How often to read](#how-often-to-read)
- [RSS, JSON API or job feeds?](#rss-json-api-or-job-feeds)
- [Rules of use](#rules-of-use)
- [FAQ](#faq)
- [License](#license)

## Feed addresses

`https://jobiba.com/rss/jobs/{word}`

| `{word}` | The feed holds |
|---|---|
| `latest` | The newest 200 jobs on Jobiba, any word. |
| `remote` | The newest 200 remote jobs. |
| a job word: `nurse`, `driver`, `accountant`, `react` | The newest 200 jobs with that word in the title or place. |
| a place: `dubai`, `pune`, `london`, `india` | The newest 200 jobs in that place. |
| two or more words: `data-analyst`, `civil-engineer` | A hyphen stands for a space. |

A word is lower-case letters, digits and hyphens, at most 60 characters. Anything else answers 404.

## What a feed holds

RSS 2.0 (`application/rss+xml`), newest first, up to 200 items. The channel has a `title`, a `link` to the matching
search on Jobiba, a `lastBuildDate`, `ttl` and an `atom:link` to itself. Each `item` is one open job:

| Element | What it holds |
|---|---|
| `title` | The job title, the company and the place: `Staff Nurse at Example Clinic — Dubai, United Arab Emirates`. |
| `link` | The job's page on Jobiba. Send people here, unchanged. |
| `guid` | The same address (`isPermaLink="true"`). Keep one copy of each job by its guid. |
| `pubDate` | When the job came to Jobiba. |
| `description` | The ad as plain text, cut at a word. |
| `dc:creator` | The company. |
| `category domain="location"` | The place, as the job page prints it. |
| `category domain="employment_type"` | Full time, Part time, Contract, Internship, Freelance or Temporary, when stated. |
| `category domain="work_mode"` | Remote or Hybrid, when stated. |
| `category domain="department"` | The department the employer names (Nursing, Engineering…), when known. |

A category is left out when the job does not state it. A job that closes leaves the feed.

## Example item

```xml
<item>
  <title>Staff Nurse at Example Clinic — Dubai, United Arab Emirates</title>
  <link>https://jobiba.com/job/staff-nurse-example-clinic-6f1c2b8e</link>
  <guid isPermaLink="true">https://jobiba.com/job/staff-nurse-example-clinic-6f1c2b8e</guid>
  <pubDate>Sun, 20 Dec 2026 08:15:00 GMT</pubDate>
  <description><![CDATA[Example Clinic is looking for a registered Staff Nurse …]]></description>
  <dc:creator>Example Clinic</dc:creator>
  <category domain="location">Dubai, United Arab Emirates</category>
  <category domain="employment_type">Full time</category>
  <category domain="department">Nursing</category>
</item>
```

(The job and its employer are made up. A whole sample: [`sample-feed.xml`](./sample-feed.xml).)

## Use it in a feed reader

Paste a feed address into Feedly, Inoreader, NewsBlur, NetNewsWire, Reeder, Thunderbird or any other reader. One feed
per word: `https://jobiba.com/rss/jobs/nurse`, `https://jobiba.com/rss/jobs/remote`.

## Post jobs to Telegram, Discord, Slack or WhatsApp

| Where | How | Example |
|---|---|---|
| Telegram channel or group | A bot posts each new job with its link | [`examples/telegram/telegram_jobs_bot.py`](./examples/telegram/telegram_jobs_bot.py) |
| Discord channel | A channel webhook, one card per job | [`examples/discord/discord_jobs_webhook.py`](./examples/discord/discord_jobs_webhook.py) |
| Slack channel | An incoming webhook | [`examples/slack/slack-jobs.mjs`](./examples/slack/slack-jobs.mjs) |
| WhatsApp channel, LinkedIn page, X | A no-code tool (Zapier, Make, n8n, IFTTT) with an "RSS new item" trigger | No code: trigger "New item in feed", action "Send message" |

Each script posts only jobs it has not posted before (it remembers the guids), never floods a channel on its first run,
and ends each post with "Source: Jobiba.com". Run it once an hour with cron or any scheduler.

## A weekly jobs email

Most newsletter tools (Mailchimp, MailerLite, Brevo, Substack and others) have an "RSS to email" campaign: give it a feed
address and it sends the week's new jobs by itself.

## Code examples

| Language | File | What it does |
|---|---|---|
| Shell | [`examples/shell/read.sh`](./examples/shell/read.sh) | curl + awk: titles and links |
| Python | [`examples/python/read_feed.py`](./examples/python/read_feed.py) | Standard library: every field of each item |
| Node.js | [`examples/node/read-feed.mjs`](./examples/node/read-feed.mjs) | No packages |
| PHP | [`examples/php/read-feed.php`](./examples/php/read-feed.php) | SimpleXML, with an hour's cache |
| Ruby | [`examples/ruby/read_feed.rb`](./examples/ruby/read_feed.rb) | net/http + REXML |
| Telegram | [`examples/telegram/telegram_jobs_bot.py`](./examples/telegram/telegram_jobs_bot.py) | New jobs to a channel |
| Discord | [`examples/discord/discord_jobs_webhook.py`](./examples/discord/discord_jobs_webhook.py) | New jobs to a channel |
| Slack | [`examples/slack/slack-jobs.mjs`](./examples/slack/slack-jobs.mjs) | New jobs to a channel |

```python
import urllib.request, xml.etree.ElementTree as ET
xml = urllib.request.urlopen("https://jobiba.com/rss/jobs/nurse", timeout=20).read()
for item in ET.fromstring(xml).iter("item"):
    print(item.findtext("title"), item.findtext("link"))
```

## How often to read

**At most once an hour per feed.** Each read builds the feed fresh, so reading more often brings the same jobs. A reader
that Jobiba has not approved can read each feed's first page 100 times a day from one address; past that the answer is
429. Say who you are in your User-Agent (`my-site/1.0 (+https://example.com)`).

## RSS, JSON API or job feeds?

| | RSS feeds | [Jobs API](https://github.com/Bhagsa123/jobiba-jobs-api) | [Job feeds](https://jobiba.com/job-feeds) |
|---|---|---|---|
| Format | RSS 2.0 | JSON | XML and JSON |
| Holds | The newest 200 jobs for one word | Every open job, searched | Every open job, by country |
| Filters | One word or place | Words, place, job type, work mode, date | Country |
| Key | None | None to start, free key for more | For approved job sites |
| Best for | Readers, bots, channels, newsletters | Job boards, apps, widgets | Job aggregators |

## Rules of use

The RSS feeds are free for sites, channels, newsletters and apps that list the jobs for job seekers and send each click
to Jobiba. The same rules as Jobiba's [job feeds](https://jobiba.com/job-feeds#use):

| Rule | What to do |
|---|---|
| Credit the source | Show **"Source: Jobiba.com"** with a link to https://jobiba.com, or to the job's page on Jobiba, beside the jobs you post or list. |
| Not "partner" | Say "Source: Jobiba.com" with a link, rather than "partner": reading a feed does not make a site Jobiba's partner. |
| No sign-up before the link | The job link goes straight to Jobiba, unchanged: no sign-up, form or other step of your own in front of it. |
| How often to read | At most once an hour per feed. |
| Other uses need permission | Collecting the jobs to analyse them, make statistics or reports, feed another product or service, or sell or pass them on needs Jobiba's written permission: the [job data API](https://jobiba.com/job-feeds/api) or write to info@jobiba.com. |

## FAQ

**Is it free?** Yes, for listing jobs for job seekers with a link to Jobiba.

**How many jobs does a feed hold?** Up to 200, the newest that match.

**Can I combine words or filter by job type?** A feed takes one word or phrase. For filters (job type, work mode, date)
use the [JSON jobs API](https://github.com/Bhagsa123/jobiba-jobs-api).

**Is there a JSON or Atom version?** The jobs API answers JSON. The feeds are RSS 2.0; every reader reads them.

**Which countries?** Every country where Jobiba has jobs: use the place as the word, such as `india`, `dubai` or
`toronto`.

**How do I avoid posting a job twice?** Keep the guid of every item you posted and skip those you have (the bots in
`examples/` do).

## Support

- Guide: https://jobiba.com/developers/jobs-api
- Questions and fixes: [open an issue](../../issues) or write to info@jobiba.com

## License

The example code is under the [MIT license](./LICENSE). The jobs in the feeds are not: they follow the
[rules of use](#rules-of-use) and Jobiba's [terms](https://jobiba.com/terms). Job adverts are written by the employers.

---

[Jobiba](https://jobiba.com) · Jobs, salaries and careers worldwide ·
[Remote jobs feed](https://jobiba.com/rss/jobs/remote) · [Jobs in India](https://jobiba.com/in/jobs) ·
[Jobs in the UAE](https://jobiba.com/ae/jobs) · [Job feeds for job sites](https://jobiba.com/job-feeds)
