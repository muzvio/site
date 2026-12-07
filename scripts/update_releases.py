#!/usr/bin/env python3
"""MUZVIO – a főoldal "Latest releases" kártyáinak automatikus frissítése.

1. Letölti a Beatport előadói oldal megjelenés-listáját (a Next.js __NEXT_DATA__ JSON-ból).
2. Kiválasztja a legfrissebb N megjelenést + a kitűzötteket (releases-config.json).
3. Az index.html-ben a <!-- RELEASES:START --> és <!-- RELEASES:END --> közé legenerálja a kártyákat.

Ha a Beatport nem elérhető vagy megváltozik a szerkezete, a korábbi scripts/releases.json-ból
generál, így az oldal sosem marad üresen. Használat:
    python scripts/update_releases.py            # letöltés + generálás
    python scripts/update_releases.py --offline  # csak a mentett releases.json-ból
"""
import datetime as dt
import html
import json
import pathlib
import re
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONFIG = ROOT / "scripts" / "releases-config.json"
CACHE = ROOT / "scripts" / "releases.json"
INDEX = ROOT / "index.html"
START, END = "<!-- RELEASES:START -->", "<!-- RELEASES:END -->"
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")
DATE_KEYS = ("new_release_date", "publish_date", "release_date", "encoded_date")


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "en"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def next_data(page):
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', page, re.S)
    if not m:
        raise ValueError("no __NEXT_DATA__ on page")
    return json.loads(m.group(1))


def walk(o):
    if isinstance(o, dict):
        yield o
        for v in o.values():
            yield from walk(v)
    elif isinstance(o, list):
        for v in o:
            yield from walk(v)


def names(lst):
    return [a.get("name", "") for a in (lst or []) if isinstance(a, dict)]


def parse_releases(data):
    """Minden olyan objektum, ami Beatport-megjelenésnek néz ki."""
    out = {}
    for d in walk(data):
        if not (isinstance(d.get("id"), int) and isinstance(d.get("name"), str)
                and isinstance(d.get("slug"), str) and isinstance(d.get("label"), dict)):
            continue
        date = next((str(d[k])[:10] for k in DATE_KEYS if d.get(k)), "")
        if not re.match(r"\d{4}-\d{2}-\d{2}$", date):
            continue
        img = d.get("image") or {}
        cover = img.get("uri") or img.get("dynamic_uri") or ""
        cover = re.sub(r"/image_size/\d+x\d+/", "/image_size/500x500/", cover)
        cover = cover.replace("{w}x{h}", "500x500")
        artists = names(d.get("artists"))
        out[d["id"]] = {
            "id": d["id"],
            "title": d["name"],
            "artists": ", ".join(artists),
            "muzvio_main": any(a.lower() == "muzvio" for a in artists),
            "label": d["label"].get("name", ""),
            "date": date,
            "url": f"https://www.beatport.com/release/{d['slug']}/{d['id']}",
            "cover": cover if cover.startswith("https://") else "",
        }
    return sorted(out.values(), key=lambda r: r["date"], reverse=True)


def scrape(cfg):
    base = cfg["artist_url"].rstrip("/")
    rels = []
    for url in (base + "/releases?per_page=50", base):
        try:
            rels = parse_releases(next_data(fetch(url)))
        except Exception as e:  # noqa: BLE001
            print(f"warning: {url}: {e}", file=sys.stderr)
        if rels:
            break
    return rels


def pick(rels, cfg):
    chosen = rels[: cfg.get("latest_count", 3)]
    have = {r["title"].lower() for r in chosen}
    for title in cfg.get("pinned", []):
        if title.lower() in have:
            continue
        hit = next((r for r in rels if r["title"].lower() == title.lower()), None)
        if hit:
            chosen.append(hit)
            have.add(title.lower())
    return chosen


def month(date):
    d = dt.date.fromisoformat(date)
    return d.strftime("%b %Y")


def card(r, extra):
    e = html.escape
    badge = extra.get("badge", "")
    if extra.get("note"):
        note = extra["note"]
    elif r["muzvio_main"]:
        note = r["artists"]
    else:
        note = f"{r['artists']} · Muzvio remix"
    cover = (f'<img class="cov" src="{e(r["cover"])}" alt="" loading="lazy" width="500" height="500">'
             if r.get("cover") else f'<span class="cov ph" aria-hidden="true">{e(r["title"][:1])}</span>')
    return (f'<a class="rc{" hi" if badge else ""}" href="{e(r["url"])}" target="_blank" rel="noopener">'
            f'{cover}<span class="body">'
            + (f'<span class="badge">{e(badge)}</span>' if badge else "")
            + f'<span class="lab">{e(r["label"])} · {month(r["date"])}</span>'
            f'<h3>{e(r["title"])}</h3><span class="type">{e(note)}</span>'
            f'<span class="go">Beatport ↗</span></span></a>')


def main():
    cfg = json.loads(CONFIG.read_text())
    offline = "--offline" in sys.argv
    rels = [] if offline else scrape(cfg)
    scraped = bool(rels)
    if scraped:
        CACHE.write_text(json.dumps({"_comment": "Generated by scripts/update_releases.py",
                                     "updated": dt.date.today().isoformat(),
                                     "releases": rels}, ensure_ascii=False, indent=1) + "\n")
    else:
        rels = json.loads(CACHE.read_text())["releases"]
        if not offline:
            print("warning: Beatport scrape failed, using cached releases.json", file=sys.stderr)

    extras = {k.lower(): v for k, v in cfg.get("extras", {}).items()}
    cards = "\n".join(card(r, extras.get(r["title"].lower(), {})) for r in pick(rels, cfg))
    page = INDEX.read_text()
    a, b = page.index(START) + len(START), page.index(END)
    INDEX.write_text(page[:a] + "\n" + cards + "\n" + page[b:])
    n = cards.count('class="rc')
    print(("scraped" if scraped else "cached") + f": {len(rels)} releases, wrote {n} cards")
    # a GitHub Actions összefoglalóban látszódjon, ha a Beatport nem jött le
    return 0 if (scraped or offline) else 2


if __name__ == "__main__":
    sys.exit(main())
