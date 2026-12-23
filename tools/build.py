"""Draws every SVG in assets/. Usage: python tools/build.py FONT_DIR
FONT_DIR holds dela.ttf (Dela Gothic One) and chakra.ttf (Chakra Petch SemiBold), both OFL.
Text is converted to outlines because GitHub blocks web fonts inside README images."""
import math, random, sys
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

OUT = Path(__file__).resolve().parent.parent / "assets"
FONTS = {k: TTFont(Path(sys.argv[1]) / f"{k}.ttf") for k in ("dela", "chakra")}
INK, NIGHT, YEL, PINK, CYAN, PAPER = "#07060f", "#120b2e", "#fcee21", "#ff2e88", "#27e8f5", "#fff6ea"

def text(s, x, y, size, fill, font="dela", anchor="start", track=0, extra="", vertical=False):
    f = FONTS[font]; gs = f.getGlyphSet(); cmap = f.getBestCmap(); k = size / f["head"].unitsPerEm
    adv = [gs[cmap[ord(c)]].width * k + track for c in s]
    w = sum(adv) - track
    cx = x - (w if anchor == "end" else w / 2 if anchor == "middle" else 0)
    pen = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    for i, c in enumerate(s):
        px, py = (x - adv[i] / 2, y + i * size * 1.08) if vertical else (cx, y)
        gs[cmap[ord(c)]].draw(TransformPen(pen, (k, 0, 0, -k, px, py)))
        cx += adv[i]
    return f'<path fill="{fill}" d="{pen.getCommands()}" {extra}/>'

STYLE = """<style>
.fl{animation:fl 5s steps(1) infinite}.fl2{animation:fl 7s steps(1) -3s infinite}
@keyframes fl{0%,41%,45%,72%,100%{opacity:1}42%,44%{opacity:.25}73%{opacity:.5}}
.rain{animation:rain .9s linear infinite}@keyframes rain{to{transform:translate(-60px,300px)}}
.blink{animation:blink 5.5s infinite;transform-box:fill-box;transform-origin:50% 60%}
@keyframes blink{0%,94%,100%{transform:scaleY(1)}97%{transform:scaleY(.06)}}
.bob{animation:bob 5s ease-in-out infinite}@keyframes bob{50%{transform:translateY(5px)}}
.spin{animation:spin 14s linear infinite;transform-box:fill-box;transform-origin:center}@keyframes spin{to{transform:rotate(360deg)}}
.g1{animation:g1 4.5s steps(1) infinite}.g2{animation:g2 4.5s steps(1) infinite}
@keyframes g1{0%,86%,96%,100%{transform:translate(-5px,3px)}88%{transform:translate(-20px,-3px)}92%{transform:translate(12px,4px)}}
@keyframes g2{0%,86%,96%,100%{transform:translate(5px,-2px)}88%{transform:translate(18px,4px)}92%{transform:translate(-14px,-3px)}}
.car{animation:car 9s linear infinite}@keyframes car{from{transform:translateX(-200px)}to{transform:translateX(1500px)}}
.car2{animation:car2 13s linear infinite}@keyframes car2{from{transform:translateX(1400px)}to{transform:translateX(-300px)}}
.eq{animation:eq .7s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:bottom}@keyframes eq{from{transform:scaleY(.25)}}
.cur{animation:cur 1s steps(1) infinite}@keyframes cur{50%{opacity:0}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>"""

def svg(name, w, h, label, body, defs=""):
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">'
        f'<title>{label}</title>{STYLE}<defs>{defs}</defs>{body}</svg>', encoding="utf-8")

def dots(pid, color, r=2.2, gap=9):
    return f'<pattern id="{pid}" width="{gap}" height="{gap}" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><circle cx="{gap/2}" cy="{gap/2}" r="{r}" fill="{color}"/></pattern>'

# ---------------------------------------------------------------- character
def eye(cx, iris, glow, flip):
    return f'''<g transform="translate({cx},26) scale({flip},1)"><g class="blink">
<path fill="#fff" d="M-23,-2C-14,-21 14,-22 25,-5C25,14 14,24 1,24C-13,24 -21,12 -23,-2Z"/>
<path fill="#b9a6d8" d="M-23,-2C-14,-21 14,-22 25,-5L24,2C12,-11 -12,-10 -22,5Z"/>
<ellipse cx="1" cy="3" rx="15" ry="20" fill="{iris}"/><path fill="{glow}" d="M-12,8C-8,24 10,24 14,8C8,14 -6,14 -12,8Z"/>
<ellipse cx="1" cy="2" rx="6.5" ry="10" fill="{INK}"/><circle cx="{-5*flip}" cy="-7" r="5" fill="#fff"/><circle cx="{7*flip}" cy="12" r="2.6" fill="#fff"/></g>
<path fill="{INK}" d="M-27,0C-18,-25 13,-29 27,-9L36,-13L31,0L26,3C14,-14 -11,-15 -22,1Z"/>
<path fill="none" stroke="#7b3350" stroke-width="2.4" stroke-linecap="round" d="M-9,26C-2,28 8,27 14,23"/>
<path fill="#1b1030" d="M-24,-36C-8,-45 14,-46 32,-37C15,-40 -6,-38 -22,-30Z"/></g>'''

HAIR_BACK = "M0,-168C-70,-176 -128,-130 -134,-62L-168,-78L-142,-26L-176,-18L-142,18L-164,50L-128,52L-138,96L-102,84L-92,122L-60,84L60,84L88,126L102,86L140,100L128,54L166,48L142,16L178,-24L142,-30L166,-84L132,-66C124,-134 70,-176 0,-168Z"
BANGS = ("M-118,60C-134,-6 -130,-80 -92,-118C-60,-156 -20,-164 14,-160L52,-190L44,-158C92,-148 124,-104 126,-52C128,-8 124,30 112,64"
         "C108,36 102,12 92,-10C90,12 84,28 74,42C72,14 62,-12 46,-34C44,-14 38,2 26,18C18,-10 6,-32 -10,-52C-12,-22 -24,2 -46,22C-44,2 -46,-14 -52,-30C-66,-14 -76,4 -80,34C-88,20 -92,8 -94,-6C-106,14 -112,36 -118,60Z")

def character():
    return f'''<g class="bob">
<path fill="#1a1038" d="{HAIR_BACK}"/><path fill="{CYAN}" d="M-134,-62L-168,-78L-142,-26L-176,-18L-142,18L-164,50L-128,52L-138,96L-124,91L-114,44L-146,44L-124,16L-152,-12L-124,-32L-146,-64L-128,-56Z"/>
<path fill="{PINK}" d="M132,-66L166,-84L142,-30L178,-24L142,16L166,48L128,54L140,100L124,94L114,46L146,42L124,14L152,-18L126,-36L146,-68L128,-58Z"/>
</g>
<path fill="#120c24" d="M-66,126L66,126L104,200L60,340L-60,340L-104,200Z"/><path fill="#e79a8f" d="M-34,88L-38,190L0,214L38,190L34,88Z"/><path fill="#a34d6b" d="M-34,96C-16,126 16,132 34,98L37,150C14,162 -14,154 -36,130Z"/>
<path fill="#120c24" d="M-60,176L0,226L60,176L84,330L-84,330Z"/>
<path fill="{YEL}" d="M-62,130C-92,140 -104,160 -106,184C-160,204 -212,226 -236,340L-28,340L-14,236C-40,208 -56,170 -62,130Z"/>
<path fill="{YEL}" d="M62,130C92,140 104,160 106,184C160,204 212,226 236,340L28,340L14,236C40,208 56,170 62,130Z"/>
<path fill="#c98a00" d="M62,130C92,140 104,160 106,184C160,204 212,226 236,340L150,340C150,280 128,236 84,214C66,196 60,160 62,130Z"/>
<path fill="#c98a00" d="M-62,130C-56,170 -40,208 -14,236L-20,284C-60,250 -78,196 -62,130Z"/>
<path fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round" d="M-62,130C-92,140 -104,160 -106,184C-160,204 -212,226 -236,340M-62,130C-56,170 -40,208 -14,236L-28,340M62,130C92,140 104,160 106,184C160,204 212,226 236,340M62,130C56,170 40,208 14,236L28,340M-106,184C-94,206 -74,226 -46,240M106,184C94,206 74,226 46,240"/>
<path fill="{INK}" d="M-190,262L-120,238L-114,256L-196,284Z"/><path fill="{CYAN}" class="fl2" d="M-184,268L-128,249L-126,254L-187,275Z"/>
<path fill="{PINK}" d="M150,250l44,20l4,14l-46,-20z"/>
<g class="bob">
<path fill="#ffd3bd" stroke="{INK}" stroke-width="3.5" d="M-96,-40C-98,10 -92,44 -80,64C-62,92 -24,120 0,130C24,120 62,92 80,64C92,44 98,10 96,-40C90,-120 -90,-120 -96,-40Z"/>
<path fill="#ee9d98" d="M94,-30C96,14 91,44 79,63C62,90 24,118 0,128C22,104 56,82 66,44C70,24 74,0 72,-30Z"/>
<path fill="#ee9d98" d="M-94,-50L94,-50L92,0L74,50L50,-12L28,32L-8,-34L-44,36L-54,-14L-78,46L-95,0Z"/>
<path fill="#ff7d8e" opacity=".45" d="M-74,56l22,-2l-4,12l-20,0zM50,54l22,2l-4,12l-20,-2z"/>
{eye(-43, "#c4125f", "#ff8cc0", -1)}{eye(43, "#0b8fb0", CYAN, 1)}
<path fill="none" stroke="{CYAN}" stroke-width="2.4" d="M62,70L54,84L58,94"/><path fill="{CYAN}" d="M55,92h6v6h-6z"/>
<path fill="#b75568" d="M-1,62L6,72L-3,73Z"/><path fill="none" stroke="#5d1d38" stroke-width="3.4" stroke-linecap="round" d="M-17,95C-6,100 10,99 21,90"/><path fill="none" stroke="#b75568" stroke-width="2.5" stroke-linecap="round" d="M-5,106L7,105"/>
<path fill="#251650" stroke="{INK}" stroke-width="4" stroke-linejoin="round" d="{BANGS}"/>
<path fill="#4b2a94" d="M-104,-46C-94,-92 -56,-128 -12,-134C-44,-112 -66,-84 -72,-52L-82,-66L-88,-36L-96,-52ZM2,-126C44,-122 82,-96 96,-54L82,-66L78,-38L60,-72L52,-54C44,-84 26,-108 2,-126Z"/>
<path fill="#c7a6ff" d="M-84,-74C-72,-98 -52,-112 -32,-118C-50,-102 -62,-88 -68,-72L-75,-82ZM30,-108C52,-100 70,-86 80,-68L70,-74L66,-66C58,-82 46,-96 30,-108Z"/>
<path fill="none" stroke="{CYAN}" stroke-width="5" stroke-linecap="round" d="M-124,-26C-122,-70 -108,-104 -80,-126"/><path fill="none" stroke="{PINK}" stroke-width="5" stroke-linecap="round" d="M124,-34C122,-78 104,-118 72,-138"/>
<g fill="none" stroke="{CYAN}" stroke-width="2.5"><circle class="spin" cx="44" cy="29" r="35" stroke-dasharray="26 12 6 12"/><path d="M79,29L122,29M44,64L44,76"/></g>
<path fill="none" stroke="{INK}" stroke-width="22" d="M-122,16C-150,-120 -76,-186 0,-186C76,-186 150,-120 122,16"/><path fill="none" stroke="#e9e4f5" stroke-width="12" d="M-122,16C-150,-120 -76,-186 0,-186C76,-186 150,-120 122,16"/><path fill="none" stroke="{PINK}" stroke-width="4" d="M-58,-176C-22,-189 22,-189 58,-176"/>
{"".join(f'<g transform="translate({s*121},26) scale({s},1)"><rect x="-22" y="-42" width="26" height="84" rx="12" fill="#161026" stroke="{INK}" stroke-width="4"/><rect x="-4" y="-38" width="30" height="76" rx="13" fill="#e9e4f5" stroke="{INK}" stroke-width="4"/><rect x="7" y="-24" width="10" height="48" rx="5" fill="{c}" class="fl"/></g>' for s, c in ((-1, CYAN), (1, PINK)))}
</g>'''

# ---------------------------------------------------------------- city
def city(rng, base, lo, hi, fill, lights, w=1200, density=.3):
    x, body, win = -20, "", {c: "" for c in lights}
    while x < w:
        bw = rng.randint(46, 120); h = rng.randint(lo, hi); y = base - h
        body += f"M{x},{base}V{y}h{bw}V{base}Z"
        if rng.random() < .5: body += f"M{x+bw//2},{y}v-{rng.randint(20,60)}h3V{y}Z"
        if rng.random() < .4: body += f"M{x+8},{y}v-14h{bw//3}v14Z"
        for wy in range(y + 14, base - 8, 16):
            for wx in range(x + 9, x + bw - 12, 13):
                if rng.random() < density: win[rng.choice(lights)] += f"M{wx},{wy}h6v7h-6Z"
        x += bw + rng.randint(-6, 8)
    return f'<path fill="{fill}" d="{body}"/>' + "".join(f'<path fill="{c}" d="{d}"/>' for c, d in win.items())

def sign(s, x, y, size, color, cls="fl", fill=INK):
    h = len(s) * size * 1.08 + 16
    return f'<g class="{cls}"><rect x="{x-size*.75}" y="{y-size-6}" width="{size*1.5}" height="{h}" fill="{fill}" stroke="{color}" stroke-width="4"/>{text(s, x, y, size, color, vertical=True)}</g>'

def rain(rng, w, h, n, op):
    d = "".join(f"M{rng.randint(0,w+60)},{y}l-{l*.2:.1f},{l}" for y, l in ((rng.randint(0, 299), rng.randint(16, 46)) for _ in range(n)))
    rows = "".join(f'<use xlink:href="#rn" x="{-60*i}" y="{300*i}"/>' for i in range(-1, h // 300 + 1))
    return f'<path id="rn" d="{d}"/>', f'<g class="rain" fill="none" stroke="#cfeaff" stroke-width="1.6" opacity="{op}">{rows}</g>'

def hero():
    r = random.Random(7); W, H = 1200, 620
    rd, rg = rain(r, W + 120, H, 60, .42)
    name = lambda c, cls="": f'<g class="{cls}">{text("ANMOL", 52, 282, 114, c)}{text("SAHANI", 52, 402, 114, c)}</g>'
    defs = (f'<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b0824"/><stop offset=".55" stop-color="#3a0f5e"/><stop offset="1" stop-color="#d81e78"/></linearGradient>'
            f'<linearGradient id="sun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{YEL}"/><stop offset=".55" stop-color="#ff8a3c"/><stop offset="1" stop-color="{PINK}"/></linearGradient>'
            f'<linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="{INK}" stop-opacity=".88"/><stop offset=".5" stop-color="{INK}" stop-opacity=".55"/><stop offset=".68" stop-color="{INK}" stop-opacity="0"/></linearGradient>'
            f'<clipPath id="fr"><path d="M0,0H1200V570L1150,620H0Z"/></clipPath>{dots("ht", PINK)}{dots("hy", INK, 2.6)}{rd}')
    b = f'''<g clip-path="url(#fr)"><rect width="{W}" height="{H}" fill="url(#sky)"/>
<circle cx="880" cy="270" r="238" fill="url(#sun)"/><path fill="url(#hy)" opacity=".3" d="M642,270a238,238 0 0 0 476,0z"/>
<path fill="url(#ht)" opacity=".5" d="M0,0H560L300,240H0Z"/>
{city(r, 620, 180, 380, "#2b1158", ["#ff6fae", "#8f5bff"], density=.16)}
<g class="car"><path fill="{YEL}" d="M0,118h60l16,8l-16,7H0z"/><path fill="{PINK}" d="M-120,123H-4v4H-120z"/></g>
<g class="car2"><path fill="{CYAN}" d="M0,176h44v8H0l-10,-4z"/><path fill="{PINK}" d="M46,178h110v3H46z"/></g>
{city(r, 620, 90, 260, NIGHT, [YEL, CYAN, PINK], density=.2)}
<rect width="{W}" height="{H}" fill="url(#fade)"/>
{sign("電脳都市", 1136, 200, 46, CYAN)}
<g transform="translate(884,322) scale(1.2)">{character()}</g>
{rg}
<path fill="{YEL}" d="M52,92H420L398,132H52Z"/>{text("DESIGN × AI × CODE", 68, 121, 25, INK, "chakra", track=2)}
{name(CYAN, "g1")}{name(PINK, "g2")}{name(PAPER)}
{text("アンモル", 54, 472, 44, YEL, track=8)}
{text("@sudo-anmol  /  building at amber", 54, 540, 30, PAPER, "chakra", track=1)}<rect class="cur" x="598" y="516" width="16" height="28" fill="{CYAN}"/>
</g><path fill="{YEL}" d="M1200,582V620H1162Z"/>'''
    svg("hero.svg", W, H, "Anmol Sahani, design, AI and code. An anime character with a glowing cybernetic eye in front of a rainy neon city.", b, defs)

def speed(cx, cy, n, r0, color, rng):
    d = ""
    for i in range(n):
        a = 2 * math.pi * (i + rng.random() * .7) / n; w = rng.uniform(.006, .022); q = r0 * rng.uniform(.9, 1.35)
        d += f"M{cx+q*math.cos(a)*1.7:.0f},{cy+q*math.sin(a):.0f}L{cx+1400*math.cos(a-w):.0f},{cy+1400*math.sin(a-w):.0f}L{cx+1400*math.cos(a+w):.0f},{cy+1400*math.sin(a+w):.0f}Z"
    return f'<path fill="{color}" d="{d}"/>'

def manga():
    r = random.Random(3); W, H = 1200, 560
    P1, P2, P3 = "M12,12H770L700,268H12Z", "M790,12H1188V548H643Z", "M12,288H695L624,548H12Z"
    defs = "".join(f'<clipPath id="p{i}"><path d="{p}"/></clipPath>' for i, p in enumerate((P1, P2, P3), 1)) + dots("d1", INK, 2.4) + dots("d2", PINK, 3, 11)
    frame = lambda p: f'<path d="{p}" fill="none" stroke="{INK}" stroke-width="7"/>'
    b = f'''<rect width="{W}" height="{H}" fill="{PAPER}"/>
<g clip-path="url(#p1)"><rect width="800" height="280" fill="{PINK}"/>{speed(380,140,70,170,INK,r)}<g transform="translate(375,84) scale(1.95)">{character()}</g></g>{frame(P1)}
<g clip-path="url(#p2)"><path fill="{YEL}" d="{P2}"/><path fill="url(#d1)" opacity=".22" d="M1188,250V548H643Z"/>
{text("SHIP", 1160, 164, 100, INK, anchor="end")}{text("IT.", 1160, 276, 100, INK, anchor="end")}
{text("作れ。", 1180, 408, 96, PINK, anchor="end")}
{text("job titles are optional", 1160, 496, 34, INK, "chakra", anchor="end")}</g>{frame(P2)}
<g clip-path="url(#p3)"><rect y="280" width="720" height="280" fill="{INK}"/><path fill="url(#d2)" opacity=".55" d="M380,280H720V548H560Z"/>
{text("First principles", 44, 368, 48, PAPER)}{text("over templates.", 44, 432, 48, CYAN)}
{text("Clarity out of complexity.", 46, 500, 33, YEL, "chakra")}</g>{frame(P3)}'''
    svg("manga.svg", W, H, "Manga page in three panels: a close-up of determined eyes, the words Ship it, and First principles over templates. Clarity out of complexity.", b, defs)

def mission():
    r = random.Random(11); W, H = 1200, 340
    rd, rg = rain(r, W + 120, H, 46, .35)
    b = f'''<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{NIGHT}"/>{city(r, 340, 80, 250, "#2b1158", [PINK, CYAN, YEL], density=.2)}{rg}
<path fill="{INK}" d="M0,0H810L700,340H0Z"/><path fill="{PINK}" d="M810,0h22L722,340h-22z"/>
<path fill="{YEL}" d="M44,40H300L282,78H44Z"/>{text("FEATURED REPO", 58, 68, 25, INK, "chakra", track=2)}
{text("design-internship", 42, 158, 62, PAPER)}
{text("A job post you apply to by pull request.", 44, 216, 32, CYAN, "chakra")}
{text("No forms. No CV upload. Fork, edit, PR.", 44, 262, 32, PAPER, "chakra")}
{sign("求人", 1090, 128, 72, YEL)}{sign("採用", 930, 158, 56, PINK, "fl2")}</g>'''
    svg("mission.svg", W, H, "Featured repo: design-internship. A job post you apply to by pull request. No forms, no CV upload. Fork, edit, PR.", b, f'<clipPath id="c"><path d="M0,0H1200V296L1156,340H0Z"/></clipPath>{rd}')

def loadout():
    W, H = 1200, 270; items = [("Figma", PINK), ("Claude", YEL), ("Cursor", CYAN), ("v0", CYAN), ("Lovable", PINK), ("Pen + paper", YEL)]
    b = f'<rect width="{W}" height="{H}" fill="{INK}"/>'
    for i, (n, c) in enumerate(items):
        x, y = 20 + i % 3 * 392, 20 + i // 3 * 120
        b += f'<path fill="#17102f" d="M{x},{y}H{x+376}V{y+80}L{x+350},{y+106}H{x}Z"/><path fill="{c}" d="M{x},{y}h12v106h-12z"/>{text(n, x+38, y+69, 42, PAPER)}<path fill="{c}" class="fl" d="M{x+376},{y+90}v16h-16z"/>'
    svg("loadout.svg", W, H, "Loadout: Figma, Claude, Cursor, v0, Lovable, pen and paper", b)

def footer():
    W, H = 1200, 110
    unit = "つづく  ///  TO BE CONTINUED  ///  "
    adv = sum(FONTS["dela"].getGlyphSet()[FONTS["dela"].getBestCmap()[ord(c)]].width for c in unit) * 44 / FONTS["dela"]["head"].unitsPerEm
    row = "".join(f'<use xlink:href="#u" x="{adv*i:.1f}"/>' for i in range(4))
    loop = f"<style>.mq{{animation:mq 14s linear infinite}}@keyframes mq{{to{{transform:translateX(-{adv:.1f}px)}}}}</style>"
    b = loop + f'<rect width="{W}" height="{H}" fill="{YEL}"/><path fill="{INK}" d="M0,0h1200v10H0zM0,100h1200v10H0z"/><g class="mq">{row}</g>'
    svg("footer.svg", W, H, "To be continued", b, text(unit, 0, 72, 44, INK, extra='id="u"'))

OUT.mkdir(exist_ok=True)
for draw in (hero, manga, mission, loadout, footer): draw()
