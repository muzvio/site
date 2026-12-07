#!/usr/bin/env python3
"""MUZVIO – a főoldal "Latest releases" kártyáinak automatikus frissítése.

Forrás: az Apple Music / iTunes nyilvános katalógusa (nem kell hozzá kulcs). Minden olyan
megjelenést megtalál, ahol a "Muzvio" név az előadók között vagy a szám címében (remix) szerepel.
A borítókat letölti az img/releases/ mappába, így az oldal a saját tárhelyéről, azonnal tölti be őket.

A kártyák a Beatportra mutatnak: ha a releases-config.json "beatport" részében van pontos link,
azt használja, különben a Beatport keresőjét az adott címre.

    python scripts/update_releases.py            # letöltés + generálás
    python scripts/update_releases.py --offline  # csak a mentett releases.json-ból
"""
import datetime as dt
import html
import io
import json
import pathlib
import re
import sys
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONFIG = ROOT / "scripts" / "releases-config.json"
CACHE = ROOT / "scripts" / "releases.json"
INDEX = ROOT / "index.html"
COVERS = ROOT / "img" / "releases"
START, END = "<!-- RELEASES:START -->", "<!-- RELEASES:END -->"
UA = "muzvio.com release updater (+https://muzvio.com)"
SUFFIX = re.compile(r"\s+-\s+(Single|EP)$", re.I)


def get(url, binary=False):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = r.read()
    return data if binary else json.loads(data.decode("utf-8"))


def itunes_releases(name, countries):
    """Albumok/kislemezek, amelyeken a név előadóként vagy a számcímben (remix) szerepel."""
    found = {}
    key = name.lower()
    for country in countries:
        q = urllib.parse.urlencode({"term": name, "entity": "song", "limit": 200, "country": country})
        try:
            res = get("https://itunes.apple.com/search?" + q).get("results", [])
        except Exception as e:  # noqa: BLE001
            print(f"warning: iTunes {country}: {e}", file=sys.stderr)
            continue
        for s in res:
            artist = s.get("artistName", "")
            track = s.get("trackName", "")
            if key not in artist.lower() and key not in track.lower():
                continue
            cid = s.get("collectionId")
            if not cid or cid in found:
                continue
            title = SUFFIX.sub("", s.get("collectionName", ""))
            kind = (SUFFIX.search(s.get("collectionName", "")) or [None, ""])[1]
            date = (s.get("releaseDate") or "")[:10]
            if not re.match(r"\d{4}-\d{2}-\d{2}$", date):
                continue
            art = s.get("artworkUrl100", "")
            found[cid] = {
                "id": cid,
                "title": title,
                "artists": s.get("collectionArtistName") or artist,
                "muzvio_main": key in artist.lower(),
                "remix": track if key not in artist.lower() else "",
                "kind": kind or ("Album" if (s.get("trackCount") or 0) > 6 else "EP" if (s.get("trackCount") or 0) > 2 else "Single"),
                "label": "",
                "date": date,
                "art": re.sub(r"/\d+x\d+bb\.", "/600x600bb.", art),
                "cover": "",
            }
        if found:
            break
    return sorted(found.values(), key=lambda r: r["date"], reverse=True)


def save_cover(r):
    """Letölti és 600 px-es JPEG-ként elmenti a borítót. Visszaadja a relatív útvonalat."""
    if not r.get("art"):
        return ""
    path = COVERS / f"{r['id']}.jpg"
    if path.exists():
        return f"img/releases/{path.name}"
    try:
        raw = get(r["art"], binary=True)
        try:
            from PIL import Image
            im = Image.open(io.BytesIO(raw)).convert("RGB")
            im.thumbnail((600, 600))
            COVERS.mkdir(parents=True, exist_ok=True)
            im.save(path, "JPEG", quality=82, optimize=True, progressive=True)
        except ImportError:
            COVERS.mkdir(parents=True, exist_ok=True)
            path.write_bytes(raw)
        return f"img/releases/{path.name}"
    except Exception as e:  # noqa: BLE001
        print(f"warning: cover {r['title']}: {e}", file=sys.stderr)
        return ""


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


def beatport_url(r, cfg):
    links = {k.lower(): v for k, v in cfg.get("beatport", {}).items()}
    if r["title"].lower() in links:
        return links[r["title"].lower()]
    return "https://www.beatport.com/search?q=" + urllib.parse.quote(f"{r['title']} Muzvio")


def card(r, extra, cfg):
    e = html.escape
    badge = extra.get("badge", "")
    if extra.get("note"):
        note = extra["note"]
    elif r.get("remix"):
        m = re.search(r"\(([^)]*muzvio[^)]*)\)", r["remix"], re.I)
        note = f"{r['artists']} · {m.group(1) if m else 'Muzvio remix'}"
    else:
        note = r.get("kind") or "Release"
    when = dt.date.fromisoformat(r["date"]).strftime("%b %Y")
    lab = f"{r['label']} · {when}" if r.get("label") else when
    cover = (f'<img class="cov" src="{e(r["cover"])}" alt="{e(r["title"])} cover" width="600" height="600" decoding="async">'
             if r.get("cover") else f'<span class="cov ph" aria-hidden="true">{e(r["title"][:1])}</span>')
    return (f'<a class="rc{" hi" if badge else ""}" href="{e(beatport_url(r, cfg))}" target="_blank" rel="noopener">'
            f'{cover}<span class="body">'
            + (f'<span class="badge">{e(badge)}</span>' if badge else "")
            + f'<span class="lab">{e(lab)}</span>'
            f'<h3>{e(r["title"])}</h3><span class="type">{e(note)}</span>'
            f'<span class="go">Beatport ↗</span></span></a>')


def main():
    cfg = json.loads(CONFIG.read_text())
    offline = "--offline" in sys.argv
    old = json.loads(CACHE.read_text())["releases"] if CACHE.exists() else []
    rels = [] if offline else itunes_releases(cfg.get("artist_name", "Muzvio"), cfg.get("countries", ["HU", "US"]))
    fetched = bool(rels)
    if fetched:
        labels = {r["title"].lower(): r.get("label", "") for r in old}
        labels.update({k.lower(): v for k, v in cfg.get("labels", {}).items()})
        for r in rels:
            r["label"] = labels.get(r["title"].lower(), "")
        for r in pick(rels, cfg):
            r["cover"] = save_cover(r)
        CACHE.write_text(json.dumps({"_comment": "Generated by scripts/update_releases.py",
                                     "updated": dt.date.today().isoformat(),
                                     "releases": rels}, ensure_ascii=False, indent=1) + "\n")
    else:
        rels = old
        if not offline:
            print("warning: release lookup failed, using cached releases.json", file=sys.stderr)

    extras = {k.lower(): v for k, v in cfg.get("extras", {}).items()}
    cards = "\n".join(card(r, extras.get(r["title"].lower(), {}), cfg) for r in pick(rels, cfg))
    page = INDEX.read_text()
    a, b = page.index(START) + len(START), page.index(END)
    INDEX.write_text(page[:a] + "\n" + cards + "\n" + page[b:])
    n = cards.count('class="rc')
    print(("fetched" if fetched else "cached") + f": {len(rels)} releases, wrote {n} cards")
    return 0 if (fetched or offline) else 2


if __name__ == "__main__":
    sys.exit(main())
