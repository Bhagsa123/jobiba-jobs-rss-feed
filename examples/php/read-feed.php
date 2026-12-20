<?php
// Show a Jobiba RSS feed on any PHP page (SimpleXML, built in).
// Keep the file an hour before you read it again (the rules of use).
// Guide: https://jobiba.com/developers/jobs-api#rss

$word = 'nurse';
$cache = sys_get_temp_dir() . "/jobiba-rss-$word.xml";
if (!is_file($cache) || filemtime($cache) < time() - 3600) {
    $context = stream_context_create(['http' => ['timeout' => 15, 'header' => "User-Agent: my-site/1.0 (+https://example.com)\r\n"]]);
    $body = @file_get_contents("https://jobiba.com/rss/jobs/$word", false, $context);
    if ($body !== false) {
        file_put_contents($cache, $body);
    }
}
$feed = is_file($cache) ? @simplexml_load_file($cache) : false;
if (!$feed) {
    echo "<p>Jobs could not be loaded just now.</p>";
    return;
}
echo "<ul>\n";
foreach ($feed->channel->item as $item) {
    printf("  <li><a href=\"%s\">%s</a></li>\n", htmlspecialchars((string) $item->link), htmlspecialchars((string) $item->title));
}
echo "</ul>\n<p>Source: <a href=\"https://jobiba.com\">Jobiba.com</a></p>\n";
