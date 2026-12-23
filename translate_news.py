import json
import sys
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

# Stops foreign headlines from crashing the printout on Windows
sys.stdout.reconfigure(errors="replace")

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0 Safari/537.36"
)
CACHE_FILE = "translations.json"     # remembers every translation, so each is done only once
MAX_DESCRIPTION_CHARS = 300          # longer descriptions are cut before translating


def shorten(text, limit):
    if len(text) <= limit:
        return text
    return text[:limit].rsplit(" ", 1)[0]


def translate(text):
    """Translates any language into English. Returns "" if it fails."""
    address = ("https://translate.googleapis.com/translate_a/single"
               "?client=gtx&sl=auto&tl=en&dt=t&q=" + urllib.parse.quote(text))
    for attempt in range(3):
        try:
            request = urllib.request.Request(address, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(request, timeout=15) as response:
                data = json.loads(response.read().decode("utf-8"))
            pieces = [part[0] for part in data[0] if part and part[0]]
            result = "".join(pieces).strip()
            if result:
                return result
        except Exception:
            pass
        time.sleep(1.5 * (attempt + 1))
    return ""


def work(text):
    time.sleep(0.15)          # be polite: do not hammer the translation service
    return text, translate(text)


# ---------- 1. Load the news and the memory of earlier translations ----------
try:
    with open("news.json", encoding="utf-8") as file:
        news = json.load(file)
except FileNotFoundError:
    print("I can't find news.json. Please run:  python collect_news.py   first.")
    raise SystemExit

try:
    with open(CACHE_FILE, encoding="utf-8") as file:
        memory = json.load(file)
except (FileNotFoundError, ValueError):
    memory = {}

# ---------- 2. Work out which texts need translating ----------
foreign_stories = [s for s in news if s.get("language", "en") != "en"]
wanted = set()
for story in foreign_stories:
    if story["title"]:
        wanted.add(story["title"])
    description = shorten(story.get("description", ""), MAX_DESCRIPTION_CHARS)
    if description:
        wanted.add(description)

needed = [text for text in wanted if text not in memory]
print(f"{len(foreign_stories)} stories are not in English.")
print(f"  {len(wanted) - len(needed)} texts were translated before (remembered).")
print(f"  {len(needed)} new texts to translate.")

# ---------- 3. Translate the new ones, four at a time ----------
failed = 0
if needed:
    print("Translating (this takes a few minutes the first time) ...")
    with ThreadPoolExecutor(max_workers=4) as pool:
        for text, result in pool.map(work, needed):
            if result:
                memory[text] = result
            else:
                failed += 1

# ---------- 4. Put the English text into each story ----------
used = set()
translated = 0
for story in foreign_stories:
    description = shorten(story.get("description", ""), MAX_DESCRIPTION_CHARS)
    story["title_en"] = memory.get(story["title"], "")
    story["description_en"] = memory.get(description, "") if description else ""
    used.add(story["title"])
    used.add(description)
    if story["title_en"]:
        translated += 1

memory = {text: english for text, english in memory.items() if text in used}

with open("news.json", "w", encoding="utf-8") as file:
    json.dump(news, file, ensure_ascii=False, indent=2)
with open(CACHE_FILE, "w", encoding="utf-8") as file:
    json.dump(memory, file, ensure_ascii=False, indent=2)

print()
print(f"Done. {translated} of {len(foreign_stories)} headlines now have an English version.")
if failed:
    print(f"  {failed} texts could not be translated. The translation service may be")
    print("  limiting us. Wait a few minutes and run this program again: it only")
    print("  retries the ones that failed.")
for story in foreign_stories[:3]:
    if story.get("title_en"):
        print(f"  Example ({story['outlet']}):")
        print(f"     {story['title'][:70]}")
        print(f"     -> {story['title_en'][:70]}")