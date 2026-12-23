import feedparser
import json
import re
import urllib.request
from calendar import timegm
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from html import unescape

from sources import LANGUAGES, SOURCES

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0 Safari/537.36"
)

STORIES_PER_FEED = 40


def clean_text(raw_text):
    """Removes web code like <p> and <b> from a description, leaving plain words."""
    text = re.sub(r"<[^>]+>", " ", raw_text or "")
    text = unescape(text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def find_image(story):
    """Looks in the places where news feeds usually hide their pictures."""
    if story.get("media_thumbnail"):
        url = story.media_thumbnail[0].get("url", "")
        if url:
            return url

    for item in story.get("media_content", []):
        url = item.get("url", "")
        if url and item.get("medium", "image") == "image":
            return url

    for link in list(story.get("enclosures", [])) + list(story.get("links", [])):
        if link.get("type", "").startswith("image"):
            url = link.get("href", "") or link.get("url", "")
            if url:
                return url

    match = re.search(r'<img[^>]+src="([^"]+)"', story.get("summary", ""))
    if match:
        return match.group(1)

    return ""


def find_image_on_page(article_url):
    """Visits the article page and reads its 'share picture' (og:image tag)."""
    if not article_url:
        return ""
    try:
        request = urllib.request.Request(article_url, headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(request, timeout=8) as response:
            page = response.read(300000).decode("utf-8", errors="ignore")
        patterns = [
            r'<meta[^>]+property=["\']og:image["\'][^>]+content=["\']([^"\']+)["\']',
            r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+property=["\']og:image["\']',
        ]
        for pattern in patterns:
            match = re.search(pattern, page, re.IGNORECASE)
            if match:
                return unescape(match.group(1))
    except Exception:
        pass
    return ""


def find_time(story):
    """Turns the publication time into a standard format."""
    parsed = story.get("published_parsed") or story.get("updated_parsed")
    if parsed:
        moment = datetime.fromtimestamp(timegm(parsed), tz=timezone.utc)
        return moment.isoformat()
    return ""


def download_feed(source):
    """Downloads one feed. Tries three times. Never crashes: a failure is reported instead."""
    outlet, topic, url = source
    problem = ""
    for attempt in range(3):
        try:
            request = urllib.request.Request(url, headers={
                "User-Agent": USER_AGENT,
                "Accept": "application/rss+xml, application/xml, text/xml, */*",
                "Accept-Language": "en-US,en;q=0.9",
            })
            with urllib.request.urlopen(request, timeout=25) as response:
                data = response.read()
            feed = feedparser.parse(data)
            return source, feed.entries[:STORIES_PER_FEED], ""
        except Exception as error:
            problem = str(error)
    return source, [], problem


def add_image_from_page(story):
    story["image"] = find_image_on_page(story["link"])


# ---------- 0. Remember the pictures found last time (saves a lot of waiting) ----------
old_images = {}
try:
    with open("news.json", encoding="utf-8") as file:
        for old in json.load(file):
            if old.get("image"):
                old_images[old["link"]] = old["image"]
except Exception:
    pass

# ---------- 1. Download all feeds, ten at a time ----------
print(f"Reading {len(SOURCES)} feeds ...")
print()
with ThreadPoolExecutor(max_workers=10) as pool:
    results = list(pool.map(download_feed, SOURCES))

# ---------- 2. Build the story list ----------
stories = {}   # the web address of each story is its unique label

for source, entries, problem in results:
    outlet, topic, url = source

    if not entries:
        print(f"  FAILED  {outlet} ({topic})  {problem}")
        continue
    print(f"  OK      {outlet} ({topic}): {len(entries)} stories")

    for entry in entries:
        link = entry.get("link", "")
        if not link:
            continue

        # The same story may appear in two topics: keep it once, with both topics
        if link in stories:
            if topic not in stories[link]["topics"]:
                stories[link]["topics"].append(topic)
            continue

        stories[link] = {
            "outlet": outlet,
            "language": LANGUAGES.get(outlet, "en"),
            "topics": [topic],
            "title": clean_text(entry.get("title", "")),
            "description": clean_text(entry.get("summary", "")),
            "link": link,
            "image": find_image(entry) or old_images.get(link, ""),
            "published": find_time(entry),
        }

# ---------- 3. Find missing pictures on the article pages ----------
missing = [s for s in stories.values() if not s["image"]]
print()
print(f"Looking for {len(missing)} missing pictures on article pages ...")
with ThreadPoolExecutor(max_workers=10) as pool:
    list(pool.map(add_image_from_page, missing))

# ---------- 4. Save ----------
final_list = list(stories.values())
final_list.sort(key=lambda s: s["published"], reverse=True)

with open("news.json", "w", encoding="utf-8") as file:
    json.dump(final_list, file, ensure_ascii=False, indent=2)

with_pictures = sum(1 for s in final_list if s["image"])
foreign = sum(1 for s in final_list if s["language"] != "en")
print()
print(f"Done. Saved {len(final_list)} stories ({with_pictures} with pictures, "
      f"{foreign} not in English) into news.json")