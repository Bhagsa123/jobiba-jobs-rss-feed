// Read a Jobiba RSS feed with Node.js 18+ and no packages.
//   node read-feed.mjs nurse
//   node read-feed.mjs latest
// (For anything bigger, an RSS library such as rss-parser reads the same feed.)
// Read each feed at most once an hour. Guide: https://jobiba.com/developers/jobs-api#rss

const word = process.argv[2] ?? "latest";
const res = await fetch(`https://jobiba.com/rss/jobs/${encodeURIComponent(word)}`, {
  headers: { "User-Agent": "my-feed-reader/1.0 (+https://example.com)" },
});
if (!res.ok) throw new Error(`HTTP ${res.status}`);
const xml = await res.text();

const decode = (text) =>
  text
    .replace(/<!\[CDATA\[([\s\S]*?)\]\]>/g, "$1")
    .replace(/&lt;/g, "<")
    .replace(/&gt;/g, ">")
    .replace(/&quot;/g, '"')
    .replace(/&amp;/g, "&")
    .trim();
const field = (item, tag) => {
  const match = new RegExp(`<${tag}[^>]*>([\\s\\S]*?)</${tag}>`).exec(item);
  return match ? decode(match[1]) : null;
};

const items = xml.split("<item>").slice(1).map((chunk) => chunk.split("</item>")[0]);
for (const item of items) {
  console.log(`- ${field(item, "title")}`);
  console.log(`  ${field(item, "link")}`);
}
console.log(`${items.length} jobs. Source: Jobiba.com`);
