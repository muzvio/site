#!/usr/bin/env python3
"""A két mentoring-aloldal (EN + HU) legenerálása a főoldal stílusában."""
import html, sys

OUT = sys.argv[1]
PHOTOS = [f"/img/mentoring-{i}.jpg" for i in range(1, 5)]
SC_DOSE = "https://on.soundcloud.com/OZLr7KUmntZpyE96f1"
SC_STAY = "https://on.soundcloud.com/PQOrepBeTAjP66agLM"

L = {
 "en": dict(
  file="mentoring-en.html", other="mentoring", url="https://muzvio.com/mentoring-en",
  title="Producer mentoring – MUZVIO",
  desc="1-on-1 music production mentoring with MUZVIO in Debrecen: 60 minutes a week, in person, on your own material.",
  nav=["Music","Experiences","Performance","Mentoring","About","Contact"], tribe="Join the tribe",
  kick="1-on-1 mentoring",
  h1="Everyone gets stuck sometimes.<br>Time to keep going.",
  lead="60 minutes a week, live, in person, on your own material. This isn’t a software course, it’s 1-on-1 mentoring.",
  apply="Apply for mentoring", subj="Mentoring%20inquiry",
  single="Want to try a single session first?", subj1="Interested%20in%20a%20single%20session",
  why_k="Why me", why_h="What I teach is what I actually do, professionally.",
  why_p="This isn’t a YouTube channel or a template course. It’s backed by real releases and chart placements: the same process behind my own tracks is what we work through in sessions.",
  tag_en="Electronica, progressive breaks, ambient, progressive house. A regular guy making irregular music.",
  tag_2="The genre I work in is electronic, but the mentoring isn’t genre-specific. Arrangement, mixing and release strategy matter just as much for pop, rap or vocal work.",
  stats=[("#3","Beatport Progressive House Top 100 · 2026"),("#6","Beatport Breaks/Breakbeat/UK Bass Top 100 · 2023"),("#30","Beatport Electronica Top 100 · 2024 · “Stay” album")],
  proof="Check the Beatport profile",
  disc=[("2026",'Shortlisted in the <strong>Beatport × Madonna</strong> official remix competition.'),
        ("2026",'Made the shortlist for an official <strong>Snoop Dogg</strong> remix, close to the final round at one point.'),
        ("2025",f'<a href="{SC_DOSE}" target="_blank" rel="noopener">“Dose”</a>, a 10-track album on <strong>Mirabilis Records</strong>.'),
        ("2024",f'<a href="{SC_STAY}" target="_blank" rel="noopener">“Stay”</a>, an 11-track album on the independent UK label <strong>Capital Heaven</strong>.'),
        ("2024",'Mixtape for <strong>Tilos Rádió</strong>’s Dub Székház show.')],
  media=[("Campus Festival · recurring performer",None),("Made in Debrecen Festival · performer",None),
         ("2025 aftermovie soundtrack · Made in Debrecen","https://youtu.be/AK4_zRvM2Fw?si=ycijTKkMAg3JTdvG"),
         ("DJ pult a pusztában · podcast guest","https://youtu.be/yeELGD9ppLU?si=qSTSNVl5DL2XAEtk"),
         ("Hajdú Press · interview","https://hajdupress.hu/cikk/azt-gondolom-hogy-minden-zeneben-van-olyan-amit-az-ember-magaba-tud-olelni-interju-somlo-samu-zenei-producerrel")],
  who_k="Who it’s for", who_h="If you actually want to grow",
  who=[("Producers","You know your way around Ableton and you’ve got ideas, but something’s still not clicking. I’ll work with you on arrangement, structure and the calls that get a track over the line."),
       ("Vocalists","You’ve got material recorded but aren’t sure where to take it from there: comping, tuning, effects, and how to fit it into a finished track."),
       ("Rappers / Beatmakers","You want to make your own beats, not chop other people’s loops. We’ll go through your references and build your own workflow.")],
  photos_k="Mentoring sessions", photo_alt="Mentoring session in the MUZVIO studio", prev="Previous photo", next="Next photo", photo_n="Photo",
  get_k="What you get", get_h="Step by step", cadence="4 sessions / month · 1×60 minutes a week",
  mods=[("Ableton","The software stops getting in your way."),("Arrangement","So the track has structure, not just sounds."),
        ("Sound design","Your own sounds, not just presets."),("Mixing","Clean, strong sound that actually translates."),
        ("Release strategy","So the track actually gets somewhere."),("Demo feedback","Honest notes before you send it out.")],
  price_k="Pricing", price_h="Four sessions, no fine print", price="79,000 Ft", per="/ month",
  plist=["Ableton: workflow and technique","Arrangement and structure","Sound design","Mixing","Release strategy","Demo feedback every week"],
  apply2="Apply now", pfoot="Want to try a single session first? Single hour: <strong>20,000 Ft / 60 min</strong>.",
  fin_h="Save your spot", fin_p="I’ll reply within 1–2 days, and we’ll set up a free intro call.", fin_b="Send an email", or_ig="or Instagram:",
  bd_tag="Free", bd_h="Before you apply, find out what’s holding you back",
  bd_p="Beat Doctor is a free diagnostic tool. In a few minutes, you get a personalized diagnosis and a clear action plan for what to fix first. It won’t replace live mentoring: think of it as the step before you dive in.",
  bd_line="Pinpoint diagnosis · Instant remedy · Zero bullshit", bd_b="Try it for free →",
  back="Back to muzvio.com",
 ),
 "hu": dict(
  file="mentoring.html", other="mentoring-en", url="https://muzvio.com/mentoring",
  title="Producer mentorálás – MUZVIO",
  desc="1-on-1 zenei produceri mentorálás Debrecenben: heti 60 perc, élőben, személyesen, a saját anyagodon.",
  nav=["Music","Experiences","Performance","Mentoring","About","Contact"], tribe="Join the tribe",
  kick="1-on-1 mentorálás",
  h1="Mindenki elakad néha.<br>Itt az ideje továbblépni.",
  lead="Heti 60 perc, élőben, személyesen, a saját anyagodon. Ez nem egy szoftvertanfolyam: 1-on-1 mentorálás.",
  apply="Jelentkezem mentorálásra", subj="Mentor%C3%A1l%C3%A1s%20jelentkez%C3%A9s",
  single="Egy alkalmat próbálnál előbb?", subj1="Egyedi%20alkalom%20%C3%A9rdekel",
  why_k="Miért én", why_h="Azt tanítom, amit az éles piacon is csinálok.",
  why_p="Nem egy YouTube-csatorna vagy egy sablonkurzus áll a mentorálás mögött, hanem saját kiadott anyagok és chart-helyezések. Amit az órákon átveszünk, ugyanaz a folyamat, amivel a saját számaim készülnek.",
  tag_en="Electronica, progressive breaks, ambient, progressive house. A regular guy making irregular music.",
  tag_2="A stílus, amiben alkotok, elektronikus zene, de a mentorálás nem műfajfüggő: hangszerelés, mixing és release stratégia ugyanúgy számít popnál, rapnél vagy vokálnál.",
  stats=[("#3","Beatport Progressive House Top 100 · 2026"),("#6","Beatport Breaks/Breakbeat/UK Bass Top 100 · 2023"),("#30","Beatport Electronica Top 100 · 2024 · „Stay” album")],
  proof="Csekkold a Beatport profilom",
  disc=[("2026",'Shortlist a <strong>Beatport × Madonna</strong> közös remixversenyén.'),
        ("2026",'Bekerült a <strong>Snoop Dogg</strong>-remix kiválasztási folyamatába, egy szakaszban közel a döntőhöz.'),
        ("2025",f'<a href="{SC_DOSE}" target="_blank" rel="noopener">„Dose”</a>: 10 számos nagylemez a <strong>Mirabilis Records</strong> gondozásában.'),
        ("2024",f'<a href="{SC_STAY}" target="_blank" rel="noopener">„Stay”</a>: 11 számos album a független brit <strong>Capital Heaven</strong> kiadó gondozásában.'),
        ("2024",'Mixtape a <strong>Tilos Rádió</strong> Dub Székház adásában.')],
  media=[("Campus Fesztivál · visszatérő fellépő",None),("Made in Debrecen Fesztivál · fellépő",None),
         ("2025 aftermovie soundtrack · Made in Debrecen","https://youtu.be/AK4_zRvM2Fw?si=ycijTKkMAg3JTdvG"),
         ("DJ pult a pusztában · podcast vendég","https://youtu.be/yeELGD9ppLU?si=qSTSNVl5DL2XAEtk"),
         ("Hajdú Press · interjú","https://hajdupress.hu/cikk/azt-gondolom-hogy-minden-zeneben-van-olyan-amit-az-ember-magaba-tud-olelni-interju-somlo-samu-zenei-producerrel")],
  who_k="Kinek szól", who_h="Ha valóban fejlődni szeretnél",
  who=[("Producerek","Ismered az Abletont és megvannak az ötletek, de valami még hiányzik. Hangszerelésben, struktúrában és döntésekben mentorállak."),
       ("Vokalisták","Van felvett anyagod, de nem tudod, hogyan vidd tovább? Comping, tuning, effektezés, és hogyan illeszd bele egy kész trackbe."),
       ("Rapperek / beatmakerek","Saját beateket akarsz csinálni, nem variálni mások loopjait. Végignézzük a referenciáidat, és felépítjük a saját workflow-dat.")],
  photos_k="Mentoráláson", photo_alt="Mentorálási alkalom a MUZVIO stúdióban", prev="Előző kép", next="Következő kép", photo_n="fotó",
  get_k="Mit kapsz", get_h="Lépésről lépésre", cadence="4 alkalom / hónap · heti 1×60 perc",
  mods=[("Ableton","A szoftver már nem akadály lesz, hanem eszköz."),("Hangszerelés","Hogy a track ne csak hangokból álljon, hanem épüljön."),
        ("Sound design","Saját hangok, nem csak presetek."),("Mixing","Tiszta, erős hangkép, ami jól is szól."),
        ("Release stratégia","Hogy a track el is jusson valahova."),("Demó feedback","Őszinte észrevételek, tanácsok, mielőtt kiküldöd.")],
  price_k="Árazás", price_h="Négy alkalom, semmi apró betűs", price="79.000 Ft", per="/ hó",
  plist=["Ableton: workflow és technika","Hangszerelés és struktúra","Sound design","Mixing","Release stratégia","Demó feedback minden héten"],
  apply2="Jelentkezem", pfoot="Csak egy alkalmat próbálnál előbb? Egyedi óra: <strong>20.000 Ft / 60 perc</strong>.",
  fin_h="Foglald le az egyik helyet", fin_p="Válaszolok 1–2 napon belül, és beszervezünk egy ingyenes ismerkedő hívást.", fin_b="Írj emailt", or_ig="vagy Instagram:",
  bd_tag="Ingyenes", bd_h="Mielőtt jelentkeznél, derítsd ki, mi tart vissza",
  bd_p="A Beat Doctor egy ingyenes diagnosztikai eszköz: pár perc alatt kapsz egy személyre szabott diagnózist és konkrét akciótervet arról, min érdemes először dolgoznod. Természetesen nem helyettesíti az élő mentorálást, inkább az első lépés, mielőtt belevágnál.",
  bd_line="Tűpontos diagnózis · Azonnali gyógyír · Semmi bullshit", bd_b="Próbáld ki ingyen →",
  back="Vissza a muzvio.com-ra",
 ),
}

CSS = """
:root{--bg:#141e26;--bg2:#0f171d;--card:#1b2733;--ink:#F2EEF8;--mut:#C9D1DA;--dim:#A9B4C0;--lime:#CCFF00;--violet:#7858a5;--line:rgba(242,238,248,.14)}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font-family:Inter,system-ui,-apple-system,"Helvetica Neue",Arial,sans-serif;-webkit-font-smoothing:antialiased;line-height:1.55}
a{color:var(--lime)}a:hover{color:#e6ff80}
img{display:block;max-width:100%}
:focus-visible{outline:2px solid var(--lime);outline-offset:3px}
.wrap{max-width:1240px;margin:0 auto;padding-left:clamp(20px,4vw,56px);padding-right:clamp(20px,4vw,56px)}
h1,h2,h3,h4{margin:0}
h2{font-size:clamp(32px,4vw,52px);line-height:1.05;font-weight:700;letter-spacing:-.01em}
.kick{font-family:"Space Mono",monospace;color:var(--lime);font-size:12px;letter-spacing:.24em;text-transform:uppercase;margin-bottom:16px}
.muted{color:var(--mut)}
.pill{display:inline-flex;align-items:center;justify-content:center;gap:10px;text-decoration:none;font-weight:600;font-size:16px;padding:14px 24px;border-radius:999px;border:1px solid transparent;cursor:pointer;font-family:inherit;line-height:1.2;min-height:48px}
.pill.lime{background:var(--lime);color:var(--bg)}.pill.lime:hover{background:#dbff4d;color:var(--bg)}
.pill.ghost{color:var(--ink);border-color:rgba(242,238,248,.5)}.pill.ghost:hover{border-color:var(--ink);color:var(--ink)}
.btns{display:flex;flex-wrap:wrap;gap:12px;align-items:center;margin-top:32px}
.sec{padding-top:clamp(64px,8vw,120px);padding-bottom:clamp(64px,8vw,120px)}
.dark{background:var(--bg2)}
.shead{max-width:720px;margin-bottom:40px}
header{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:20px clamp(20px,4vw,56px)}
.logo img{height:22px;width:auto}
nav{display:flex;align-items:center;gap:clamp(14px,2.2vw,30px);font-size:14px;font-weight:500}
nav a{color:var(--ink);text-decoration:none}nav a:hover{color:var(--lime)}
nav .pill{font-size:14px;padding:11px 18px;min-height:44px}
.lang{display:flex;gap:2px;border:1px solid rgba(242,238,248,.3);border-radius:999px;padding:3px}
.lang a,.lang span{font-size:12px;font-weight:600;padding:6px 9px;border-radius:999px;color:var(--ink);text-decoration:none}
.lang span{background:rgba(242,238,248,.18)}
@media (max-width:980px){nav .nl{display:none}}
@media (max-width:480px){nav .pill{display:none}}
.hero{position:relative;overflow:hidden;isolation:isolate;padding:clamp(48px,7vw,96px) 0 clamp(64px,8vw,112px);background:radial-gradient(80% 90% at 85% 10%,rgba(120,88,165,.32),transparent 60%)}
.hgrid{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,.7fr);gap:48px;align-items:end}
@media (max-width:860px){.hgrid{grid-template-columns:1fr}}
.hero h1{font-size:clamp(40px,6vw,80px);line-height:1;font-weight:700;letter-spacing:-.02em}
.hero .lead{font-size:clamp(18px,1.6vw,21px);line-height:1.55;margin:24px 0 0;max-width:560px}
.textlink{color:var(--mut);text-decoration:none;border-bottom:1px solid var(--line);font-size:15px;padding:4px 0}
.textlink:hover{color:var(--lime);border-color:var(--lime)}
.eq{display:flex;align-items:flex-end;gap:7px;height:220px;justify-content:flex-end}
.eq span{width:9px;border-radius:5px;background:linear-gradient(180deg,var(--lime),var(--violet));transform-origin:bottom;animation:pulse ease-in-out infinite alternate}
@keyframes pulse{from{transform:scaleY(.3)}to{transform:scaleY(1)}}
@media (max-width:860px){.eq{justify-content:flex-start;height:80px}}
.cred{font-size:18px;line-height:1.65;max-width:720px;margin:0 0 28px}
.tl{border-left:3px solid var(--lime);padding:4px 0 4px 20px;margin:0 0 44px;max-width:720px}
.tl .a{font-family:"Space Mono",monospace;font-size:14px}
.tl .b{color:var(--dim);font-size:15px;margin-top:10px}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px;margin-bottom:16px}
.stat{background:var(--card);border-radius:18px;padding:26px}
.stat .n{font-weight:700;font-size:56px;line-height:1;color:var(--lime)}
.stat .l{display:block;font-family:"Space Mono",monospace;font-size:12px;color:var(--dim);margin-top:14px;line-height:1.5}
.proof{display:inline-block;font-family:"Space Mono",monospace;font-size:13px;margin:8px 0 44px;text-decoration:none}
.disc{list-style:none;margin:0 0 36px;padding:0}
.disc li{display:flex;gap:20px;padding:16px 0;border-top:1px solid var(--line);font-size:16px;color:var(--mut)}
.disc li:last-child{border-bottom:1px solid var(--line)}
.disc .y{font-family:"Space Mono",monospace;font-size:13px;color:var(--dim);flex:none;width:48px;padding-top:2px}
.disc strong{color:var(--ink);font-weight:600}
.disc a{color:var(--ink);font-weight:600;text-decoration:none;border-bottom:1px solid var(--line)}.disc a:hover{color:var(--lime);border-color:var(--lime)}
.tags{display:flex;flex-wrap:wrap;gap:10px}
.tags>*{font-size:14px;color:var(--mut);border:1px solid var(--line);border-radius:999px;padding:9px 15px;text-decoration:none}
.tags a:hover{border-color:var(--lime);color:var(--ink)}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px}
.cd{background:var(--card);border-radius:18px;padding:28px}
.cd h3{font-size:24px;font-weight:700;margin-bottom:10px}
.cd p{margin:0;font-size:16px;line-height:1.6;color:var(--mut)}
.show{position:relative;border-radius:20px;overflow:hidden;background:var(--card);aspect-ratio:16/9;max-height:600px}
.show img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity .6s ease}
.show img.on{opacity:1}
.sb{position:absolute;top:50%;transform:translateY(-50%);background:rgba(20,30,38,.7);border:1px solid var(--line);color:var(--lime);font-size:24px;width:48px;height:48px;border-radius:50%;display:flex;align-items:center;justify-content:center;cursor:pointer;z-index:2;backdrop-filter:blur(6px)}
.sb.p{left:14px}.sb.n{right:14px}
.dots{display:flex;gap:4px;justify-content:center;margin-top:12px}
.dots button{width:28px;height:28px;border:0;background:none;cursor:pointer;padding:0;display:flex;align-items:center;justify-content:center}
.dots button:before{content:"";width:8px;height:8px;border-radius:50%;background:rgba(242,238,248,.25)}
.dots button.on:before{background:var(--lime);transform:scale(1.3)}
.cad{display:block;font-family:"Space Mono",monospace;font-size:13px;color:var(--lime);margin:-20px 0 28px}
.mods{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:2px;background:var(--line);border-radius:18px;overflow:hidden}
.mod{background:var(--card);padding:26px 24px}
.mod h4{font-family:"Space Mono",monospace;font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:var(--lime);margin-bottom:10px;font-weight:400}
.mod p{margin:0;font-size:16px;color:var(--mut)}
.price{background:linear-gradient(150deg,#2a2140 0%,var(--card) 70%);border-radius:22px;padding:clamp(28px,4vw,52px);display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:40px}
@media (max-width:760px){.price{grid-template-columns:1fr}}
@media (max-width:900px){.mods{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:560px){.mods{grid-template-columns:1fr}}
.price .nm{display:block;font-family:"Space Mono",monospace;font-size:12px;letter-spacing:.16em;color:var(--lime);margin-bottom:16px}
.price .num{font-size:clamp(44px,5.5vw,68px);font-weight:700;line-height:1;white-space:nowrap}
.price .num span{font-family:"Space Mono",monospace;font-size:16px;color:var(--dim);font-weight:400;margin-left:8px}
.price .cd2{color:var(--dim);font-size:15px;margin-top:12px}
.plist{list-style:none;margin:0 0 28px;padding:0;display:flex;flex-direction:column;gap:10px}
.plist li{font-size:16px;color:var(--mut);display:flex;gap:12px}
.plist li:before{content:"→";color:var(--lime);font-family:"Space Mono",monospace}
.pfoot{font-size:15px;color:var(--dim);margin:20px 0 0;border-top:1px solid var(--line);padding-top:18px}
.pfoot strong{color:var(--ink)}
.fin{text-align:center}
.fin h2{font-size:clamp(36px,5.5vw,72px);margin-bottom:16px}
.fin p{font-size:18px;color:var(--mut);max-width:520px;margin:0 auto}
.fin .btns{justify-content:center}
.fin .alt{margin-top:18px;font-size:15px;color:var(--dim)}
.bd{background:var(--card);border-radius:22px;padding:clamp(28px,4vw,52px);display:grid;grid-template-columns:minmax(0,1fr) auto;gap:32px;align-items:center}
@media (max-width:760px){.bd{grid-template-columns:1fr}}
.bd .free{display:inline-block;background:var(--lime);color:var(--bg);font-family:"Space Mono",monospace;font-weight:700;font-size:11px;letter-spacing:.08em;text-transform:uppercase;padding:5px 11px;border-radius:999px;margin-bottom:16px}
.bd h2{font-size:clamp(26px,3vw,36px);margin-bottom:14px}
.bd p{margin:0;font-size:16px;line-height:1.6;color:var(--mut);max-width:620px}
.bd .line{font-family:"Space Mono",monospace;font-size:13px;color:var(--dim);margin-top:16px}
footer{border-top:1px solid var(--line);padding:28px clamp(20px,4vw,56px);display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:16px;font-size:14px;color:var(--dim)}
footer a{color:var(--dim);text-decoration:none}footer a:hover{color:var(--lime)}
footer nav{gap:12px 22px;font-size:14px;flex-wrap:wrap}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}.eq span{animation:none}.show img{transition:none}}
"""

def page(lang, d):
    e = html.escape
    navlinks = "".join(f'<a class="nl" href="/#{n.lower()}">{n}</a>' for n in d["nav"])
    if lang == "en":
        sw = f'<div class="lang"><span aria-current="true">EN</span><a href="/{d["other"]}" hreflang="hu" lang="hu">HU</a></div>'
    else:
        sw = f'<div class="lang"><a href="/{d["other"]}" hreflang="en" lang="en">EN</a><span aria-current="true">HU</span></div>'
    durs = [1.9,1.4,2.2,1.6,1.3,2.0,1.7,1.5,1.9,2.1,1.6,1.8]; hs=[38,62,48,80,55,90,42,70,58,34,66,46]
    eq = "".join(f'<span style="height:{h}%;animation-duration:{t}s;animation-delay:{(i%5)*.08:.2f}s"></span>' for i,(h,t) in enumerate(zip(hs,durs)))
    stats = "".join(f'<div class="stat"><div class="n">{n}</div><span class="l">{e(l)}</span></div>' for n,l in d["stats"])
    disc = "".join(f'<li><span class="y">{y}</span><span>{t}</span></li>' for y,t in d["disc"])
    tags = "".join(f'<a href="{u}" target="_blank" rel="noopener">{e(t)}</a>' if u else f'<span>{e(t)}</span>' for t,u in d["media"])
    who = "".join(f'<div class="cd"><h3>{e(h)}</h3><p>{e(p)}</p></div>' for h,p in d["who"])
    imgs = "".join(f'<img src="{u}" alt="{e(d["photo_alt"])}"{" class=on" if i==0 else ""} loading="{"eager" if i==0 else "lazy"}">' for i,u in enumerate(PHOTOS))
    dots = "".join(f'<button type="button"{" class=on" if i==0 else ""} data-i="{i}" aria-label="{i+1}. {d["photo_n"]}"></button>' if lang=="hu" else f'<button type="button"{" class=on" if i==0 else ""} data-i="{i}" aria-label="{d["photo_n"]} {i+1}"></button>' for i in range(len(PHOTOS)))
    mods = "".join(f'<div class="mod"><h4>{e(h)}</h4><p>{e(p)}</p></div>' for h,p in d["mods"])
    plist = "".join(f'<li>{e(x)}</li>' for x in d["plist"])
    mail = f'mailto:sam@muzvio.com?subject={d["subj"]}'
    alt_en = "https://muzvio.com/mentoring-en"; alt_hu = "https://muzvio.com/mentoring"
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(d["title"])}</title>
<meta name="description" content="{e(d["desc"])}">
<link rel="canonical" href="{d["url"]}">
<link rel="alternate" hreflang="en" href="{alt_en}">
<link rel="alternate" hreflang="hu" href="{alt_hu}">
<meta property="og:type" content="website">
<meta property="og:url" content="{d["url"]}">
<meta property="og:title" content="{e(d["title"])}">
<meta property="og:description" content="{e(d["desc"])}">
<meta property="og:image" content="https://muzvio.com/og-image.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#141e26">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<header>
<a class="logo" href="/" aria-label="{e(d["back"])}"><img src="/img/logo-muzvio.png" alt="MUZVIO" width="110" height="28"></a>
<nav aria-label="Main">{navlinks}{sw}<a class="pill lime" href="/#tribe">{d["tribe"]}</a></nav>
</header>
<main>
<section class="hero"><div class="wrap hgrid">
<div>
<div class="kick">{e(d["kick"])}</div>
<h1>{d["h1"]}</h1>
<p class="lead muted">{e(d["lead"])}</p>
<div class="btns"><a class="pill lime" href="{mail}">{e(d["apply"])}</a><a class="textlink" href="mailto:sam@muzvio.com?subject={d["subj1"]}">{e(d["single"])} →</a></div>
</div>
<div class="eq" aria-hidden="true">{eq}</div>
</div></section>

<section class="sec"><div class="wrap">
<div class="shead"><div class="kick">{e(d["why_k"])}</div><h2>{e(d["why_h"])}</h2></div>
<p class="cred muted">{e(d["why_p"])}</p>
<div class="tl"><div class="a">{e(d["tag_en"])}</div><div class="b">{e(d["tag_2"])}</div></div>
<div class="stats">{stats}</div>
<a class="proof" href="https://www.beatport.com/artist/muzvio/1056226" target="_blank" rel="noopener">→ {e(d["proof"])}</a>
<ul class="disc">{disc}</ul>
<div class="tags">{tags}</div>
</div></section>

<section class="sec dark"><div class="wrap">
<div class="shead"><div class="kick">{e(d["who_k"])}</div><h2>{e(d["who_h"])}</h2></div>
<div class="cards">{who}</div>
</div></section>

<section class="sec" aria-label="{e(d["photos_k"])}"><div class="wrap">
<div class="kick">{e(d["photos_k"])}</div>
<div class="show" id="show">{imgs}
<button class="sb p" type="button" aria-label="{e(d["prev"])}">&#8249;</button>
<button class="sb n" type="button" aria-label="{e(d["next"])}">&#8250;</button>
</div>
<div class="dots" id="dots">{dots}</div>
</div></section>

<section class="sec dark"><div class="wrap">
<div class="shead"><div class="kick">{e(d["get_k"])}</div><h2>{e(d["get_h"])}</h2></div>
<span class="cad">{e(d["cadence"])}</span>
<div class="mods">{mods}</div>
</div></section>

<section class="sec" id="pricing"><div class="wrap">
<div class="shead"><div class="kick">{e(d["price_k"])}</div><h2>{e(d["price_h"])}</h2></div>
<div class="price">
<div><span class="nm">MUZVIO PRODUCER MENTORING</span><div class="num">{d["price"]}<span>{d["per"]}</span></div><div class="cd2">{e(d["cadence"])}</div></div>
<div><ul class="plist">{plist}</ul><a class="pill lime" href="{mail}">{e(d["apply2"])}</a><p class="pfoot">{d["pfoot"]}</p></div>
</div>
</div></section>

<section class="sec dark fin" id="cta"><div class="wrap">
<h2>{e(d["fin_h"])}</h2>
<p>{e(d["fin_p"])}</p>
<div class="btns"><a class="pill lime" href="{mail}">{e(d["fin_b"])}</a></div>
<p class="alt">{e(d["or_ig"])} <a href="https://www.instagram.com/muzvio/" target="_blank" rel="noopener">@muzvio</a> · sam@muzvio.com</p>
</div></section>

<section class="sec"><div class="wrap">
<div class="bd">
<div><span class="free">{e(d["bd_tag"])}</span><h2>{e(d["bd_h"])}</h2><p>{e(d["bd_p"])}</p><div class="line">{e(d["bd_line"])}</div></div>
<a class="pill ghost" href="https://beat-doctor.com/" target="_blank" rel="noopener">{e(d["bd_b"])}</a>
</div>
</div></section>
</main>
<footer>
<span>© 2026 MUZVIO</span>
<nav aria-label="Footer"><a href="/">muzvio.com</a><a href="https://www.instagram.com/muzvio/">Instagram</a><a href="https://open.spotify.com/artist/4gXrxhuALLB3iqkmfM5iqs">Spotify</a><a href="https://www.beatport.com/artist/muzvio/1056226">Beatport</a><a href="https://resona.muzvio.com/">RESONA</a></nav>
</footer>
<script>
(function(){{
var imgs=document.querySelectorAll('#show img'),dots=document.querySelectorAll('#dots button'),i=0,t;
var still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function go(n){{imgs[i].classList.remove('on');dots[i].classList.remove('on');i=(n+imgs.length)%imgs.length;imgs[i].classList.add('on');dots[i].classList.add('on');arm()}}
function arm(){{clearInterval(t);if(!still)t=setInterval(function(){{go(i+1)}},4500)}}
document.querySelector('#show .p').addEventListener('click',function(){{go(i-1)}});
document.querySelector('#show .n').addEventListener('click',function(){{go(i+1)}});
dots.forEach(function(b){{b.addEventListener('click',function(){{go(+b.dataset.i)}})}});
arm();
}})();
</script>
</body>
</html>
"""

for lang, d in L.items():
    open(f"{OUT}/{d['file']}", "w").write(page(lang, d))
    print("wrote", d["file"])
