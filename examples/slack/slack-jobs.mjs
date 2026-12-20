// Post new Jobiba jobs from an RSS feed to a Slack channel (an incoming webhook). Node.js 18+, no packages.
// 1. In Slack: create an app → Incoming Webhooks → add one to your channel → copy its URL.
// 2. Run it once an hour: it posts only jobs it has not posted before.
//   SLACK_WEBHOOK_URL=https://hooks.slack.com/services/... JOBIBA_WORD=data-analyst node slack-jobs.mjs
// Guide: https://jobiba.com/developers/jobs-api#rss-bots
import { existsSync, readFileSync, writeFileSync } from "node:fs";

const word = process.env.JOBIBA_WORD ?? "latest";
const webhook = process.env.SLACK_WEBHOOK_URL;
if (!webhook) throw new Error("Set SLACK_WEBHOOK_URL");
const seenFile = process.env.SEEN_FILE ?? `slack-posted-${word}.json`;
const maxPosts = Number(process.env.MAX_POSTS ?? 10);

const res = await fetch(`https://jobiba.com/rss/jobs/${encodeURIComponent(word)}`, { headers: { "User-Agent": "slack-jobs/1.0" } });
if (!res.ok) throw new Error(`HTTP ${res.status}`);
const xml = await res.text();
const decode = (text) =>
  text.replace(/<!\[CDATA\[([\s\S]*?)\]\]>/g, "$1").replace(/&lt;/g, "<").replace(/&gt;/g, ">").replace(/&quot;/g, '"').replace(/&amp;/g, "&").trim();
const field = (item, tag) => {
  const match = new RegExp(`<${tag}[^>]*>([\\s\\S]*?)</${tag}>`).exec(item);
  return match ? decode(match[1]) : "";
};
const items = xml.split("<item>").slice(1).map((chunk) => chunk.split("</item>")[0]).reverse(); // oldest first

const seen = new Set(existsSync(seenFile) ? JSON.parse(readFileSync(seenFile, "utf8")) : []);
const firstRun = seen.size === 0;
let posted = 0;
for (const item of items) {
  const guid = field(item, "guid");
  if (!guid || seen.has(guid)) continue;
  seen.add(guid);
  if (firstRun || posted >= maxPosts) continue; // the first run only remembers today's jobs
  const text = `*<${field(item, "link")}|${field(item, "title").replace(/[<>|]/g, "")}>*\nSource: Jobiba.com`;
  await fetch(webhook, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ text }) });
  posted += 1;
  await new Promise((resolve) => setTimeout(resolve, 1500));
}
writeFileSync(seenFile, JSON.stringify([...seen].slice(-2000)));
console.log(`Posted ${posted} new jobs${firstRun ? " (first run: remembered the current jobs)" : ""}`);
