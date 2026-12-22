"""Reusable "Indian Spiritual" vector library for the Shiva Katha series.

Each character function returns SVG in LOCAL coordinates (no outer transform) so it can be
placed with place(); the animated wrapper keeps scene coordinates. Palette is matched to the
supplied reference portrait (blue skin, orange-gold tripundra, gold hoop earrings, braids).
Characters so far: shiva_seated, brahma, rudra_child.  (CHARACTERS.md lists the roadmap.)
"""
import math, random

GOLD, ORANGE, INK = "#e8b04a", "#e8913a", "#0a0d22"
W, H = 1080, 1920

DEFS = f'''<defs>
 <radialGradient id="g-halo"><stop offset="0" stop-color="#ffe7a0" stop-opacity=".95"/><stop offset=".45" stop-color="#e8b04a" stop-opacity=".45"/><stop offset="1" stop-color="#e8b04a" stop-opacity="0"/></radialGradient>
 <radialGradient id="g-violet"><stop offset="0" stop-color="#7a5cff" stop-opacity=".55"/><stop offset="1" stop-color="#7a5cff" stop-opacity="0"/></radialGradient>
 <linearGradient id="g-cosmos" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#04050d"/><stop offset=".55" stop-color="#0b1030"/><stop offset="1" stop-color="#1b1140"/></linearGradient>
 <linearGradient id="g-skin" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5b86d6"/><stop offset="1" stop-color="#1f3580"/></linearGradient>
 <linearGradient id="g-skin-light" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#78a0e6"/><stop offset="1" stop-color="#3452a8"/></linearGradient>
 <linearGradient id="g-gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff0b0"/><stop offset=".5" stop-color="#e8b04a"/><stop offset="1" stop-color="#a8701c"/></linearGradient>
 <linearGradient id="g-brahma" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f0b767"/><stop offset="1" stop-color="#b9742e"/></linearGradient>
 <linearGradient id="g-petal" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffc2d6"/><stop offset="1" stop-color="#d9568a"/></linearGradient>
 <linearGradient id="g-pillar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffb347" stop-opacity="0"/><stop offset=".3" stop-color="#ffe9a8"/><stop offset=".5" stop-color="#ffffff"/><stop offset=".7" stop-color="#ffe9a8"/><stop offset="1" stop-color="#ffb347" stop-opacity="0"/></linearGradient>
 <linearGradient id="g-ground" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c1230" stop-opacity="0"/><stop offset="1" stop-color="#05060f"/></linearGradient>
</defs>'''


def stars(n=140, seed=3, ymax=1500, cls="star"):
    r = random.Random(seed)
    return "".join(f'<circle class="{cls}" cx="{r.randint(0, W)}" cy="{r.randint(0, ymax)}" r="{r.choice([1.2, 1.6, 2.2, 3])}" fill="#fff" opacity="{r.choice([.4, .6, .9])}"/>' for _ in range(n))


def cosmos(seed=3, glow=None):
    g = f'<circle cx="{glow[0]}" cy="{glow[1]}" r="{glow[2]}" fill="url(#g-violet)"/>' if glow else ""
    return f'<rect width="{W}" height="{H}" fill="url(#g-cosmos)"/>{g}{stars(seed=seed)}'


def kailash(y=1250, op=.9):
    return f'''<g opacity="{op}"><path d="M-40 {y} L180 {y - 330} L260 {y - 250} L430 {y - 520} L620 {y - 240} L760 {y - 380} L1000 {y - 200} L1120 {y} Z" fill="#0d1436"/>
    <path d="M430 {y - 520} L380 {y - 400} L430 {y - 440} L470 {y - 380}Z" fill="#cfd8ff" opacity=".7"/>
    <path d="M-40 {y} L1120 {y} L1120 {H} L-40 {H}Z" fill="url(#g-ground)"/></g>'''


def place(pid, x, y, s, inner):
    """Animatable wrapper (scene coordinates, no transform attr) around a placed local-coordinate drawing."""
    return f'<g id="{pid}"><g transform="translate({x},{y}) scale({s})">{inner}</g></g>'


def mala(cx, y0, y1, bulge, n=15, r=11):
    out = []
    for i in range(n):
        t = i / (n - 1); x = cx - 105 + 210 * t; y = y0 + (y1 - y0) * 4 * t * (1 - t) + bulge * 0
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#7a4a22" stroke="#2a1608" stroke-width="3"/>')
    return "".join(out)


def tripundra(cx, y, w):
    return "".join(f'<path d="M{cx - w + i * 4} {y + i * 15} Q{cx} {y + i * 15 - 9} {cx + w - i * 4} {y + i * 15}" stroke="{ORANGE}" stroke-width="9" fill="none" stroke-linecap="round"/>' for i in range(3))


# ------------------------------------------------------------------ SHIVA (seated, front)  local 800 x 1000
def shiva_seated(p="shiva"):
    skin = "url(#g-skin)"; ol = f'stroke="{INK}" stroke-width="5" stroke-linejoin="round"'
    return f'''
    <circle cx="400" cy="300" r="330" fill="url(#g-halo)"/><circle cx="400" cy="300" r="250" fill="none" stroke="{GOLD}" stroke-width="4" opacity=".7"/>
    <path d="M110 850 Q40 800 140 760 L400 790 L660 760 Q760 800 690 850 Q400 910 110 850Z" fill="{skin}" {ol}/>
    <path d="M190 770 L610 770 L660 850 Q400 890 140 850Z" fill="#d9822b" {ol}/>
    <path d="M230 790 L260 850 M300 780 L320 860 M400 785 L400 868 M500 780 L480 860 M570 790 L540 850" stroke="#5a2a08" stroke-width="9" stroke-linecap="round"/>
    <path d="M255 335 Q400 300 545 335 L592 560 Q604 700 565 775 L235 775 Q196 700 208 560Z" fill="{skin}" {ol}/>
    <path d="M272 372 Q172 520 205 705 Q212 765 182 792" stroke="{INK}" stroke-width="80" fill="none" stroke-linecap="round"/>
    <path d="M272 372 Q172 520 205 705 Q212 765 182 792" stroke="url(#g-skin-light)" stroke-width="70" fill="none" stroke-linecap="round"/>
    <path d="M528 372 Q628 520 595 705 Q588 765 618 792" stroke="{INK}" stroke-width="80" fill="none" stroke-linecap="round"/>
    <path d="M528 372 Q628 520 595 705 Q588 765 618 792" stroke="url(#g-skin-light)" stroke-width="70" fill="none" stroke-linecap="round"/>
    <circle cx="182" cy="796" r="40" fill="{skin}" {ol}/><circle cx="618" cy="796" r="40" fill="{skin}" {ol}/>
    <path d="M300 345 Q400 395 500 345" stroke="#1f2a44" stroke-width="24" fill="none" stroke-linecap="round"/>
    <ellipse cx="520" cy="392" rx="26" ry="32" fill="#1f2a44"/><circle cx="512" cy="386" r="5" fill="#ffd36b"/><circle cx="530" cy="386" r="5" fill="#ffd36b"/>
    {mala(400, 360, 520, 0)}
    <rect x="352" y="300" width="96" height="70" fill="{skin}"/>
    <path d="M318 215 Q312 330 336 360 L464 360 Q488 330 482 215Z" fill="{skin}" {ol}/>
    <ellipse cx="400" cy="225" rx="86" ry="104" fill="{skin}" {ol}/>
    <ellipse cx="312" cy="238" rx="17" ry="30" fill="{skin}" {ol}/><ellipse cx="488" cy="238" rx="17" ry="30" fill="{skin}" {ol}/>
    <path d="M304 262 Q290 304 312 322 Q326 306 318 266Z" fill="none" stroke="{GOLD}" stroke-width="9"/><path d="M496 262 Q510 304 488 322 Q474 306 482 266Z" fill="none" stroke="{GOLD}" stroke-width="9"/>
    {tripundra(400, 124, 70)}
    <path d="M400 168 Q388 188 400 210 Q412 188 400 168Z" fill="#d62a1f" stroke="{GOLD}" stroke-width="3"/>
    <path d="M343 214 Q362 200 384 212 M457 214 Q438 200 416 212" stroke="{INK}" stroke-width="8" fill="none" stroke-linecap="round"/>
    <path d="M346 232 Q364 248 384 232 M454 232 Q436 248 416 232" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>
    <path d="M400 236 L394 270 Q400 276 408 270" stroke="#17255e" stroke-width="5" fill="none"/>
    <path d="M372 296 Q400 312 428 296" stroke="#17255e" stroke-width="6" fill="none" stroke-linecap="round"/>
    <path d="M314 150 Q306 40 400 18 Q494 40 486 150 Q440 100 400 110 Q360 100 314 150Z" fill="#141a3c" {ol}/>
    <ellipse cx="400" cy="38" rx="52" ry="56" fill="#141a3c" {ol}/>
    <path d="M314 150 Q270 260 292 420 M486 150 Q530 260 508 420" stroke="#141a3c" stroke-width="30" fill="none" stroke-linecap="round"/>
    <path d="M298 330 L292 420" stroke="{ORANGE}" stroke-width="12" stroke-linecap="round"/><path d="M506 330 L510 420" stroke="{ORANGE}" stroke-width="12" stroke-linecap="round"/>
    <path d="M436 40 A44 44 0 1 0 470 94 A34 34 0 1 1 436 40Z" fill="#eaf1ff" stroke="{GOLD}" stroke-width="3"/>
    <path d="M385 24 Q330 -10 358 -60 M385 24 Q440 -20 410 -70" stroke="#bfe6ff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".9"/>
    <rect x="708" y="120" width="12" height="780" rx="6" fill="url(#g-gold)"/>
    <path d="M714 120 L714 40 M690 128 Q690 70 714 40 Q738 70 738 128" stroke="url(#g-gold)" stroke-width="10" fill="none" stroke-linecap="round"/>
    '''


# ------------------------------------------------------------------ BRAHMA (bust on lotus) local 700 x 800
def brahma(p="brahma"):
    ol = f'stroke="#3a1c08" stroke-width="5" stroke-linejoin="round"'
    petals = "".join(f'<ellipse cx="350" cy="790" rx="70" ry="215" transform="rotate({a} 350 790)" fill="url(#g-petal)" stroke="#8a2850" stroke-width="3" opacity=".96"/>' for a in (-84, -62, -40, -20, 20, 40, 62, 84, 0))
    def face(cx, cy, rx, ry, fill, eyes=True):
        e = f'''<path d="M{cx - rx * .55} {cy - 10} Q{cx - rx * .32} {cy - 24} {cx - rx * .1} {cy - 10} M{cx + rx * .1} {cy - 10} Q{cx + rx * .32} {cy - 24} {cx + rx * .55} {cy - 10}" stroke="#2a1608" stroke-width="6" fill="none" stroke-linecap="round"/>
        <ellipse cx="{cx - rx * .32}" cy="{cy}" rx="{rx * .15}" ry="{ry * .06}" fill="#2a1608"/><ellipse cx="{cx + rx * .32}" cy="{cy}" rx="{rx * .15}" ry="{ry * .06}" fill="#2a1608"/>
        <path d="M{cx} {cy + 6} L{cx - 6} {cy + 40} Q{cx} {cy + 46} {cx + 6} {cy + 40}" stroke="#8a4a1a" stroke-width="4" fill="none"/>''' if eyes else ""
        return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" {ol}/>{e}'
    def crown(cx, top, w, h):
        return f'<path d="M{cx - w} {top + h} L{cx - w * .8} {top + h * .25} L{cx - w * .35} {top + h * .6} L{cx} {top} L{cx + w * .35} {top + h * .6} L{cx + w * .8} {top + h * .25} L{cx + w} {top + h}Z" fill="url(#g-gold)" stroke="#7a4a10" stroke-width="4"/><circle cx="{cx}" cy="{top + h * .55}" r="{w * .12}" fill="#d62a4a"/>'
    return f'''
    <circle cx="350" cy="330" r="330" fill="url(#g-halo)"/>
    {petals}
    <path d="M170 575 Q350 470 530 575 Q585 660 560 760 L140 760 Q115 660 170 575Z" fill="url(#g-brahma)" {ol}/>
    <path d="M150 705 Q350 668 550 705 Q572 745 540 790 Q350 818 160 790 Q128 745 150 705Z" fill="#f4efe6" stroke="#3a1c08" stroke-width="5"/>
    <path d="M250 722 Q260 770 250 800 M350 714 L350 812 M450 722 Q440 770 450 800" stroke="#d8d2c4" stroke-width="4" fill="none"/>
    <path d="M232 552 Q350 640 468 552" stroke="#f4efe6" stroke-width="9" fill="none"/>
    {mala(350, 560, 640, 0, n=13, r=9)}
    <rect x="110" y="610" width="86" height="64" rx="6" fill="#9c2f2f" stroke="{GOLD}" stroke-width="5" transform="rotate(-12 150 640)"/>
    {face(172, 330, 84, 112, "#c98443")}{face(528, 330, 84, 112, "#c98443")}
    {crown(172, 170, 60, 70)}{crown(528, 170, 60, 70)}
    {face(350, 318, 108, 138, "url(#g-brahma)")}
    <path d="M256 410 Q350 432 444 410 Q472 530 350 650 Q228 530 256 410Z" fill="#f3f0ea" stroke="#bdb6a6" stroke-width="3"/>
    <path d="M300 450 Q350 560 340 620 M350 450 L350 640 M400 450 Q350 560 360 620" stroke="#d8d2c4" stroke-width="3" fill="none"/>
    <path d="M300 396 Q350 380 400 396" stroke="#f3f0ea" stroke-width="14" fill="none" stroke-linecap="round"/>
    {crown(350, 98, 92, 92)}
    <path d="M326 158 Q350 140 374 158" stroke="{ORANGE}" stroke-width="7" fill="none" stroke-linecap="round"/>'''


# ------------------------------------------------------------------ RUDRA as a child (crying) local 500 x 560
def rudra_child(p="rudra"):
    ol = f'stroke="{INK}" stroke-width="5" stroke-linejoin="round"'
    return f'''
    <circle cx="250" cy="260" r="290" fill="url(#g-halo)"/>
    <path d="M110 560 Q120 430 200 410 L300 410 Q380 430 390 560Z" fill="url(#g-skin-light)" {ol}/>
    <path d="M110 560 Q250 520 390 560 L400 560 L100 560Z" fill="#d9822b" {ol}/>
    <path d="M150 440 Q96 470 90 520" stroke="{INK}" stroke-width="44" fill="none" stroke-linecap="round"/><path d="M150 440 Q96 470 90 520" stroke="url(#g-skin-light)" stroke-width="36" fill="none" stroke-linecap="round"/>
    <path d="M350 440 Q404 470 410 520" stroke="{INK}" stroke-width="44" fill="none" stroke-linecap="round"/><path d="M350 440 Q404 470 410 520" stroke="url(#g-skin-light)" stroke-width="36" fill="none" stroke-linecap="round"/>
    <circle cx="250" cy="105" r="50" fill="#141a3c" {ol}/>
    <circle cx="250" cy="255" r="140" fill="url(#g-skin-light)" {ol}/>
    <path d="M118 230 Q110 120 250 112 Q390 120 382 230 Q330 160 250 168 Q170 160 118 230Z" fill="#141a3c" {ol}/>
    <ellipse cx="112" cy="272" rx="18" ry="30" fill="url(#g-skin-light)" {ol}/><ellipse cx="388" cy="272" rx="18" ry="30" fill="url(#g-skin-light)" {ol}/>
    <path d="M108 296 Q100 330 118 342 Q130 326 122 300Z" fill="none" stroke="{GOLD}" stroke-width="7"/><path d="M392 296 Q400 330 382 342 Q370 326 378 300Z" fill="none" stroke="{GOLD}" stroke-width="7"/>
    {tripundra(250, 148, 46)}
    <path d="M250 192 Q242 206 250 222 Q258 206 250 192Z" fill="#d62a1f" stroke="{GOLD}" stroke-width="2"/>
    <path d="M172 226 Q198 210 226 224 M328 226 Q302 210 274 224" stroke="{INK}" stroke-width="7" fill="none" stroke-linecap="round"/>
    <ellipse cx="196" cy="268" rx="30" ry="34" fill="#f4f7ff" {ol}/><ellipse cx="304" cy="268" rx="30" ry="34" fill="#f4f7ff" {ol}/>
    <circle cx="198" cy="274" r="17" fill="#17255e"/><circle cx="302" cy="274" r="17" fill="#17255e"/>
    <circle cx="204" cy="266" r="6" fill="#fff"/><circle cx="308" cy="266" r="6" fill="#fff"/>
    <circle cx="160" cy="320" r="24" fill="#e0709a" opacity=".35"/><circle cx="340" cy="320" r="24" fill="#e0709a" opacity=".35"/>
    <path d="M250 288 L244 314 Q250 318 256 314" stroke="#17255e" stroke-width="4" fill="none"/>
    <ellipse cx="250" cy="350" rx="38" ry="30" fill="#2a0d18" {ol}/><ellipse cx="250" cy="364" rx="22" ry="12" fill="#d8566e"/>
    <path d="M214 130 A34 34 0 1 0 252 168 A26 26 0 1 1 214 130Z" fill="#eaf1ff" stroke="{GOLD}" stroke-width="2" transform="translate(52 -78) scale(.8)"/>
    <g class="tears"><path class="tearL" d="M178 304 Q168 328 178 340 Q190 328 178 304Z" fill="#9fd6ff" stroke="#e8f6ff" stroke-width="2"/><path class="tearR" d="M322 304 Q312 328 322 340 Q334 328 322 304Z" fill="#9fd6ff" stroke="#e8f6ff" stroke-width="2"/></g>'''


def mandala(cx, cy, r=330, petals=8, op=.9):
    """Eight-petal gold mandala (ashtamurti motif): returns scene-coordinate SVG (wrap in an animatable <g id>)."""
    out = []
    for i in range(petals):
        a = 360 / petals * i
        out.append(f'<ellipse cx="{cx}" cy="{cy - r * .52}" rx="{r * .17}" ry="{r * .46}" transform="rotate({a} {cx} {cy})" fill="none" stroke="{GOLD}" stroke-width="4" opacity="{op}"/>')
        out.append(f'<ellipse cx="{cx}" cy="{cy - r * .52}" rx="{r * .07}" ry="{r * .3}" transform="rotate({a + 360 / petals / 2} {cx} {cy})" fill="{GOLD}" opacity=".18"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r * .98}" fill="none" stroke="{GOLD}" stroke-width="3" opacity=".6"/><circle cx="{cx}" cy="{cy}" r="{r * .3}" fill="none" stroke="{GOLD}" stroke-width="3" opacity=".7"/><circle cx="{cx}" cy="{cy}" r="{r * 1.1}" fill="none" stroke="{GOLD}" stroke-width="2" stroke-dasharray="4 14" opacity=".6"/>')
    return "".join(out)


# ================================================================== Episode 2 additions
RIM = f'stroke="{GOLD}" stroke-width="4" stroke-linejoin="round"'


def vishnu_sil(pose="stand"):
    """Dark-blue silhouette with gold rim (placeholder until a Vishnu image is supplied). local 400 x 700"""
    fill = "#121a52"
    head_y = 0 if pose == "stand" else 30
    def arm(d, wd=28):  # gold-rimmed limb
        return f'<path d="{d}" stroke="{GOLD}" stroke-width="{wd + 7}" fill="none" stroke-linecap="round"/><path d="{d}" stroke="{fill}" stroke-width="{wd}" fill="none" stroke-linecap="round"/>'
    if pose == "stand":
        arms = (arm("M128 232 Q72 196 70 126") + arm("M272 232 Q328 196 330 126") + arm("M118 284 Q74 352 80 424") + arm("M282 284 Q326 352 320 424") + f"""
        <circle cx="68" cy="92" r="40" fill="none" stroke="{GOLD}" stroke-width="9"/><circle cx="68" cy="92" r="14" fill="{GOLD}"/>
        <path d="M322 104 Q372 72 368 124 Q362 156 336 150 Q314 142 322 104Z" fill="#f4efe6" stroke="{GOLD}" stroke-width="3"/>
        <rect x="70" y="416" width="14" height="158" rx="6" fill="{GOLD}"/><circle cx="77" cy="404" r="24" fill="{GOLD}"/>
        <circle cx="322" cy="440" r="24" fill="#f08ab0" stroke="{GOLD}" stroke-width="3"/>""")
    else:   # bow: hands joined in anjali at the chest
        arms = (arm("M128 238 Q112 330 192 352", 30) + arm("M272 238 Q288 330 208 352", 30) +
                f'<path d="M184 352 Q200 296 216 352 Z" fill="{fill}" stroke="{GOLD}" stroke-width="5"/><circle cx="200" cy="360" r="10" fill="{GOLD}"/>')
    return f"""<circle cx="200" cy="260" r="300" fill="url(#g-halo)" opacity=".35"/>
    <path d="M138 430 L262 430 Q302 520 334 690 L66 690 Q98 520 138 430Z" fill="{fill}" stroke="{GOLD}" stroke-width="4" stroke-linejoin="round"/>
    <path d="M110 214 Q200 176 290 214 Q312 262 292 332 Q276 400 266 444 L134 444 Q124 400 108 332 Q88 262 110 214Z" fill="{fill}" stroke="{GOLD}" stroke-width="4" stroke-linejoin="round"/>
    <path d="M132 446 L268 446" stroke="{GOLD}" stroke-width="9" stroke-linecap="round"/>
    {arms}
    <rect x="178" y="{150 + head_y}" width="44" height="60" fill="{fill}"/>
    <g transform="translate(0 {head_y})">
     <ellipse cx="200" cy="118" rx="46" ry="56" fill="{fill}" stroke="{GOLD}" stroke-width="4"/>
     <path d="M200 84 L200 104" stroke="{GOLD}" stroke-width="6" stroke-linecap="round"/>
     <path d="M150 88 L158 16 L180 58 L200 0 L220 58 L242 16 L250 88Z" fill="url(#g-gold)" stroke="#7a4a10" stroke-width="3"/><circle cx="200" cy="52" r="7" fill="#d62a4a"/></g>
    <path d="M148 232 Q200 318 252 232" stroke="{GOLD}" stroke-width="7" fill="none"/>"""


def swan():
    """Hamsa in flight, white with warm glow. local 540 x 340"""
    ol = 'stroke="#d8cfb4" stroke-width="3" stroke-linejoin="round"'
    return f'''<ellipse cx="270" cy="190" rx="300" ry="170" fill="url(#g-halo)" opacity=".55"/>
    <path d="M150 215 L40 240 L150 250Z" fill="#fff" {ol}/>
    <path d="M270 235 Q230 310 100 335 Q165 275 168 250 Q215 268 240 248Z" fill="#f1ece0" {ol}/>
    <ellipse cx="275" cy="205" rx="135" ry="52" transform="rotate(-8 275 205)" fill="#fff" {ol}/>
    <path d="M375 190 Q455 160 438 100 Q428 66 456 56" stroke="#fff" stroke-width="34" fill="none" stroke-linecap="round"/>
    <path d="M375 190 Q455 160 438 100 Q428 66 456 56" stroke="#d8cfb4" stroke-width="36" fill="none" stroke-linecap="round" opacity=".35"/>
    <ellipse cx="462" cy="52" rx="26" ry="22" fill="#fff" {ol}/>
    <path d="M482 48 L530 62 L484 76Z" fill="#e8913a" stroke="#8a4a10" stroke-width="3"/><circle cx="468" cy="46" r="4" fill="#1b120c"/>
    <path d="M285 190 Q240 50 100 10 Q150 76 140 108 Q196 76 206 118 Q236 90 256 130 Q268 150 285 190Z" fill="#fff" {ol}/>
    <path d="M150 60 Q200 100 230 150 M120 36 Q170 90 190 130" stroke="#d8cfb4" stroke-width="3" fill="none"/>'''


def boar():
    """Varaha as a dark-blue silhouette with golden tusk, facing right. local 540 x 300"""
    f = "#141c4f"
    legs = "".join(f'<rect x="{x}" y="215" width="30" height="78" rx="12" fill="{f}" {RIM}/>' for x in (130, 190, 300, 356))
    bristles = "M104 118 L124 80 L146 112 L172 70 L198 106 L224 66 L250 102 L278 68 L304 104 L330 74 L352 112"
    return f'''<ellipse cx="270" cy="170" rx="300" ry="150" fill="url(#g-violet)" opacity=".7"/>
    {legs}
    <ellipse cx="240" cy="165" rx="156" ry="78" fill="{f}" {RIM}/>
    <path d="{bristles}" stroke="{GOLD}" stroke-width="7" fill="none" stroke-linejoin="round"/>
    <path d="M356 112 Q430 104 500 172 L494 202 Q430 196 384 226 Q340 190 356 112Z" fill="{f}" {RIM}/>
    <path d="M338 104 L352 54 L392 110Z" fill="{f}" {RIM}/>
    <path d="M462 198 Q500 168 524 148" stroke="#fff3c4" stroke-width="12" fill="none" stroke-linecap="round"/>
    <circle cx="420" cy="150" r="8" fill="{GOLD}"/><path d="M96 150 Q60 150 56 118" stroke="{f}" stroke-width="12" fill="none" stroke-linecap="round"/>'''


def ketaki():
    """Ketaki (screwpine) flower: cream spathes round a golden spadix, with a green leaf. local 360 x 480"""
    sp = "".join(f'<ellipse cx="180" cy="190" rx="34" ry="170" transform="rotate({a} 180 360)" fill="#f7efc0" stroke="#cdbf7a" stroke-width="3" opacity=".97"/>' for a in (-52, -28, 0, 28, 52))
    return f'''<circle cx="180" cy="230" r="230" fill="url(#g-halo)" opacity=".5"/>
    <path d="M180 470 Q60 330 20 140 Q110 260 180 340Z" fill="#3c7a3a" stroke="#1f4a22" stroke-width="3"/>
    <path d="M180 470 Q300 330 340 140 Q250 260 180 340Z" fill="#4a8d46" stroke="#1f4a22" stroke-width="3"/>
    {sp}
    <ellipse cx="180" cy="250" rx="26" ry="96" fill="#e8c35a" stroke="#a8801a" stroke-width="3"/>
    <path d="M168 190 L192 190 M166 230 L194 230 M168 270 L192 270" stroke="#a8801a" stroke-width="3"/>'''


def linga():
    """Shivalinga on a golden base, with white tripundra. local 360 x 520"""
    return f'''<ellipse cx="180" cy="440" rx="172" ry="52" fill="url(#g-gold)" stroke="#7a4a10" stroke-width="4"/>
    <ellipse cx="180" cy="424" rx="150" ry="40" fill="#0d1230" stroke="{GOLD}" stroke-width="3"/>
    <path d="M104 432 L104 170 Q104 78 180 78 Q256 78 256 170 L256 432Z" fill="#161d4a" stroke="{GOLD}" stroke-width="5"/>
    <path d="M104 170 Q104 78 180 78 Q220 78 240 110 Q200 100 180 130 Q130 150 104 220Z" fill="#fff" opacity=".12"/>
    {"".join(f'<path d="M{114 + i * 4} {200 + i * 30} Q180 {186 + i * 30} {246 - i * 4} {200 + i * 30}" stroke="#f1ece0" stroke-width="12" fill="none" stroke-linecap="round"/>' for i in range(3))}
    <circle cx="180" cy="320" r="10" fill="#d62a1f"/>'''


def fire_pillar(pid, cx, w=220, top=-100, bottom=2020):
    """Layered pillar of fire with wavy edges; layers are animatable: {pid}-o, {pid}-m, {pid}-c"""
    import math
    def layer(ww, color, op, k):
        L, R = [], []
        for i, y in enumerate(range(top, bottom + 1, 90)):
            a = ww * .06
            L.append((cx - ww / 2 + a * math.sin(i * 1.3 + k), y)); R.append((cx + ww / 2 + a * math.sin(i * 1.1 + k + 1), y))
        pts = L + R[::-1]
        return f'<path d="M{pts[0][0]:.0f} {pts[0][1]} ' + " ".join(f"L{x:.0f} {y}" for x, y in pts[1:]) + f'Z" fill="{color}" opacity="{op}"/>'
    return f'''<g id="{pid}">
    <rect x="{cx - w * 1.4}" y="{top}" width="{w * 2.8}" height="{bottom - top}" fill="url(#g-pillar)" opacity=".45"/>
    <g id="{pid}-o">{layer(w, "#e8541c", .95, 0)}</g><g id="{pid}-m">{layer(w * .66, "#ffa31a", 1, 2)}</g><g id="{pid}-c">{layer(w * .3, "#fff4c8", 1, 4)}</g></g>'''
