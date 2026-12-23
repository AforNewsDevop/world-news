import json
import math
import os
import re
import sys
from collections import Counter
from datetime import datetime, timezone
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

from ratings import FUNDING, RATINGS
from sources import HOME_TAB, PREFERRED_LANGUAGE_BY_TAB
from wordlists import (NOISE_ANYWHERE, NOISE_IN_TITLE, REGION_TABS, TAB_ACRONYMS, TAB_ORDER,
                       TAB_WEAK_WORDS, TAB_WORDS, TITLE_POINTS)

# Stops Greek headlines from crashing the printout on Windows
sys.stdout.reconfigure(errors="replace")

# ================= SETTINGS YOU CAN CHANGE =================
MAX_AGE_HOURS = 48          # ignore stories older than this (use 24 for "today only")
SIMILARITY_NEEDED = 0.20    # from 0 to 1. Higher = stricter, fewer stories joined together
MIN_SHARED_WORDS = 2        # two stories must share at least this many meaningful words
HOME_BONUS = 2              # head start for the home tab of a local outlet (see sources.py)
LOCAL_ONLY_FACTOR = 0.5     # stories covered ONLY by local outlets rank lower overall
# ===========================================================


def word_pattern(words):
    """Builds a search that finds any of the given words or phrases (whole words only)."""
    if not words:
        return None
    return re.compile(r"\b(" + "|".join(re.escape(w) for w in words) + r")s?\b")


HOME_TABS = set(HOME_TAB.values())          # for example {"Cyprus", "Greece"}

NOISE_TITLE_PATTERN = word_pattern(NOISE_IN_TITLE)
NOISE_ANY_PATTERN = word_pattern(NOISE_ANYWHERE)

STRONG = {tab: word_pattern(words) for tab, words in TAB_WORDS.items()}
WEAK = {tab: word_pattern(words) for tab, words in TAB_WEAK_WORDS.items()}
ACRONYMS = {
    tab: re.compile(r"(?<!\w)(" + "|".join(re.escape(a) for a in acronyms) + r")(?!\w)")
    for tab, acronyms in TAB_ACRONYMS.items()
}

# Phrases that contain 'war' but are not about fighting
NOT_WAR = re.compile(r"\b(trade|price|culture|bidding|turf|tariff|chip|star|class|political)\s+wars?\b|\bwar of words\b")

# Website boilerplate that some feeds add to every description,
# e.g. "The post ... appeared first on Cyprus Mail."
BOILERPLATE = re.compile(
    r"\s*(The (post|article)\b.{0,400}?\b(appeared first on|first appeared (on|in)|"
    r"was first published (on|in))\b.*|Continue reading\b.*|Read more\s*[»>].*)$",
    re.IGNORECASE | re.DOTALL)


def clean_description(text):
    return BOILERPLATE.sub("", text or "").strip()


def is_noise(story):
    title = story["title"].lower()
    everything = title + " " + story["description"].lower()
    return bool((NOISE_TITLE_PATTERN and NOISE_TITLE_PATTERN.search(title))
                or (NOISE_ANY_PATTERN and NOISE_ANY_PATTERN.search(everything)))


def points_for(tab, text, in_title):
    """How many points does this text give to this tab?"""
    lowered = text.lower()
    if tab == "Wars":
        lowered = NOT_WAR.sub(" ", lowered)
    strong = STRONG.get(tab)
    acronym = ACRONYMS.get(tab)
    if (strong and strong.search(lowered)) or (acronym and acronym.search(text)):
        return TITLE_POINTS.get(tab, 3) if in_title else 1
    weak = WEAK.get(tab)
    if weak and weak.search(lowered):
        return 1 if in_title else 0
    return 0


def choose_tab(members, outlets):
    """Picks the ONE tab where a story belongs. Returns (tab, had_a_clue)."""
    points = {tab: 0 for tab in TAB_ORDER}
    for m in members:
        for tab in TAB_ORDER:
            points[tab] += points_for(tab, m["title"], True)
            points[tab] += points_for(tab, m["description"], False)

    # If ONLY local outlets cover a story, their home tab gets a small head start
    homes = {HOME_TAB.get(o) for o in outlets}
    home = next(iter(homes)) if len(homes) == 1 and None not in homes else None
    if home in points:
        points[home] += HOME_BONUS

    best = max(points.values())
    if best > 0:
        winner = next(tab for tab in TAB_ORDER if points[tab] == best)   # earliest wins a tie
        # Two regions scoring almost equally means a story ABOUT BOTH: global politics
        if winner in REGION_TABS:
            second = max(points[t] for t in REGION_TABS if t != winner)
            if second >= 3 and second * 5 > best * 4:
                return "Global Politics", True
        return winner, True

    # Nothing specific. Is it clearly about international affairs?
    for m in members:
        if points_for("Global Politics", m["title"] + " " + m["description"], True) > 0:
            return "Global Politics", True

    # Still no clue: fall back on the section the outlets filed it under
    hints = Counter()
    for m in members:
        for tab in m["topics"]:
            if tab == "Global Politics":
                continue
            if tab in HOME_TABS and tab != home:
                continue
            hints[tab] += 1
    if hints:
        return hints.most_common(1)[0][0], True
    return "Global Politics", False


# ---------- Tools for comparing stories ----------
# Very common words that say nothing about the subject of a story
STOP_WORDS = set("""
a an the and or but if of to in on at by for with from as into over after before about against
between is are was were be been being am do does did has have had having will would could should
may might can it its this that these those he she they them his her their our your you we i who
whom what when where why how which than then there here not no yes more most less very just also
says say said saying new live update updates latest amid year years day days week weeks today
weather storm storms rain snow christmas xmas holiday holidays forecast temperatures winter
""".split())


def stem(word):
    """A very rough way to make 'sentenced' and 'sentencing' look the same."""
    for ending in ("ing", "ed", "es", "s", "e"):
        if word.endswith(ending) and len(word) - len(ending) >= 4:
            return word[:-len(ending)]
    return word


def tokens(text):
    """Turns a sentence into a list of meaningful word-roots."""
    words = re.findall(r"\w+", (text or "").lower())
    return [stem(w) for w in words if len(w) >= 2 and w not in STOP_WORDS]


def clean_link(link):
    """Removes tracking tags (like ?at_medium=RSS) so the same article is recognised."""
    parts = urlsplit(link)
    keep = [(k, v) for k, v in parse_qsl(parts.query)
            if not k.startswith(("at_", "utm_", "maca", "ocid", "cmp"))]
    return urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(keep), ""))


def shorten(text, limit=260):
    if len(text) <= limit:
        return text
    return text[:limit].rsplit(" ", 1)[0] + "…"


# ---------- 1. Load the raw stories ----------
try:
    with open("news.json", encoding="utf-8") as file:
        raw = json.load(file)
except FileNotFoundError:
    print("I can't find news.json. Please run:  python collect_news.py   first.")
    raise SystemExit

now = datetime.now(timezone.utc)

# ---------- 2. Keep only recent stories, clean them, merge exact duplicates ----------
stories = {}
too_old = 0
no_date = 0
for item in raw:
    try:
        moment = datetime.fromisoformat(item["published"])
    except (KeyError, ValueError, TypeError):
        no_date += 1
        continue
    age_hours = (now - moment).total_seconds() / 3600
    if age_hours > MAX_AGE_HOURS:
        too_old += 1
        continue

    link = clean_link(item["link"])
    if link in stories:
        for topic in item.get("topics", []):
            if topic not in stories[link]["topics"]:
                stories[link]["topics"].append(topic)
        continue
    item = dict(item)
    item["link"] = link
    item["language"] = item.get("language", "en")
    # Everything below works on the ENGLISH text. The original is kept for display.
    item["original_title"] = item["title"]
    item["title"] = item.get("title_en") or item["title"]
    item["description"] = clean_description(item.get("description_en")
                                            or item.get("description", ""))
    item["topics"] = list(item.get("topics", []))
    stories[link] = item

stories = sorted(stories.values(), key=lambda s: s["published"])

# ---------- 3. Remove 'logo' pictures that an outlet uses again and again ----------
image_use = Counter((s["outlet"], s["image"]) for s in stories if s["image"])
for s in stories:
    if s["image"] and image_use[(s["outlet"], s["image"])] >= 3:
        s["image"] = ""

# ---------- 4. Turn every story into a 'fingerprint' of weighted words ----------
word_counts = []
for s in stories:
    counts = Counter()
    for t in tokens(s["title"]):
        counts[t] += 2          # words in the headline count double
    for t in tokens(s["description"]):
        counts[t] += 1
    word_counts.append(counts)

document_frequency = Counter()
for counts in word_counts:
    document_frequency.update(counts.keys())

total = max(len(stories), 1)
vectors = []
for counts in word_counts:
    # Rare words matter more than common ones
    vector = {t: c * math.log(total / document_frequency[t]) for t, c in counts.items()}
    length = math.sqrt(sum(v * v for v in vector.values()))
    if length > 0:
        vector = {t: v / length for t, v in vector.items()}
    vectors.append(vector)

# ---------- 5. Group stories that are about the same event ----------
clusters = []   # each: {"members": [...], "sum": {...}, "norm": number}

for index, vector in enumerate(vectors):
    best, best_score = None, 0.0
    if vector:
        for cluster in clusters:
            dot = sum(w * cluster["sum"].get(t, 0.0) for t, w in vector.items())
            score = dot / cluster["norm"] if cluster["norm"] else 0.0
            if score > best_score:
                shared = sum(1 for t in vector if t in cluster["sum"])
                if shared >= MIN_SHARED_WORDS:
                    best, best_score = cluster, score

    if best is not None and best_score >= SIMILARITY_NEEDED:
        target = best
    else:
        target = {"members": [], "sum": {}, "norm": 0.0}
        clusters.append(target)

    target["members"].append(index)
    for t, w in vector.items():
        target["sum"][t] = target["sum"].get(t, 0.0) + w
    target["norm"] = math.sqrt(sum(v * v for v in target["sum"].values()))

# ---------- 6. Build one 'group' per cluster ----------
def quality(story):
    points = 0
    if story["image"]:
        points += 2
    if 40 <= len(story["description"]) <= 260:
        points += 1
    return (points, story["published"])


def shown_original(member):
    """The original-language headline, if it differs from the English one."""
    if member["language"] != "en" and member["original_title"] != member["title"]:
        return member["original_title"]
    return ""


groups = []
removed_noise = []
no_clue = []
skipped = []
for cluster in clusters:
    members = [stories[i] for i in cluster["members"]]

    outlets = []
    for m in sorted(members, key=lambda s: s["published"], reverse=True):
        if m["outlet"] not in outlets:
            outlets.append(m["outlet"])

    # Throw away groups that are mostly sport, entertainment or weather
    noisy = sum(1 for m in members if is_noise(m))
    if noisy * 3 >= len(members):
        removed_noise.append(max(members, key=quality)["title"])
        continue

    # Each story lives in exactly one tab
    tab, had_clue = choose_tab(members, outlets)

    # One source and no clue about the topic: usually lifestyle or local interest. Skip it.
    if not had_clue and len(outlets) == 1:
        skipped.append(max(members, key=quality)["title"])
        continue

    # In some tabs, outlets writing in the local language lead the story
    local_language = PREFERRED_LANGUAGE_BY_TAB.get(tab)
    local_members = [m for m in members if local_language and m["language"] == local_language]
    lead = max(local_members or members, key=quality)
    if not had_clue:
        no_clue.append(lead["title"])

    newest = max(m["published"] for m in members)
    age_hours = (now - datetime.fromisoformat(newest)).total_seconds() / 3600
    # Each outlet is one point. Points fade by half every 24 hours.
    score = len(outlets) * (0.5 ** (age_hours / 24))
    homes = {HOME_TAB.get(o) for o in outlets}
    if len(homes) == 1 and None not in homes:
        score *= LOCAL_ONLY_FACTOR      # covered only by local outlets: ranks lower overall

    # A picture from any member, if the lead has none
    image = lead["image"] or next((m["image"] for m in members if m["image"]), "")

    # Source list: newest first, with local-language outlets at the top
    ordered = sorted(members, key=lambda s: s["published"], reverse=True)
    ordered.sort(key=lambda m: 0 if (local_language and m["language"] == local_language) else 1)

    groups.append({
        "title": lead["title"],
        "original_title": shown_original(lead),
        "description": shorten(lead["description"]),
        "link": lead["link"],
        "image": image,
        "published": newest,
        "topics": [tab],
        "source_count": len(outlets),
        "outlets": outlets,
        "sources": [
            {"outlet": m["outlet"], "title": m["title"], "original_title": shown_original(m),
             "language": m["language"], "link": m["link"], "published": m["published"]}
            for m in ordered
        ],
        "score": round(score, 3),
    })

groups.sort(key=lambda g: g["score"], reverse=True)

# ---------- 6b. The bias bar: count how each story's outlets lean ----------
def side_of(rating):
    if rating in ("Left", "Lean Left"):
        return "left"
    if rating == "Center":
        return "center"
    if rating in ("Lean Right", "Right"):
        return "right"
    return "unrated"


for g in groups:
    counts = {"left": 0, "center": 0, "right": 0, "unrated": 0}
    for outlet in g["outlets"]:
        counts[side_of(RATINGS.get(outlet))] += 1
    rated = counts["left"] + counts["center"] + counts["right"]
    g["bias"] = dict(counts, rated=rated, total=len(g["outlets"]))
    for source in g["sources"]:
        source["rating"] = RATINGS.get(source["outlet"], "Unrated")
        source["funding"] = FUNDING.get(source["outlet"], "")

# ---------- 7. Save ----------
collected = datetime.fromtimestamp(os.path.getmtime("news.json"), tz=timezone.utc)
output = {"updated": collected.isoformat(), "stories": groups}
with open("stories.json", "w", encoding="utf-8") as file:
    json.dump(output, file, ensure_ascii=False, indent=2)

# ---------- 8. Report ----------
print(f"Read {len(raw)} raw stories.")
collected_hours = (now - collected).total_seconds() / 3600
if collected_hours > 3:
    print(f"  WARNING: this news was collected {collected_hours:.0f} hours ago. Run update_news.bat for fresh news.")
print(f"  Dropped {too_old} older than {MAX_AGE_HOURS} hours and {no_date} with no date.")
print(f"  {len(stories)} recent stories became {len(groups)} separate stories.")
multi = sum(1 for g in groups if g["source_count"] >= 2)
print(f"  {multi} of them are covered by 2 or more outlets.")
foreign = [s for s in stories if s["language"] != "en"]
translated = sum(1 for s in foreign if s["title"] != s["original_title"])
print(f"  {len(foreign)} stories were written in another language; {translated} were translated.")
print(f"  Skipped {len(skipped)} single-source stories with no clue about their topic, e.g.:")
for title in skipped[:6]:
    print(f"     - {title[:75]}")
print(f"  Removed {len(removed_noise)} sport/entertainment/weather stories.")
for title in removed_noise[:6]:
    print(f"     x {title[:75]}")
print()
print("Stories per tab (each story appears in exactly one):")
for tab in ["Global Politics", "Economy", "Wars", "UK", "Europe", "Cyprus", "Greece",
            "Middle East", "America", "Asia", "Africa", "Science"]:
    count = sum(1 for g in groups if tab in g["topics"])
    print(f"  {tab:<16} {count}")
print()
print(f"{len(no_clue)} stories with several sources gave no clue and went to Global Politics, e.g.:")
for title in no_clue[:6]:
    print(f"     ? {title[:75]}")
print()
print("The 8 most widely covered stories (with every headline inside each group):")
for g in groups[:8]:
    print()
    print(f"  {g['source_count']} sources  ->  {g['topics'][0]}")
    for source in g["sources"][:8]:
        print(f"     - {source['outlet']}: {source['title'][:75]}")
    if len(g["sources"]) > 8:
        print(f"     ... and {len(g['sources']) - 8} more headlines")
print()
print("Saved stories.json")