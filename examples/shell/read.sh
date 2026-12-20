#!/usr/bin/env sh
# Read a Jobiba RSS feed with curl and print each job's title and link.
#   sh read.sh nurse
#   sh read.sh latest
# Read each feed at most once an hour. Guide: https://jobiba.com/developers/jobs-api#rss
set -eu
WORD="${1:-latest}"
curl -sS -A "my-feed-reader/1.0 (+https://example.com)" "https://jobiba.com/rss/jobs/$WORD" |
  tr -d '\r' |
  awk '/<item>/{item=1} item && /<title>/{gsub(/.*<title>|<\/title>.*/,""); title=$0}
       item && /<link>/{gsub(/.*<link>|<\/link>.*/,""); print title "\n  " $0; item=0}'
echo "Source: Jobiba.com"
