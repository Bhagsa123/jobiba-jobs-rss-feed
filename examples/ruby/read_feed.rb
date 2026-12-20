# Read a Jobiba RSS feed with Ruby (net/http and REXML).
#   ruby read_feed.rb nurse
# Read each feed at most once an hour. Guide: https://jobiba.com/developers/jobs-api#rss
require "net/http"
require "rexml/document"

word = ARGV[0] || "latest"
uri = URI("https://jobiba.com/rss/jobs/#{word}")
request = Net::HTTP::Get.new(uri, "User-Agent" => "my-feed-reader/1.0 (+https://example.com)")
answer = Net::HTTP.start(uri.host, uri.port, use_ssl: true, read_timeout: 20) { |http| http.request(request) }
abort("HTTP #{answer.code}") unless answer.is_a?(Net::HTTPSuccess)

doc = REXML::Document.new(answer.body)
doc.elements.each("rss/channel/item") do |item|
  puts "- #{item.elements['title'].text}"
  puts "  #{item.elements['link'].text}"
end
puts "Source: Jobiba.com"
