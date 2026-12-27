# notify.py
# Three jobs, chosen when you run it:
#   python notify.py archive   keeps a one-week memory of the biggest stories
#   python notify.py daily     phone notifications at 8pm (via the free ntfy service)
#   python notify.py weekly    the Saturday 3pm email with the week's top stories
import json
import os
import smtplib
import ssl
import sys
import time
import urllib.request
from datetime import datetime, timedelta, timezone
from email.message import EmailMessage
from html import escape
from zoneinfo import ZoneInfo

sys.stdout.reconfigure(errors="replace")

# ================= SETTINGS YOU CAN CHANGE =================
DAILY_HOUR = 20              # phone notifications at 20:00 (8pm) local time
WEEKLY_DAY = 5               # email on Saturday (Monday = 0 ... Sunday = 6)
WEEKLY_HOUR = 15             # ... at 15:00 (3pm) local time
STORIES_PER_LIST = 10        # how many stories in each notification and each email section
NOTIFY_TABS = ["Global Politics", "Economy", "Wars", "UK", "Europe", "Cyprus", "Greece",
               "Middle East", "America", "Asia", "Africa", "Science"]
EMAIL_TABS = NOTIFY_TABS
ARCHIVE_DAYS = 8             # how long the weekly memory keeps a story
# ===========================================================

SITE_URL = os.environ.get("SITE_URL", "").rstrip("/") + "/"
TIMEZONE = os.environ.get("TIMEZONE", "Europe/London")
FORCE = os.environ.get("FORCE") == "1"      # set by the 'send now' button: ignores the clock


def local_now():
    return datetime.now(ZoneInfo(TIMEZONE))


def fetch_json(name):
    request = urllib.request.Request(SITE_URL + name,
                                     headers={"User-Agent": "Mozilla/5.0 (world-news bot)"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))


def short(text, limit=110):
    text = " ".join((text or "").split())
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


# ---------------------------------------------------------------- archive
def run_archive():
    with open("stories.json", encoding="utf-8") as file:
        today = json.load(file)
    try:
        entries = fetch_json("archive.json")["entries"]
    except Exception:
        entries = []
        print("No earlier archive found (normal on the very first run).")

    now = datetime.now(timezone.utc)
    taken = {}
    for story in today["stories"]:
        tab = story["topics"][0]
        taken[tab] = taken.get(tab, 0) + 1
        if taken[tab] > 15:
            continue                      # only remember the 15 biggest stories per tab
        links = {s["link"] for s in story["sources"]}
        entry = next((e for e in entries if links & set(e["links"])), None)
        if entry is None:
            entry = {"first": now.isoformat(), "links": [], "sources": 0, "score": 0}
            entries.append(entry)
        entry.update(title=story["title"], link=story["link"], tab=tab,
                     bias=story["bias"], last=now.isoformat())
        entry["links"] = sorted(set(entry["links"]) | links)[:12]
        entry["sources"] = max(entry["sources"], story["source_count"])
        entry["score"] = max(entry["score"], story["score"])

    cutoff = now - timedelta(days=ARCHIVE_DAYS)
    entries = [e for e in entries if datetime.fromisoformat(e["last"]) >= cutoff]
    with open("archive.json", "w", encoding="utf-8") as file:
        json.dump({"updated": now.isoformat(), "entries": entries}, file, ensure_ascii=False)
    print(f"Archive saved: {len(entries)} stories remembered.")


# ------------------------------------------------------------------ daily
def push(topic, title, lines):
    """Sends one phone notification through ntfy.sh."""
    body = "\n".join(f"{n}. {line}" for n, line in enumerate(lines, 1)).encode("utf-8")
    headers = {
        "Title": title.encode("ascii", "ignore").decode(),
        "Click": SITE_URL,
        "Tags": "newspaper",
    }
    request = urllib.request.Request("https://ntfy.sh/" + topic, data=body, headers=headers)
    with urllib.request.urlopen(request, timeout=30) as response:
        response.read()
    print(f"  sent: {title} ({len(lines)} headlines)")


def run_daily():
    now = local_now()
    if not FORCE and now.hour != DAILY_HOUR:
        print(f"It is {now:%H:%M} in {TIMEZONE}. Notifications go out at {DAILY_HOUR}:00. Nothing to do.")
        return
    topic = os.environ.get("NTFY_TOPIC", "").strip()
    if not topic:
        print("The secret NTFY_TOPIC is not set, so I cannot send notifications.")
        raise SystemExit(1)

    stories = fetch_json("stories.json")["stories"]
    day_ago = datetime.now(timezone.utc) - timedelta(hours=24)
    fresh = [s for s in stories if datetime.fromisoformat(s["published"]) >= day_ago]
    if len(fresh) < STORIES_PER_LIST:
        fresh = stories

    def line(story):
        count = story["source_count"]
        return short(story["title"]) + (f" ({count} sources)" if count > 1 else "")

    push(topic, "World News: top 10 today", [line(s) for s in fresh[:STORIES_PER_LIST]])
    for tab in NOTIFY_TABS:
        items = [s for s in fresh if s["topics"][0] == tab][:STORIES_PER_LIST]
        if not items:
            items = [s for s in stories if s["topics"][0] == tab][:STORIES_PER_LIST]
        if items:
            time.sleep(1)
            push(topic, f"{tab}: top {len(items)} today", [line(s) for s in items])


# ----------------------------------------------------------------- weekly
def bias_text(bias):
    if not bias or not bias.get("rated"):
        return "no bias ratings yet"
    pct = lambda n: round(100 * n / bias["rated"])
    return (f"Left {pct(bias['left'])}% / Centre {pct(bias['center'])}% / "
            f"Right {pct(bias['right'])}% ({bias['rated']} of {bias['total']} sources rated)")


def build_digest(entries, week_start, week_end):
    text = [f"WORLD NEWS: the week {week_start:%d %b} to {week_end:%d %b %Y}", ""]
    page = ["<div style=\"font-family:Arial,Helvetica,sans-serif;max-width:680px;margin:auto;color:#1a1a1a\">",
            "<div style=\"background:#bb1919;color:#fff;padding:14px 18px\">"
            "<div style=\"font-family:Georgia,serif;font-size:24px\">World News</div>"
            f"<div style=\"font-size:14px\">The week {week_start:%d %b} to {week_end:%d %b %Y}</div></div>"]
    for tab in EMAIL_TABS:
        items = [e for e in entries if e["tab"] == tab]
        items.sort(key=lambda e: (e["sources"], e["last"]), reverse=True)
        items = items[:STORIES_PER_LIST]
        if not items:
            continue
        text += [tab.upper(), ""]
        page.append(f"<h2 style=\"font-family:Georgia,serif;border-bottom:2px solid #bb1919;"
                    f"padding-bottom:4px;margin:26px 0 8px\">{escape(tab)}</h2>")
        for n, e in enumerate(items, 1):
            count = f"{e['sources']} sources"
            text += [f"{n}. {e['title']}", f"   {count} - {bias_text(e.get('bias'))}", f"   {e['link']}", ""]
            page.append(
                f"<p style=\"margin:0 0 12px\"><b>{n}. <a href=\"{escape(e['link'])}\" "
                f"style=\"color:#1a1a1a;text-decoration:none\">{escape(e['title'])}</a></b><br>"
                f"<span style=\"font-size:12px;color:#666\">{count} &middot; "
                f"{escape(bias_text(e.get('bias')))}</span></p>")
    page.append(f"<p style=\"font-size:12px;color:#666;margin-top:26px\">Open the app: "
                f"<a href=\"{escape(SITE_URL)}\">{escape(SITE_URL)}</a><br>"
                "Bias ratings come from published rating services (AllSides, Media Bias/Fact Check) "
                "and describe an outlet's general leaning, not a single article.</p></div>")
    return "\n".join(text), "\n".join(page)


def send_email(subject, text, page):
    user = os.environ.get("EMAIL_USER", "").strip()
    password = os.environ.get("EMAIL_APP_PASSWORD", "").strip()
    to = ", ".join(os.environ.get("EMAIL_TO", "").replace(",", " ").replace(";", " ").split()) or user
    if not user or not password:
        print("The secrets EMAIL_USER and EMAIL_APP_PASSWORD are not set, so I cannot send email.")
        raise SystemExit(1)
    message = EmailMessage()
    message["Subject"] = subject
    message["From"] = user
    message["To"] = to
    message.set_content(text)
    message.add_alternative(page, subtype="html")
    host = os.environ.get("SMTP_HOST", "smtp.gmail.com")
    with smtplib.SMTP_SSL(host, 465, context=ssl.create_default_context()) as server:
        server.login(user, password)
        server.send_message(message)
    print(f"Email sent to {to}.")


def run_weekly():
    now = local_now()
    if not FORCE and not (now.weekday() == WEEKLY_DAY and now.hour == WEEKLY_HOUR):
        print(f"It is {now:%A %H:%M} in {TIMEZONE}. The email goes out Saturday at {WEEKLY_HOUR}:00. Nothing to do.")
        return
    entries = fetch_json("archive.json")["entries"]
    week_end = datetime.now(timezone.utc)
    week_start = week_end - timedelta(days=7)
    recent = [e for e in entries if datetime.fromisoformat(e["last"]) >= week_start]
    text, page = build_digest(recent, week_start, week_end)
    send_email(f"World News: your week, {week_end:%d %b %Y}", text, page)


MODES = {"archive": run_archive, "daily": run_daily, "weekly": run_weekly}

if len(sys.argv) != 2 or sys.argv[1] not in MODES:
    print("Use:  python notify.py archive   or   daily   or   weekly")
    raise SystemExit(2)
MODES[sys.argv[1]]()