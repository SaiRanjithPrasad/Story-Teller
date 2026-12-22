"""Shiva Katha - Episode 2 "The Pillar of Fire" -> index.html (1080x1920, 30fps).
Needs assets/: timing.json voice.wav music.wav brahma_cut.png shiva_standing.png.   Run: python3 build_episode.py
Safe area: x 60-960, y 270-1440; captions at top:1215."""
import json, os, random, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + "/../lib")
from spiritual import *

T = json.load(open(HERE + "/assets/timing.json"))
OFFSET, TOTAL, L = T["offset"], T["total"], T["lines"]
norm = lambda x: re.sub(r"[^a-z]", "", x.lower())
def wt(li, text, occ=0):
    return [w for w in L[li]["words"] if norm(w["w"]) == norm(text)][occ]["s"]
mid = lambda a, b: round((a + b) / 2, 2)
B = [OFFSET] + [mid(L[i]["end"], L[i + 1]["start"]) for i in range(7)] + [TOTAL]
sc_t = {f"s{i + 1}": (B[i], B[i + 1]) for i in range(8)}

def dust(cls, n, seed, col="#ffb86b"):
    r = random.Random(seed)
    return "".join(f'<circle class="{cls}" cx="{r.randint(60, 1020)}" cy="{r.randint(300, 1500)}" r="{r.choice([2, 3, 4])}" fill="{col}" opacity="0"/>' for _ in range(n))
def svg(inner): return f'<svg class="art" width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">{inner}</svg>'
scenes = []
def add(sid, inner, extra=""):
    a, b = sc_t[sid]; sh = '<div class="shade" data-layout-ignore></div>' if sid in ("s2", "s3", "s4", "s5", "s7") else ""
    scenes.append(dict(id=sid, a=a, b=b, html=f'<div class="cam">{svg(inner)}{extra}{sh}</div>'))
def fire_bg(seed, glow=(540, 800, 760)):
    return f'<rect width="{W}" height="{H}" fill="#0a0212"/><rect width="{W}" height="{H}" fill="url(#g-cosmos)" opacity=".55"/><circle cx="{glow[0]}" cy="{glow[1]}" r="{glow[2]}" fill="url(#g-halo)" opacity=".55"/>{stars(90, seed)}'
SIL = 'class="sil"'
TITLE = lambda a, b, y1=345, y2=445: f'<g font-family="Georgia,serif" text-anchor="middle" fill="url(#g-gold)"><text x="540" y="{y1}" font-size="92" font-weight="700" letter-spacing="8">{a}</text><text x="540" y="{y2}" font-size="104" font-weight="700" letter-spacing="8">{b}</text></g>'

# S1 the argument
add("s1", cosmos(11, (540, 800, 700)) + dust("d1", 18, 1, "#ffd77a") + f'''
 <g id="s1-title">{TITLE("WHO IS", "SUPREME?")}</g>
 <g id="s1-clash"><circle cx="540" cy="900" r="40" fill="none" stroke="{GOLD}" stroke-width="5"/><circle cx="540" cy="900" r="40" fill="none" stroke="#ff7a3a" stroke-width="4"/></g>
 <g id="s1-vishnu">{place("s1-v", 600, 480, 1.18, vishnu_sil())}</g>''',
    '<div id="s1-brahma" class="sprite" style="left:-70px;top:470px;width:640px"><img src="assets/brahma_cut.png" alt=""/></div>')

# S2 the pillar of fire splits the sky
crack = "".join(f'<path class="crack" d="M{540 + dx * 110} {y} l{dx * 70} 90 l{-dx * 30} 90 l{dx * 90} 80" stroke="#fff4c8" stroke-width="5" fill="none" opacity="0"/>' for dx in (-1, 1) for y in (260, 700, 1100))
add("s2", fire_bg(12) + dust("d2", 26, 2) + f'''
 {fire_pillar("s2-p", 540, 230)}{crack}
 <circle id="s2-ring" cx="540" cy="800" r="60" fill="none" stroke="#fff4c8" stroke-width="10" opacity="0"/>
 {place("s2-v", 150, 880, .34, vishnu_sil())}''',
    f'<div id="s2-brahma" class="sprite" style="left:760px;top:900px;width:200px"><img src="assets/brahma_cut.png" alt="" {SIL}/></div>')

# S3 the voice
rings = "".join(f'<circle class="vr" cx="540" cy="760" r="120" fill="none" stroke="{GOLD}" stroke-width="5" opacity="0"/>' for _ in range(4))
add("s3", fire_bg(13) + dust("d3", 22, 3, "#ffd77a") + f'''
 {fire_pillar("s3-p", 540, 200)}{rings}
 <text id="s3-om" x="540" y="860" text-anchor="middle" font-size="260" fill="#fff6dc" stroke="{GOLD}" stroke-width="3" font-family="'Devanagari Sangam MN','Kohinoor Devanagari',serif" opacity="0">&#x0950;</text>''')

# S4 boar down, swan up
add("s4", fire_bg(14, (540, 900, 800)) + dust("d4", 30, 4, "#ffd77a") + f'''
 {fire_pillar("s4-p", 540, 200)}
 <g id="s4-boar">{place("s4-b", 240, 760, .56, boar())}</g>
 <g id="s4-swan">{place("s4-s", 600, 860, .6, swan())}</g>''')

# S5 Vishnu humbled
add("s5", fire_bg(15, (540, 760, 700)) + dust("d5", 20, 5, "#ffd77a") + f'''
 <g style="opacity:.8">{fire_pillar("s5-p", 540, 210)}</g>
 <circle cx="540" cy="760" r="480" fill="url(#g-violet)" opacity=".5"/>
 <g id="s5-vishnu">{place("s5-v", 232, 240, 1.4, vishnu_sil("bow"))}</g>''')

# S6 Brahma lies, ketaki swears
add("s6", fire_bg(16, (540, 760, 700)) + dust("d6", 18, 6) + f'''
 <circle id="s6-red" cx="400" cy="780" r="420" fill="#d62a2a" opacity="0"/>
 <g style="opacity:.55">{fire_pillar("s6-p", 880, 150)}</g>
 <g id="s6-flower">{place("s6-f", 680, 760, .78, ketaki())}</g>''',
    '<div id="s6-brahma" class="sprite" style="left:-20px;top:300px;width:700px"><img src="assets/brahma_cut.png" alt=""/></div>')

# S7 Shiva emerges
add("s7", fire_bg(17, (540, 760, 800)) + dust("d7", 26, 7, "#ffd77a") + f'''
 {fire_pillar("s7-p", 540, 330)}
 <circle id="s7-aura" cx="540" cy="900" r="500" fill="url(#g-halo)" opacity="0"/>
 <rect id="s7-flash" width="{W}" height="{H}" fill="#fff6dc" opacity="0"/>''',
    '<div id="s7-shiva" class="arch" style="top:330px"><img src="assets/shiva_standing.png" alt=""/></div>')

# S8 banned flower -> the Linga; title card
add("s8", cosmos(18, (540, 860, 700)) + dust("d8", 20, 8, "#ffd77a") + f'''
 <g id="s8-ban"><g style="opacity:1">{place("s8-k", 380, 520, .88, ketaki())}</g>
  <circle cx="540" cy="730" r="230" fill="none" stroke="#d62a2a" stroke-width="22"/><path d="M380 568 L700 892" stroke="#d62a2a" stroke-width="22" stroke-linecap="round"/></g>
 <g id="s8-linga"><rect x="440" y="-60" width="200" height="2100" fill="url(#g-pillar)" opacity=".8"/>
  <circle cx="540" cy="900" r="420" fill="url(#g-halo)"/>{place("s8-l", 360, 480, 1.0, linga())}</g>
 <g id="s8-title" font-family="Georgia,serif" text-anchor="middle">
  <text x="540" y="345" font-size="104" font-weight="700" letter-spacing="10" fill="url(#g-gold)">SHIVA KATHA</text>
  <text x="540" y="425" font-size="40" letter-spacing="9" fill="#fff" opacity=".92">EPISODE 2 &#183; THE PILLAR OF FIRE</text></g>
 <text id="s8-next" x="540" y="1405" text-anchor="middle" font-family="Georgia,serif" font-size="36" letter-spacing="8" fill="{GOLD}">NEXT &#183; SATI &amp; DAKSHA</text>''')

# ---------------------------------------------------------------- captions
KEY = {"brahma", "vishnu", "shiva", "pillar", "fire", "supreme", "boar", "swan", "ketaki", "lied", "lie", "truth", "voice", "end", "flame", "cursed", "banned", "honesty", "humbled"}
chunks = []
for ln in L:
    cur = []
    for w in ln["words"]:
        cur.append(w)
        if re.search(r"[.?!:]$", w["w"]) or (re.search(r",$", w["w"]) and len(cur) >= 4) or len(cur) >= 7: chunks.append(cur); cur = []
    if cur: chunks.append(cur)
caps_html, caps_js = [], []
for i, c in enumerate(chunks):
    s0 = c[0]["s"]; nxt = chunks[i + 1][0]["s"] if i + 1 < len(chunks) else TOTAL
    s1 = max(min(nxt, c[-1]["e"] + 0.7), s0 + .5)
    txt = " ".join(f'<b class="hl">{w["w"]}</b>' if norm(w["w"]) in KEY else w["w"] for w in c)
    caps_html.append(f'<div id="c{i}" class="clip cap" data-start="{s0:.2f}" data-duration="{s1 - s0:.2f}" data-track-index="5"><span>{txt}</span></div>')
    caps_js.append(f'tl.fromTo("#c{i} span",{{opacity:0,y:10}},{{opacity:1,y:0,duration:.18,ease:"power2.out"}},{s0:.2f});')

# ---------------------------------------------------------------- motion
js = []
def flicker(pid, a, b):
    n = int((b - a) / .22)
    js.append(f'tl.to("#{pid}-o",{{scaleX:1.07,svgOrigin:"540 0",duration:.22,yoyo:true,repeat:{n},ease:"sine.inOut"}},{a:.2f});')
    js.append(f'tl.to("#{pid}-m",{{scaleX:.9,svgOrigin:"540 0",duration:.17,yoyo:true,repeat:{int((b - a) / .17)},ease:"sine.inOut"}},{a:.2f});')
    js.append(f'tl.to("#{pid}-c",{{scaleX:1.2,svgOrigin:"540 0",duration:.13,yoyo:true,repeat:{int((b - a) / .13)},ease:"sine.inOut"}},{a:.2f});')
for sid, (a, b) in sc_t.items():
    js.append(f'tl.fromTo("#{sid} .cam",{{scale:1,transformOrigin:"50% 50%"}},{{scale:1.06,duration:{b - a:.2f},ease:"none"}},{a:.2f});')
    js.append(f'document.querySelectorAll("#{sid} .d{sid[1]}").forEach((el,i)=>{{gsap.set(el,{{opacity:0}});tl.fromTo(el,{{y:0,opacity:0}},{{y:-300-(i%5)*50,opacity:.9,duration:2.2+(i%4)*.4,ease:"sine.inOut",yoyo:true,repeat:{int((b - a) / 4.4) + 1}}},{a:.2f}+(i*.17)%2);}});')
js.append(f'tl.to("#s0",{{opacity:0,duration:.35}},{OFFSET - .4});')
# S1
a, b = sc_t["s1"]; tg = wt(0, "argued")
js += [f'gsap.set("#s1-title",{{opacity:0}});tl.to("#s1-title",{{opacity:1,duration:.8}},{a + .2:.2f});',
       f'gsap.set("#s1-brahma",{{opacity:0,x:-80}});tl.to("#s1-brahma",{{opacity:1,x:0,duration:.9,ease:"power2.out"}},{a:.2f});',
       f'gsap.set("#s1-vishnu",{{opacity:0,x:80}});tl.to("#s1-vishnu",{{opacity:1,x:0,duration:.9,ease:"power2.out"}},{a:.2f});',
       f'gsap.set("#s1-clash",{{opacity:0}});tl.fromTo("#s1-clash",{{opacity:1,scale:.3,svgOrigin:"540 900"}},{{opacity:0,scale:7,svgOrigin:"540 900",duration:1.2,ease:"power2.out",repeat:2}},{tg:.2f});']
# S2
a, b = sc_t["s2"]; ts = wt(1, "split")
flicker("s2-p", a, b)
js += [f'gsap.set("#s2-p",{{opacity:0}});tl.fromTo("#s2-p",{{opacity:0,scaleX:.1,svgOrigin:"540 0"}},{{opacity:1,scaleX:1,svgOrigin:"540 0",duration:.7,ease:"power4.out"}},{a:.2f});',
       f'gsap.set("#s2-ring",{{opacity:0}});tl.fromTo("#s2-ring",{{opacity:1,scale:.2,svgOrigin:"540 800"}},{{opacity:0,scale:14,svgOrigin:"540 800",duration:1.1,ease:"power2.out"}},{a:.2f});',
       f'tl.to("#s2 .crack",{{opacity:1,duration:.15,stagger:.05}},{ts:.2f});',
       f'tl.fromTo("#s2-brahma,#s2-v",{{opacity:0}},{{opacity:1,duration:.6}},{a + .5:.2f});']
# S3
a, b = sc_t["s3"]; tv = wt(2, "voice")
flicker("s3-p", a, b)
js += [f'document.querySelectorAll("#s3 .vr").forEach((el,i)=>{{tl.fromTo(el,{{opacity:.9,scale:.4,svgOrigin:"540 760"}},{{opacity:0,scale:6,svgOrigin:"540 760",duration:1.8,ease:"power1.out"}},{tv:.2f}+i*.55);}});',
       f'tl.to("#s3-om",{{opacity:1,duration:.8}},{tv:.2f});']
# S4
a, b = sc_t["s4"]; tb = wt(3, "boar"); tw = wt(3, "swan")
flicker("s4-p", a, b)
js += [f'gsap.set("#s4-boar",{{opacity:0}});tl.set("#s4-boar",{{opacity:1}},{tb - .1:.2f});',
       f'tl.fromTo("#s4-boar",{{rotation:68,x:0,y:0,svgOrigin:"510 900"}},{{rotation:68,x:-30,y:1500,svgOrigin:"510 900",duration:{b - tb + .6:.2f},ease:"power1.in"}},{tb - .1:.2f});',
       f'gsap.set("#s4-swan",{{opacity:0}});tl.set("#s4-swan",{{opacity:1}},{tw - .1:.2f});',
       f'tl.fromTo("#s4-swan",{{rotation:-62,x:0,y:0,svgOrigin:"880 1000"}},{{rotation:-62,x:60,y:-1500,svgOrigin:"880 1000",duration:{b - tw + .8:.2f},ease:"power1.in"}},{tw - .1:.2f});']
# S5
a, b = sc_t["s5"]; th = wt(4, "humbled")
flicker("s5-p", a, b)
js += [f'gsap.set("#s5-vishnu",{{opacity:0,y:40}});tl.to("#s5-vishnu",{{opacity:1,y:0,duration:.9,ease:"power2.out"}},{a:.2f});',
       f'tl.to("#s5-vishnu",{{rotation:5,svgOrigin:"540 1300",duration:1.1,ease:"sine.inOut"}},{th:.2f});']
# S6
a, b = sc_t["s6"]; tl_ = wt(5, "lied"); tk = wt(5, "ketaki")
flicker("s6-p", a, b)
js += [f'gsap.set("#s6-brahma",{{opacity:0,x:-60}});tl.to("#s6-brahma",{{opacity:1,x:0,duration:.9,ease:"power2.out"}},{a:.2f});',
       f'tl.fromTo("#s6-red",{{opacity:0}},{{opacity:.45,duration:.35,yoyo:true,repeat:5}},{tl_:.2f});',
       f'gsap.set("#s6-flower",{{opacity:0,scale:.2,svgOrigin:"860 1000"}});tl.to("#s6-flower",{{opacity:1,scale:1,svgOrigin:"860 1000",duration:.7,ease:"back.out(2)"}},{tk:.2f});']
# S7
a, b = sc_t["s7"]; tsh = wt(6, "Shiva")
flicker("s7-p", a, b)
js += [f'gsap.set("#s7-shiva",{{opacity:0,scale:.88,transformOrigin:"50% 40%"}});tl.to("#s7-shiva",{{opacity:1,scale:1,duration:1.4,ease:"power2.out"}},{tsh:.2f});',
       f'tl.to("#s7-aura",{{opacity:.9,duration:1.2}},{tsh:.2f});',
       f'tl.fromTo("#s7-flash",{{opacity:0}},{{opacity:.85,duration:.12,yoyo:true,repeat:1}},{tsh:.2f});',
       f'tl.to("#s7-p-o,#s7-p-m",{{opacity:.35,duration:1.2}},{tsh + .4:.2f});']
# S8
a, b = sc_t["s8"]; tt = wt(7, "truth")
js += [f'gsap.set("#s8-linga,#s8-title,#s8-next",{{opacity:0}});',
       f'gsap.set("#s8-ban",{{opacity:0}});tl.to("#s8-ban",{{opacity:1,duration:.5}},{a:.2f});',
       f'tl.to("#s8-ban",{{opacity:0,duration:.6}},{tt - .5:.2f});tl.to("#s8-linga",{{opacity:1,duration:1.0}},{tt - .3:.2f});',
       f'tl.to("#s8-title",{{opacity:1,duration:.9}},{tt + .5:.2f});tl.to("#s8-next",{{opacity:1,duration:.8}},{tt + 1.2:.2f});']

# ---------------------------------------------------------------- html
scene_html = "\n".join(f'<div id="{s["id"]}" class="clip scene" data-start="{s["a"]:.2f}" data-duration="{s["b"] - s["a"]:.2f}" data-track-index="1" style="z-index:{i + 2}">{s["html"]}</div>' for i, s in enumerate(scenes))
disclaimer = f'''<div id="s0" class="clip" data-start="0" data-duration="{OFFSET}" data-track-index="2" style="position:absolute;inset:0;z-index:40;background:#000;display:flex;align-items:center;justify-content:center">
 <p style="width:800px;text-align:center;color:#fff;font-family:Georgia,serif;font-size:40px;line-height:1.5;letter-spacing:1px">A devotional retelling inspired by the Puranas.<br/>Details of this story vary across texts and traditions.</p></div>'''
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
.sprite{{position:absolute}}
.shade{{position:absolute;left:0;top:1110px;width:{W}px;height:360px;background:linear-gradient(to bottom,rgba(0,0,0,0),rgba(2,3,12,.5) 35%,rgba(2,3,12,.5) 70%,rgba(0,0,0,0))}}
.sprite img{{display:block;width:100%;height:auto;filter:drop-shadow(0 0 40px rgba(232,176,74,.4))}}
.sprite img.sil{{filter:brightness(0) drop-shadow(0 0 10px #ffb86b) drop-shadow(0 0 30px #e8541c)}}
.arch{{position:absolute;left:0;width:{W}px;height:1440px;overflow:hidden;-webkit-mask-image:radial-gradient(ellipse 46% 52% at 50% 48%,#000 55%,transparent 100%);mask-image:radial-gradient(ellipse 46% 52% at 50% 48%,#000 55%,transparent 100%)}}
.arch img{{display:block;width:{W}px;height:1440px}}
#vignette{{position:absolute;inset:0;z-index:50;pointer-events:none;background:radial-gradient(ellipse at 50% 45%,rgba(0,0,0,0) 50%,rgba(0,0,0,.55) 100%)}}
.cap{{position:absolute;left:70px;top:1215px;width:940px;height:160px;z-index:60;display:flex;align-items:center;justify-content:center;pointer-events:none}}
.cap span{{display:inline-block;text-align:center;font-family:Georgia,"Times New Roman",serif;font-size:58px;line-height:1.22;letter-spacing:1px;color:#fff;text-shadow:0 3px 0 rgba(0,0,0,.9),0 0 18px rgba(0,0,0,.95),2px 2px 0 #000,-2px 2px 0 #000}}
.cap b.hl{{color:#f6d34a;font-weight:700}}
</style></head>
<body>
<svg width="0" height="0" style="position:absolute">{DEFS}</svg>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}" data-fps="30">
<audio id="voice" src="assets/voice.wav" data-start="0" data-duration="{TOTAL}" data-volume="1" data-has-audio="true"></audio>
<audio id="music" src="assets/music.wav" data-start="0" data-duration="{TOTAL}" data-volume="0.3" data-fade-in="1.5" data-fade-out="3" data-has-audio="true"></audio>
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
print("index.html", len(html) // 1024, "KB", {k: (round(a, 1), round(b, 1)) for k, (a, b) in sc_t.items()}, len(chunks), "chunks")
