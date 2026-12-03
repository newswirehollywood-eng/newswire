#!/usr/bin/env python3
"""
YOUTUBE DAILY BRIEF DESK

Plain English: once a day, for each of our five brands, this reads that
site's own news feed (our reporting only), picks the newest stories from the
last 48 hours, turns them into one vertical "Daily Brief" video (a YouTube
Short) with the free reel maker, and uploads it to that brand's YouTube
channel through YouTube's official, free Data API.

What it needs to run (all free):
  - GitHub Secrets YT_CLIENT_ID and YT_CLIENT_SECRET: the Google Cloud
    "app" that is allowed to upload.
  - One refresh token per channel, as a GitHub Secret:
      YT_TOKEN_NWH  Newswire Hollywood
      YT_TOKEN_HNA  Hollywood News Access
      YT_TOKEN_GNA  Gospel News Access
      YT_TOKEN_WNP  World Newswire Press
      YT_TOKEN_PRS  PR STARPOWER
    A brand with no token still gets its video made (saved as a download
    on the Actions run) but nothing is uploaded. Tokens never go in files.

Rules it follows:
  - Our own stories and our own (licensed) photos only. Never another
    outlet's photo or article text.
  - No new stories in 48 hours = no video that day. We never post an empty
    or repeat brief.
  - Every upload is logged in data/youtube-posted.json (the receipt).

Run:
  python3 scripts/youtube_brief.py              # make + upload
  python3 scripts/youtube_brief.py --dry-run    # make videos, upload nothing
  python3 scripts/youtube_brief.py --brand nwh --feed-file docs/feed.xml --dry-run
"""
import argparse, datetime as dt, email.utils, json, os, re, subprocess, sys, tempfile
import textwrap, urllib.error, urllib.parse, urllib.request
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG = os.path.join(ROOT, "data", "youtube-posted.json")
OUT = os.path.join(ROOT, "build", "youtube")
REEL = os.path.join(ROOT, "tools", "reels", "make_reel.py")
UA = "NewswireHollywoodYouTube/1.0 (+https://newswirehollywood.com)"
NS = {"media": "http://search.yahoo.com/mrss/"}
MAX_STORIES = 4
FRESH_HOURS = 48

BRANDS = [
    {"key": "nwh", "reel": "newswire", "name": "Newswire Hollywood", "site": "newswirehollywood.com",
     "tags": ["Hollywood", "Entertainment News", "Celebrity News", "Newswire Hollywood"]},
    {"key": "hna", "reel": "hna", "name": "Hollywood News Access", "site": "hollywoodnewsaccess.com",
     "tags": ["Hollywood", "Celebrity News", "Hollywood News Access"]},
    {"key": "gna", "reel": "gospel", "name": "Gospel News Access", "site": "gospelnewsaccess.com",
     "tags": ["Gospel", "Gospel Music", "Gospel News Access"]},
    {"key": "wnp", "reel": "wnp", "name": "World Newswire Press", "site": "worldnewswirepress.com",
     "tags": ["World News", "Press Release", "World Newswire Press"]},
    {"key": "prs", "reel": "prs", "name": "PR STARPOWER", "site": "prstarpower.com",
     "tags": ["Hollywood PR", "Publicity", "PR STARPOWER"]},
]


def get(url, timeout=40):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def read_feed(raw):
    root = ET.fromstring(raw)
    items = []
    for it in root.iter("item"):
        img = it.find("media:content", NS)
        if img is None:
            img = it.find("enclosure")
        when = None
        if it.findtext("pubDate"):
            try:
                when = email.utils.parsedate_to_datetime(it.findtext("pubDate").strip())
                if when.tzinfo is None:
                    when = when.replace(tzinfo=dt.timezone.utc)
            except (TypeError, ValueError):
                when = None
        items.append({"title": (it.findtext("title") or "").strip(),
                      "link": (it.findtext("link") or "").strip(),
                      "image": img.get("url") if img is not None else "",
                      "when": when})
    items = [i for i in items if i["link"] and i["title"]]
    items.sort(key=lambda i: i["when"] or dt.datetime.min.replace(tzinfo=dt.timezone.utc), reverse=True)
    return items


def short_head(title, width=17, max_lines=4):
    """Big on-screen headline: cut at a colon or dash if long, wrap, cap lines."""
    t = re.sub(r"^(PRESS RELEASE|MEDIA ADVISORY|REVIEW)\s*:\s*", "", title, flags=re.I)
    if len(t) > 70:
        t = re.split(r"\s[-–—:|]\s|:\s", t)[0]
    lines = textwrap.wrap(t.upper(), width)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        lines[-1] = lines[-1].rstrip(",.;:") + "…"
    return "\n".join(lines)


def intro_card(brand, date_txt, path):
    """1080x1080 opening card: brand, DAILY BRIEF, date. Our own artwork."""
    from PIL import Image, ImageDraw, ImageFont
    sys.path.insert(0, os.path.dirname(REEL))
    import make_reel
    b = make_reel.BRANDS[brand["reel"]]
    hexc = lambda s: tuple(int(s[i:i + 2], 16) for i in (2, 4, 6))
    im = Image.new("RGB", (1080, 1080), hexc(b["bg"]))
    d = ImageDraw.Draw(im)
    f = lambda n: ImageFont.truetype(make_reel.BOLD, n)
    d.rectangle([80, 260, 260, 276], fill=hexc(b["accent"]))
    d.text((80, 320), b["name"], font=f(52), fill=(242, 233, 218))
    d.text((80, 400), "DAILY\nBRIEF", font=f(190), fill=(255, 255, 255), spacing=0)
    d.text((80, 840), date_txt.upper(), font=f(54), fill=hexc(b["accent"]))
    im.save(path, quality=92)


def make_video(brand, stories, date_txt, tmp, out):
    card = os.path.join(tmp, "intro.jpg")
    intro_card(brand, date_txt, card)
    beats = [{"big": "", "cap": "Today's top %d in under a minute" % len(stories)}]
    n = len(stories)
    for k, s in enumerate(stories, 1):
        beat = {"big": short_head(s["title"]), "cap": "%d of %d  ·  full story on our site" % (k, n)}
        if s.get("img_path"):
            beat["photo"] = s["img_path"]
        beats.append(beat)
    beats.append({"big": "FULL STORIES\nON OUR SITE\n\nSUBSCRIBE FOR\nTOMORROW'S\nBRIEF",
                  "cap": brand["site"]})
    recipe = os.path.join(tmp, "recipe.json")
    json.dump({"brand": brand["reel"], "card": card, "beats": beats, "end": brand["site"]}, open(recipe, "w"))
    subprocess.run([sys.executable, REEL, recipe, out], check=True)


def fetch_image(url, tmp, k):
    if not url:
        return ""
    try:
        raw = get(url)
    except Exception as e:  # a missing photo just means a text-only screen
        print("   photo skipped (%s)" % e)
        return ""
    p = os.path.join(tmp, "p%d.img" % k)
    open(p, "wb").write(raw)
    try:
        from PIL import Image
        Image.open(p).convert("RGB").save(p + ".jpg", quality=92)
        return p + ".jpg"
    except Exception:
        return ""


def access_token(refresh):
    body = urllib.parse.urlencode({"client_id": os.environ["YT_CLIENT_ID"],
                                   "client_secret": os.environ["YT_CLIENT_SECRET"],
                                   "refresh_token": refresh, "grant_type": "refresh_token"}).encode()
    req = urllib.request.Request("https://oauth2.googleapis.com/token", data=body)
    return json.loads(urllib.request.urlopen(req, timeout=30).read())["access_token"]


def upload(token, path, meta):
    """YouTube resumable upload: announce the video, then send the bytes."""
    url = "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status"
    size = os.path.getsize(path)
    req = urllib.request.Request(url, data=json.dumps(meta).encode(), method="POST", headers={
        "Authorization": "Bearer " + token, "Content-Type": "application/json; charset=UTF-8",
        "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)})
    loc = urllib.request.urlopen(req, timeout=60).headers["Location"]
    req = urllib.request.Request(loc, data=open(path, "rb").read(), method="PUT",
                                 headers={"Content-Type": "video/mp4", "Content-Length": str(size)})
    return json.loads(urllib.request.urlopen(req, timeout=600).read())


def load_log():
    try:
        return json.load(open(LOG, encoding="utf-8"))
    except (OSError, ValueError):
        return {"_note": "Receipts for the YouTube Daily Brief desk (scripts/youtube_brief.py). One entry per upload.",
                "posted": []}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--brand", help="only this brand key (nwh, hna, gna, wnp, prs)")
    ap.add_argument("--feed-file", help="read this local feed file instead of the live site (testing)")
    a = ap.parse_args()
    log = load_log()
    done_links = {l for e in log["posted"] for l in e.get("links", [])}
    now = dt.datetime.now(dt.timezone.utc)
    la = now - dt.timedelta(hours=8)
    date_txt = la.strftime("%b %-d, %Y")
    os.makedirs(OUT, exist_ok=True)
    have_app = bool(os.environ.get("YT_CLIENT_ID") and os.environ.get("YT_CLIENT_SECRET"))
    for brand in BRANDS:
        if a.brand and brand["key"] != a.brand:
            continue
        print("== %s" % brand["name"])
        try:
            raw = open(a.feed_file, "rb").read() if a.feed_file else get("https://%s/feed.xml" % brand["site"])
            items = read_feed(raw)
        except Exception as e:
            print("   feed unreadable: %s" % e)
            continue
        cut = now - dt.timedelta(hours=FRESH_HOURS)
        fresh = [i for i in items if (i["when"] is None or i["when"] >= cut) and i["link"] not in done_links]
        if a.feed_file and not fresh:  # testing on an old saved feed: use the newest anyway
            fresh = items
        stories = fresh[:MAX_STORIES]
        if not stories:
            print("   no new stories in %d hours: no brief today" % FRESH_HOURS)
            continue
        out = os.path.join(OUT, "%s-brief-%s.mp4" % (brand["key"], la.strftime("%Y-%m-%d")))
        with tempfile.TemporaryDirectory() as tmp:
            for k, s in enumerate(stories):
                if a.feed_file:  # testing: use our own copy of the photo in docs/
                    loc = os.path.join(ROOT, "docs", urllib.parse.urlparse(s["image"]).path.lstrip("/"))
                    s["img_path"] = loc if s["image"] and os.path.exists(loc) else ""
                else:
                    s["img_path"] = fetch_image(s["image"], tmp, k)
            make_video(brand, stories, date_txt, tmp, out)
        print("   made %s (%d stories)" % (os.path.relpath(out, ROOT), len(stories)))
        refresh = os.environ.get("YT_TOKEN_" + brand["key"].upper())
        if a.dry_run or not (have_app and refresh):
            print("   not uploaded: %s" % ("dry run" if a.dry_run else "no YouTube key for this channel yet"))
            continue
        desc = ["%s Daily Brief for %s. Today's top stories:" % (brand["name"], date_txt), ""]
        desc += ["■ %s\n%s" % (s["title"], s["link"]) for s in stories]
        desc += ["", "More every day at https://%s" % brand["site"], "", "#Shorts #" + brand["name"].replace(" ", "")]
        meta = {"snippet": {"title": ("%s Daily Brief: %s #Shorts" % (brand["name"], date_txt))[:100],
                            "description": "\n".join(desc)[:4900],
                            "tags": brand["tags"] + ["Daily Brief", "Shorts"], "categoryId": "25"},
                "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False}}
        try:
            res = upload(access_token(refresh), out, meta)
        except urllib.error.HTTPError as e:
            print("   UPLOAD FAILED: HTTP %s %s" % (e.code, e.read()[:300]))
            continue
        vid = res.get("id")
        status = res.get("status", {}).get("privacyStatus")
        print("   uploaded https://youtube.com/shorts/%s (%s)" % (vid, status))
        if status == "private":
            print("   NOTE: YouTube kept it private. Until Google's API audit is approved, API uploads stay private.")
        log["posted"].append({"brand": brand["name"], "at": now.strftime("%Y-%m-%d %H:%M UTC"),
                              "video": "https://youtube.com/shorts/%s" % vid, "privacy": status,
                              "links": [s["link"] for s in stories]})
        with open(LOG, "w", encoding="utf-8") as f:
            json.dump(log, f, indent=2, ensure_ascii=False)
            f.write("\n")


if __name__ == "__main__":
    main()
