import json
import sys
import threading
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
GIVE_UP_AFTER = 10                   # this many failures in a row = the service is blocking us
MAX_SECONDS = 300                    # never spend longer than this translating

started = time.time()
lock = threading.Lock()
state = {"in_a_row": 0, "blocked": False}


def shorten(text, limit):
    if len(text) <= limit:
        return text
    return text[:limit].rsplit(" ", 1)[0]


def translate(text):
    """Translates any language into English. Returns "" if it fails."""
    address = ("https://translate.googleapis.com/translate_a/single"
               "?client=gtx&sl=auto&tl=en&dt=t&q=" + urllib.parse.quote(text))
    try:
        request = urllib.request.Request(address, headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(request, timeout=10) as response:
            data = json.loads(response.read().decode("utf-8"))
        pieces = [part[0] for part in data[0] if part and part[0]]
        return "".join(pieces).strip()
    except Exception:
        return ""


def work(text):
    if state["blocked"] or time.time() - started > MAX_SECONDS:
        state["blocked"] = True
        return text, ""
    time.sleep(0.15)          # be polite: do not hammer the translation service
    result = translate(text)
    if not result:
        time.sleep(1)
        result = translate(text)          # one more try
    with lock:
        if result:
            state["in_a_row"] = 0
        else:
            state["in_a_row"] += 1
            if state["in_a_row"] >= GIVE_UP_AFTER:
                state["blocked"] = True
    return text, result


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
    print("Translating ...")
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
print(f"Done in {time.time() - started:.0f} seconds. "
      f"{translated} of {len(foreign_stories)} headlines have an English version.")
if state["blocked"]:
    print("  The translation service is refusing our requests (this often happens from")
    print("  big data centres). I stopped early. Stories that are not translated yet")
    print("  keep their original language until a later run succeeds.")
elif failed:
    print(f"  {failed} texts could not be translated. Run this program again later:")
    print("  it only retries the ones that failed.")
for story in foreign_stories[:3]:
    if story.get("title_en"):
        print(f"  Example ({story['outlet']}):")
        print(f"     {story['title'][:70]}")
        print(f"     -> {story['title_en'][:70]}")