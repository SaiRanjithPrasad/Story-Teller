"""Shiva Katha - Episode 1 "The Naming" -> index.html (1080x1920, 30fps, ~51s).
Needs: assets/timing.json (make_audio.py), assets/voice.wav, assets/music.wav, assets/shiva_calm.png
Run: python3 build_episode.py
Safe area for Shorts/Reels: x 60-960, y 270-1440 (captions at top:1215)."""
import json, os, random, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + "/../lib")
from spiritual import *

T = json.load(open(HERE + "/assets/timing.json"))
OFFSET, TOTAL = T["offset"], T["total"]
L = T["lines"]
norm = lambda x: re.sub(r"[^a-z]", "", x.lower())

def wt(li, text, occ=0):
    """start time of the occ-th word in line li whose normalised text == text"""
    hits = [w for w in L[li]["words"] if norm(w["w"]) == norm(text)]
    return hits[occ]["s"]

mid = lambda a, b: round((a + b) / 2, 2)
B = [OFFSET] + [mid(L[i]["end"], L[i + 1]["start"]) for i in range(5)] + [TOTAL]
sc_t = {f"s{i + 1}": (B[i], B[i + 1]) for i in range(6)}

def dust(cls, n, seed, y0=1500, y1=300):
    r = random.Random(seed)
    return "".join(f'<circle class="{cls}" cx="{r.randint(60, 1020)}" cy="{r.randint(y1, y0)}" r="{r.choice([2, 3, 4])}" fill="#ffd77a" opacity=".0"/>' for _ in range(n))

def svg(inner):
    return f'<svg class="art" width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">{inner}</svg>'

def band(pid, top, scale=1.0):
    return (f'<div id="{pid}" class="band" style="top:{top}px"><img src="assets/shiva_calm.png" alt="" style="width:{int(1080 * scale)}px"/></div>')

scenes = []
def add(sid, inner, extra=""):
    a, b = sc_t[sid]
    scenes.append(dict(id=sid, a=a, b=b, html=f'<div class="cam">{svg(inner)}{extra}</div>'))

NAMES = ["RUDRA", "BHAVA", "SHARVA", "ISHANA", "PASHUPATI", "BHIMA", "UGRA", "MAHADEVA"]

# S1  hook: full-body Shiva on Kailash (supplied art)
add("s1", cosmos(3, (540, 900, 700)) + dust("d1", 18, 1) + f'''
 <g font-family="Georgia,serif" text-anchor="middle" fill="url(#g-gold)" id="s1-title">
  <text x="540" y="345" font-size="86" font-weight="700" letter-spacing="6">WHO WERE SHIVA'S</text>
  <text x="540" y="445" font-size="104" font-weight="700" letter-spacing="8">PARENTS?</text></g>''',
    '<div id="s1-img" class="hero" style="top:430px"><img src="assets/shiva_standing.png" alt=""/></div><div class="shade" data-layout-ignore></div>')

# S2  Brahma longs for a son; a radiant child appears (supplied art)
add("s2", cosmos(4, (540, 700, 620)) + dust("d2", 22, 2) + f'''
 <circle cx="540" cy="700" r="520" fill="url(#g-halo)" opacity=".55"/>
 <circle id="s2-glow" cx="540" cy="1000" r="260" fill="url(#g-halo)" opacity="0"/>''',
    '<div id="s2-brahma" class="sprite" style="left:210px;top:230px;width:660px"><img src="assets/brahma_cut.png" alt=""/></div>'
    '<div id="s2-child" class="sprite" style="left:420px;top:830px;width:240px"><img src="assets/child_02.png" alt=""/></div>')

# S3  the child weeps and asks for a name (supplied art + animated tears/mouth)
add("s3", cosmos(5, (540, 700, 640)) + dust("d3", 16, 3) + f'''
 <circle cx="540" cy="760" r="520" fill="url(#g-halo)" opacity=".5"/>
 <g id="s3-name" font-family="Georgia,serif" text-anchor="middle"><text x="540" y="345" font-size="100" font-weight="700" letter-spacing="14" fill="url(#g-gold)">RUDRA</text></g>''',
    '<div id="s3-child" class="sprite" style="left:310px;top:470px;width:460px"><img src="assets/child_02.png" alt=""/>'
    '<div class="mouth"></div><div class="tear tl"></div><div class="tear tr"></div>'
    '<svg class="moon" viewBox="0 0 100 100"><path d="M62 8 A42 42 0 1 0 92 70 A32 32 0 1 1 62 8Z" fill="#eaf1ff" stroke="#e8b04a" stroke-width="3"/></svg></div>')

# S4  eight names -> Mahadeva
rows = "".join(f'<text id="n{i}" x="540" y="{410 + i * 98}" text-anchor="middle" font-family="Georgia,serif" font-weight="700" font-size="{96 if i == 7 else 64}" letter-spacing="{10 if i < 7 else 14}" fill="url(#g-gold)" opacity="{1 if i == 0 else 0}">{n}</text>' for i, n in enumerate(NAMES))
add("s4", cosmos(6, (540, 760, 700)) + dust("d4", 20, 4) + f'''
 <circle cx="540" cy="760" r="420" fill="url(#g-halo)" opacity=".35"/>
 <g id="s4-shiva" opacity=".55"><g id="s4-mandala">{mandala(540, 760, 400)}</g></g>
 <rect x="150" y="330" width="780" height="810" rx="40" fill="#05060f" opacity=".42"/>
 <circle id="s4-flash" cx="540" cy="1080" r="40" fill="url(#g-halo)" opacity="0"/>
 {rows}''')

# S5  beginningless pillar of light
st = "".join(f'<rect class="s5l" x="{random.Random(i).randint(300, 780)}" y="{random.Random(i + 40).randint(200, 1400)}" width="4" height="{random.Random(i + 9).randint(40, 110)}" rx="2" fill="#ffe7a0" opacity=".0"/>' for i in range(26))
add("s5", cosmos(7, (540, 700, 560)) + f'''
 <rect id="s5-wide" x="330" y="-60" width="420" height="2100" fill="url(#g-pillar)" opacity=".35"/>
 <rect id="s5-pillar" x="450" y="-60" width="180" height="2100" fill="url(#g-pillar)"/>
 <circle cx="540" cy="780" r="260" fill="url(#g-halo)"/>
 <text id="s5-om" x="540" y="900" text-anchor="middle" font-size="300" fill="#fff6dc" stroke="{GOLD}" stroke-width="3" font-family="'Devanagari Sangam MN','Kohinoor Devanagari',serif">&#x0950;</text>{st}''')

# S6  closing card
add("s6", cosmos(8, (540, 900, 700)) + dust("d6", 18, 6) + f'''
 <g font-family="Georgia,serif" text-anchor="middle" id="s6-title">
  <text x="540" y="345" font-size="112" font-weight="700" letter-spacing="10" fill="url(#g-gold)">SHIVA KATHA</text>
  <text x="540" y="425" font-size="42" letter-spacing="10" fill="#fff" opacity=".9">EPISODE 1 &#183; THE NAMING</text></g>
 <text id="s6-next" x="540" y="1405" text-anchor="middle" font-family="Georgia,serif" font-size="36" letter-spacing="8" fill="{GOLD}">NEXT &#183; SATI &amp; DAKSHA</text>''',
    '<div id="s6-img" class="hero" style="top:470px"><img src="assets/shiva_standing.png" alt=""/></div><div class="shade" data-layout-ignore></div>')

# ------------------------------------------------------------------ captions (sentence chunks, gold keywords)
KEY = {"brahma", "vishnu", "purana", "shiva", "shivas", "rudra", "bhava", "sharva", "ishana", "pashupati", "bhima", "ugra", "mahadeva",
       "lord", "scriptures", "parents", "devotees", "beginningless", "endless", "selfmanifest", "name", "weep", "weeps", "child", "truth"}
chunks = []
for li, ln in enumerate(L):
    cur = []
    def flush():
        global cur
        if cur: chunks.append(cur); cur = []
    for w in ln["words"]:
        cur.append(w)
        if re.search(r"[.?!]$", w["w"]) or (re.search(r",$", w["w"]) and len(cur) >= 4) or len(cur) >= 7: flush()
    flush()
caps_html, caps_js = [], []
for i, c in enumerate(chunks):
    s0 = c[0]["s"]; nxt = chunks[i + 1][0]["s"] if i + 1 < len(chunks) else TOTAL
    s1 = min(nxt, c[-1]["e"] + 0.7); s1 = max(s1, s0 + .5)
    txt = " ".join(f'<b class="hl">{w["w"]}</b>' if norm(w["w"]) in KEY else w["w"] for w in c)
    caps_html.append(f'<div id="c{i}" class="clip cap" data-start="{s0:.2f}" data-duration="{s1 - s0:.2f}" data-track-index="5"><span>{txt}</span></div>')
    caps_js.append(f'tl.fromTo("#c{i} span",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.18,ease:"power2.out"}},{s0:.2f});')

# ------------------------------------------------------------------ motion
js = []
for sid, (a, b) in sc_t.items():
    js.append(f'tl.fromTo("#{sid} .cam",{{scale:1,transformOrigin:"50% 50%"}},{{scale:1.06,duration:{b - a:.2f},ease:"none"}},{a:.2f});')
    js.append(f'gsap.set("#{sid} .d{sid[1]}",{{opacity:0}});')
    js.append(f'document.querySelectorAll("#{sid} .d{sid[1]}").forEach((el,i)=>{{tl.fromTo(el,{{y:0,opacity:0}},{{y:-260-(i%5)*40,opacity:.9,duration:2.4+(i%4)*.4,ease:"sine.inOut",yoyo:true,repeat:{int((b - a) / 4.8) + 1}}},{a:.2f}+(i*.19)%2);}});')
# S0 disclaimer handled in html; fade out
js.append(f'tl.to("#s0",{{opacity:0,duration:.35}},{OFFSET - .4});')
# S1
a1, b1 = sc_t["s1"]
js += [f'gsap.set("#s1-title",{{opacity:0}});tl.to("#s1-title",{{opacity:1,duration:.9,ease:"power2.out"}},{a1 + .2:.2f});',
       f'gsap.set("#s1-img",{{opacity:0}});tl.to("#s1-img",{{opacity:1,duration:1.0}},{a1:.2f});',
       f'tl.fromTo("#s1-img img",{{scale:1,y:0,transformOrigin:"50% 22%"}},{{scale:1.16,y:-30,duration:{b1 - a1:.2f},ease:"none"}},{a1:.2f});']
# S2
a2, b2 = sc_t["s2"]; tc = wt(1, "child")
js += [f'gsap.set("#s2-brahma",{{opacity:0,y:40}});tl.to("#s2-brahma",{{opacity:1,y:0,duration:1.0,ease:"power2.out"}},{a2:.2f});',
       f'tl.to("#s2-glow",{{opacity:.55,duration:{max(tc - wt(1, "longs"), .6):.2f},ease:"sine.in"}},{wt(1, "longs"):.2f});',
       f'gsap.set("#s2-child",{{opacity:0,scale:.05,transformOrigin:"50% 100%"}});',
       f'tl.to("#s2-child",{{opacity:1,scale:1,duration:.9,ease:"back.out(1.6)"}},{tc:.2f});',
       f'tl.to("#s2-glow",{{opacity:1,scale:1.5,svgOrigin:"540 1000",duration:.6,yoyo:true,repeat:1}},{tc:.2f});']
# S3
a3, b3 = sc_t["s3"]; tr = wt(2, "Rudra"); nrep = int((b3 - a3) / 1.0)
js += [f'gsap.set("#s3-name",{{opacity:0}});tl.to("#s3-name",{{opacity:1,duration:.5}},{tr:.2f});',
       f'gsap.set("#s3-child",{{opacity:0}});tl.to("#s3-child",{{opacity:1,duration:.7}},{a3:.2f});',
       f'tl.to("#s3-child",{{scale:1.02,transformOrigin:"50% 80%",duration:.5,yoyo:true,repeat:{nrep},ease:"sine.inOut"}},{a3 + .7:.2f});',
       f'tl.fromTo("#s3 .tear",{{y:0,opacity:1}},{{y:150,opacity:0,duration:.9,ease:"power1.in",repeat:{nrep}}},{a3:.2f});',
       f'tl.fromTo("#s3 .mouth",{{scaleY:.8}},{{scaleY:1.2,duration:.3,yoyo:true,repeat:{nrep * 3},ease:"sine.inOut"}},{a3:.2f});']
# S4
a4, b4 = sc_t["s4"]
ids = {1: "Bhava", 2: "Sharva", 3: "Ishana", 4: "Pashupati", 5: "Bhima", 6: "Ugra", 7: "Mahadeva"}
js.append('gsap.set("#s4-flash",{svgOrigin:"540 1080"});')
js.append(f'tl.to("#s4-mandala",{{rotation:50,svgOrigin:"540 760",duration:{b4 - a4:.2f},ease:"none"}},{a4:.2f});')
for i, nm in ids.items():
    t = wt(3, nm)
    js.append(f'tl.fromTo("#n{i}",{{opacity:0,scale:.7,svgOrigin:"540 {410 + i * 98}"}},{{opacity:1,scale:1,svgOrigin:"540 {410 + i * 98}",duration:.35,ease:"back.out(2)"}},{t:.2f});')
    if i == 7:
        js.append(f'tl.to("#s4-shiva",{{opacity:1,duration:1.2}},{t:.2f});')
        js.append(f'tl.fromTo("#s4-flash",{{opacity:0,scale:.2}},{{opacity:1,scale:14,duration:1.0,ease:"power2.out"}},{t:.2f});tl.to("#s4-flash",{{opacity:0,duration:.8}},{t + 1.0:.2f});')
js.append(f'tl.to("#n0,#n1,#n2,#n3,#n4,#n5,#n6",{{opacity:.55,duration:.6}},{wt(3, "Mahadeva"):.2f});')
# S5
a5, b5 = sc_t["s5"]
js += [f'gsap.set("#s5-om",{{opacity:0}});tl.to("#s5-om",{{opacity:1,duration:1.0}},{a5 + .4:.2f});',
       f'tl.fromTo("#s5-pillar",{{scaleX:.2,svgOrigin:"540 700",opacity:.2}},{{scaleX:1,svgOrigin:"540 700",opacity:1,duration:1.4,ease:"power2.out"}},{a5:.2f});']
for w in ("Beginningless", "Endless", "self-manifest."):
    t = [x for x in L[4]["words"] if norm(x["w"]) == norm(w)][0]["s"]
    js.append(f'tl.fromTo("#s5-wide",{{scaleX:1,svgOrigin:"540 700"}},{{scaleX:1.35,svgOrigin:"540 700",duration:.5,yoyo:true,repeat:1,ease:"sine.inOut"}},{t:.2f});')
js.append(f'document.querySelectorAll("#s5 .s5l").forEach((el,i)=>{{tl.fromTo(el,{{y:0,opacity:0}},{{y:-700,opacity:.9,duration:1.8+(i%5)*.3,ease:"power1.in",repeat:{int((b5 - a5) / 2.2)}}},{a5:.2f}+(i*.11)%1.6);}});')
# S6
a6, b6 = sc_t["s6"]
js += [f'gsap.set("#s6-title,#s6-next",{{opacity:0}});tl.to("#s6-title",{{opacity:1,duration:.9}},{a6 + .5:.2f});tl.to("#s6-next",{{opacity:1,duration:.8}},{a6 + 1.6:.2f});',
       f'tl.fromTo("#s6-img img",{{scale:1.16,y:-30,transformOrigin:"50% 22%"}},{{scale:1.0,y:0,duration:{b6 - a6:.2f},ease:"none"}},{a6:.2f});',
       f'gsap.set("#s6-img",{{opacity:0}});tl.to("#s6-img",{{opacity:1,duration:.9}},{a6:.2f});']

# ------------------------------------------------------------------ html
scene_html = "\n".join(f'<div id="{s["id"]}" class="clip scene" data-start="{s["a"]:.2f}" data-duration="{s["b"] - s["a"]:.2f}" data-track-index="1" style="z-index:{i + 2}">{s["html"]}</div>' for i, s in enumerate(scenes))
disclaimer = f'''<div id="s0" class="clip" data-start="0" data-duration="{OFFSET}" data-track-index="2" style="position:absolute;inset:0;z-index:40;background:#000;display:flex;align-items:center;justify-content:center">
 <p style="width:800px;text-align:center;color:#fff;font-family:Georgia,serif;font-size:40px;line-height:1.5;letter-spacing:1px">A devotional retelling inspired by the Puranas.<br/>Accounts of Shiva's origin differ across scriptures and traditions.</p></div>'''

html = f'''<!doctype html>
<html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width={W}, height={H}"/>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#000}}
#root{{position:relative;width:{W}px;height:{H}px;overflow:hidden;font-family:Georgia,"Times New Roman",serif}}
.scene{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;overflow:hidden;background:#04050d}}
.cam{{position:absolute;left:0;top:0;width:{W}px;height:{H}px}}
.art{{position:absolute;left:0;top:0}}
.hero{{position:absolute;left:0;width:{W}px;height:1440px;overflow:hidden;-webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 16%,#000 86%,transparent 100%);mask-image:linear-gradient(to bottom,transparent 0,#000 16%,#000 86%,transparent 100%)}}
.hero img{{display:block;width:{W}px;height:1440px}}
.sprite{{position:absolute}}
.sprite img{{display:block;width:100%;height:auto;filter:drop-shadow(0 0 40px rgba(232,176,74,.35))}}
.mouth{{position:absolute;left:43.5%;top:50.5%;width:14%;height:7%;border-radius:50%;background:#3a0d1a;box-shadow:inset 0 -10px 0 #d8566e;transform-origin:50% 0}}
.tear{{position:absolute;top:45%;width:4.4%;height:7.5%;border-radius:50% 50% 50% 50%/62% 62% 38% 38%;background:#9fd6ff;border:2px solid #e8f6ff}}
.tear.tl{{left:35.5%}}.tear.tr{{left:66.5%}}
.shade{{position:absolute;left:0;top:1120px;width:{W}px;height:340px;background:linear-gradient(to bottom,rgba(0,0,0,0),rgba(2,3,12,.62) 35%,rgba(2,3,12,.62) 70%,rgba(0,0,0,0))}}
.moon{{position:absolute;left:40%;top:-9%;width:22%;height:auto}}
.band{{position:absolute;left:0;width:{W}px;height:590px;overflow:hidden;-webkit-mask-image:linear-gradient(to bottom,transparent 0,#000 20%,#000 80%,transparent 100%);mask-image:linear-gradient(to bottom,transparent 0,#000 20%,#000 80%,transparent 100%)}}
.band img{{display:block;margin:0 auto;height:auto}}
#vignette{{position:absolute;inset:0;z-index:50;pointer-events:none;background:radial-gradient(ellipse at 50% 45%,rgba(0,0,0,0) 50%,rgba(0,0,0,.55) 100%)}}
.cap{{position:absolute;left:70px;top:1215px;width:940px;height:160px;z-index:60;display:flex;align-items:center;justify-content:center;pointer-events:none}}
.cap span{{display:inline-block;text-align:center;font-family:Georgia,"Times New Roman",serif;font-size:58px;line-height:1.22;letter-spacing:1px;color:#fff;text-shadow:0 3px 0 rgba(0,0,0,.9),0 0 18px rgba(0,0,0,.95),2px 2px 0 #000,-2px 2px 0 #000}}
.cap b.hl{{color:#f6d34a;font-weight:700}}
</style></head>
<body>
<svg width="0" height="0" style="position:absolute">{DEFS}</svg>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}" data-fps="30">
<audio id="voice" src="assets/voice.wav" data-start="0" data-duration="{TOTAL}" data-volume="1" data-has-audio="true"></audio>
<audio id="music" src="assets/music.wav" data-start="0" data-duration="{TOTAL}" data-volume="0.32" data-fade-in="1.5" data-fade-out="3" data-has-audio="true"></audio>
{scene_html}
{disclaimer}
<div id="vignette" data-layout-ignore class="clip" data-start="0" data-duration="{TOTAL}"></div>
{chr(10).join(caps_html)}
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
{chr(10).join(caps_js)}
window.__timelines["main"] = tl;
tl.seek(0);
</script></body></html>'''
open(HERE + "/index.html", "w").write(html)
print("index.html:", len(html) // 1024, "KB;", {k: (round(a, 1), round(b, 1)) for k, (a, b) in sc_t.items()}, len(chunks), "caption chunks")
