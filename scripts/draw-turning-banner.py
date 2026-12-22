#!/usr/bin/env python3
"""draw-turning-banner.py: the banner that opens the organisation page, with his mark (Dec 22, 2026).

    python3 -I scripts/draw-turning-banner.py --theme dark --archivo A.woff2 --cormorant C.woff2 --out raw-dark.svg
    python3 -I make-banner.py --again 180 --from raw-dark.svg --out profile/assets/banner-dark.svg

The fonts are the two in theentheosproject.github.io/src/fonts/, with their licences. make-banner.py is
drasticstatic/my-template's scripts/make-banner.py: it makes the picture play again every three minutes.

The solid that turns on the front page of theentheosproject.com. The reader starts inside it and steps back
until it stands whole. It is computed here from its twelve corners, as his page's own script does. Seen at 45 degrees and
tilted 35.26 degrees the solid is his still mark, point for point, and a quarter turn later it is again. So the last
frame gives way to his own drawing (SPOKES and EDGES below, copied from his page, all rights his) with no morph and no redrawing.

His drawing then never moves. Two small lights keep walking its lines, laid over it, for as long as the page is open.

House rules (my-template/scripts/make-banner.py): motion only inside @media (prefers-reduced-motion: no-preference),
everything outside it in its finished state; no script, no filter, no outside request; an opaque ground; the words stand
still. The turning steps switch visibility, not opacity, so the browser makes no layer for each. Every animation starts at 0 s and carries its own timeline, so --again can wind the whole picture back.
"""
import argparse, base64, math

W, H = 1280, 400
CX, CY, HALF = 236.0, 200.0, 150.0      # the mark's centre, and half its width
K = HALF / 59.4                          # his drawing is 118.8 units across, centred on 60,60
T, START, LAND, FPS = 7.6, 0.6, 6.2, 12
TILT = math.atan(1 / math.sqrt(2))

# His still mark: the two paths of the drawing on https://theentheosproject.com/ (read 2026-12-22). All rights his.
SPOKES = "M60 60L60 25.71 M60 60L89.7 77.15 M60 60L30.3 77.15 M60 60L119.4 60 M60 60L89.7 8.56 M60 60L30.3 8.56 M60 60L0.6 60 M60 60L30.3 111.44 M60 60L89.7 111.44 M60 60L60 94.29 M60 60L30.3 42.85 M60 60L89.7 42.85"
EDGES = "M60 25.71L89.7 77.15 M60 25.71L30.3 77.15 M60 25.71L89.7 8.56 M60 25.71L30.3 8.56 M89.7 77.15L30.3 77.15 M89.7 77.15L119.4 60 M89.7 77.15L89.7 111.44 M30.3 77.15L0.6 60 M30.3 77.15L30.3 111.44 M119.4 60L89.7 8.56 M119.4 60L89.7 111.44 M119.4 60L89.7 42.85 M89.7 8.56L30.3 8.56 M89.7 8.56L89.7 42.85 M30.3 8.56L0.6 60 M30.3 8.56L30.3 42.85 M0.6 60L30.3 111.44 M0.6 60L30.3 42.85 M30.3 111.44L89.7 111.44 M30.3 111.44L60 94.29 M89.7 111.44L60 94.29 M60 94.29L30.3 42.85 M60 94.29L89.7 42.85 M30.3 42.85L89.7 42.85"

# After the opening the figure is never still again, and never moves: two lights, half a circuit apart, walk its own edges
# along one closed road that meets all twelve points once (outer, inner, outer, inner...). As a light reaches a point,
# the point and its spoke to the centre brighten and fade. One circuit takes 24 s, close to one turn of the solid on his
# page. With two lights the picture repeats every 12 s, which divides 180, so the three-minute replay joins without a jump.
ROUND = 24
ROAD = [(119.4, 60), (89.7, 77.15), (89.7, 111.44), (60, 94.29), (30.3, 111.44), (30.3, 77.15),
        (0.6, 60), (30.3, 42.85), (30.3, 8.56), (60, 25.71), (89.7, 8.56), (89.7, 42.85)]

THEMES = {   # the mark's colours are his: his dark page's, and the ones his own light page turns them into
    "dark": dict(g0="#0b2a3a", g1="#010a10", spoke="#C9A24A", edge="#E4C77E", light="#F6F2E8", glow=".16", spark="#FFF6DC", halo=".30",
                 kicker="#7cc4e6", title="#e8f4fa", his="#c2e4f5", foot="#7cc4e6"),
    "light": dict(g0="#f9fcfe", g1="#e8f4fa", spoke="#96742A", edge="#7A5D1E", light="#13263F", glow=".14", spark="#F3DC9A", halo=".45",
                  kicker="#0f6b96", title="#0b2a3a", his="#0c4f70", foot="#0f6b96"),
}
CORNERS = []
for a in (1, -1):
    for b in (1, -1):
        CORNERS += [(a, b, 0), (a, 0, b), (0, a, b)]
PAIRS = [(i, j) for i in range(12) for j in range(i + 1, 12) if abs(math.dist(CORNERS[i], CORNERS[j]) - math.sqrt(2)) < 1e-6]


def solid(turn, scale):
    s = HALF / math.sqrt(2) * scale; out = []
    for a, b, z in CORNERS:
        x = a * math.cos(turn) + z * math.sin(turn); d = -a * math.sin(turn) + z * math.cos(turn)
        out.append((CX + x * s, CY + (b * math.cos(TILT) - d * math.sin(TILT)) * s))
    return out


def turning(theme, archivo, cormorant):
    c = THEMES[theme]; n = round((LAND - START) * FPS); pct = lambda t: f"{100 * t / T:.2f}%"
    f = lambda v: f"{v:.1f}".rstrip("0").rstrip(".")
    groups, keys = [], []
    for k in range(n):
        u = k / n; e = 1 - (1 - u) ** 2.4
        scale = 3.2 - 2.2 * e; turn = math.pi / 4 + math.pi / 2 * e
        p = solid(turn, scale)
        edge = "".join(f"M{f(p[i][0])} {f(p[i][1])}L{f(p[j][0])} {f(p[j][1])}" for i, j in PAIRS)
        spoke = "".join(f"M{f(CX)} {f(CY)}L{f(x)} {f(y)}" for x, y in p)
        faint = 1 if scale <= 1.15 else .25 if scale >= 1.4 else 1 - .75 * (scale - 1.15) / .25
        we, ws = 1.4 + (1.8 * K - 1.4) * u ** 3, .9 + (1.2 * K - .9) * u ** 3
        groups.append(f'<g class="f{k}" visibility="hidden"><g opacity="{faint:.2f}"><path d="{spoke}" stroke="{c["spoke"]}" stroke-width="{ws:.1f}"/><path d="{edge}" stroke="{c["edge"]}" stroke-width="{we:.1f}"/></g></g>')
        a, b = START + k / FPS, START + (k + 1) / FPS
        keys.append(f"@keyframes f{k}{{0%{{visibility:hidden}}{pct(a)}{{visibility:visible}}{pct(b)},to{{visibility:hidden}}}}")
    road = "M" + "L".join(f"{x} {y}" for x, y in ROAD) + "z"
    # each light is a short comet: three strokes of falling length and rising strength, all led by the same head
    comet = [(7.5, 1.7, ".28"), (4.6, 1.8, ".5"), (1.9, 1.9, "1")]
    lights = "".join(f'<path class="go{k}" d="{road}" pathLength="120" stroke="{c["spark"]}" stroke-width="{w}" stroke-opacity="{o}" stroke-dasharray="{d} {60 - d}" stroke-dashoffset="{d}"/>' for k, (d, w, o) in enumerate(comet))
    points = "".join(f'<g class="p{k}" opacity="0"><path d="M60 60L{x} {y}" stroke="{c["spark"]}" stroke-width="1.2" stroke-opacity=".75"/><circle cx="{x}" cy="{y}" r="6.5" fill="{c["edge"]}" fill-opacity="{c["halo"]}"/><circle cx="{x}" cy="{y}" r="2.3" fill="{c["spark"]}"/></g>' for k, (x, y) in enumerate(ROAD))
    go = "".join(f".go{k}{{animation:go{k} {ROUND}s steps(288) infinite}}" for k in range(3)) + "".join(f".p{k}{{animation:p{k} 12s steps(16) infinite}}" for k in range(12))

    def lit(k):   # a light is at point k when t = 2k s (mod 12): up over .7 s, down over 2.6 s, written so it wraps
        at = 2 * (k % 6); up, down = .7, 2.6; f = {}
        value = lambda s: 1 - s / down if 0 <= s <= down else 1 - (12 - s) / up if 12 - s <= up else 0
        for s in sorted({0, 12, at, (at - up) % 12, (at + down) % 12}):
            f[s] = value((s - at) % 12)
        return "".join(f"{100 * s / 12:.2f}%{{opacity:{v:.2f}}}" for s, v in f.items())
    gokeys = "".join(f"@keyframes go{k}{{from{{stroke-dashoffset:{d}}}to{{stroke-dashoffset:{d - 120:.1f}}}}}" for k, (d, _, _) in enumerate(comet)) + "".join(f"@keyframes p{k}{{{lit(k)}}}" for k in range(12))
    b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">The Entheos Project, on GitHub, set up by a friend, Christopher</title>
<desc id="d">His mark, a twelve-pointed figure of gold lines round a centre, turns once and comes to rest beside his words: Keep the walls. Build the doors. Then two small lights keep walking its lines. With reduced motion, the finished picture shows at once.</desc>
<style>
@font-face{{font-family:"Archivo B";font-weight:100 900;src:url(data:font/woff2;base64,{b64(archivo)}) format("woff2")}}
@font-face{{font-family:"Cormorant B";font-weight:600;src:url(data:font/woff2;base64,{b64(cormorant)}) format("woff2")}}
text{{font-family:"Archivo B",Helvetica,Arial,sans-serif}} .his{{font-family:"Cormorant B",Georgia,serif;font-weight:600}}
/* Motion only for readers who have not asked for less. Outside this block everything is in its finished state. */
@media (prefers-reduced-motion: no-preference) {{
{"".join(f".f{k}{{animation:f{k} {T}s step-end both}}" for k in range(n))}
{go}
.living{{animation:living {T}s linear both}}
.mark{{animation:mark {T}s linear both}} .glow{{animation:glow {T}s ease-out both}} .dot{{animation:dot {T}s linear both}}
.w1{{animation:w1 {T}s linear both}} .w2{{animation:w2 {T}s linear both}}
}}
{gokeys}
@keyframes living{{0%,{pct(LAND + .5)}{{opacity:0}}{pct(T)},to{{opacity:1}}}}
@keyframes mark{{0%,{pct(LAND - .02)}{{opacity:0}}{pct(LAND)},to{{opacity:1}}}}
@keyframes glow{{0%,{pct(LAND)}{{opacity:0}}{pct(LAND + .8)}{{opacity:1.6}}to{{opacity:1}}}}
@keyframes dot{{0%{{opacity:0}}{pct(.5)},{pct(LAND)}{{opacity:1}}{pct(LAND + .5)},to{{opacity:0}}}}
@keyframes w1{{0%,{pct(.2)}{{opacity:0}}{pct(.8)},to{{opacity:1}}}}
@keyframes w2{{0%,{pct(.5)}{{opacity:0}}{pct(1.1)},to{{opacity:1}}}}
{"".join(keys)}
</style>
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c["g0"]}"/><stop offset="1" stop-color="{c["g1"]}"/></linearGradient>
<radialGradient id="h"><stop offset="0" stop-color="#C9A24A" stop-opacity="{c["glow"]}"/><stop offset="1" stop-color="#C9A24A" stop-opacity="0"/></radialGradient></defs>
<rect width="{W}" height="{H}" fill="url(#g)"/>
<circle class="glow" cx="{CX:.0f}" cy="{CY:.0f}" r="190" fill="url(#h)"/>
<g fill="none" stroke-linecap="round">{"".join(groups)}</g>
<g class="mark" fill="none" stroke-linecap="round" transform="translate({CX - 60 * K:.3f} {CY - 60 * K:.3f}) scale({K:.5f})"><path d="{SPOKES}" stroke="{c["spoke"]}" stroke-width="1.2"/><path d="{EDGES}" stroke="{c["edge"]}" stroke-width="1.8"/></g>
<g class="living" opacity="0" transform="translate({CX - 60 * K:.3f} {CY - 60 * K:.3f}) scale({K:.5f})"><g fill="none" stroke-linecap="round" stroke-linejoin="round">{lights}</g>{points}</g>
<circle class="dot" cx="{CX:.0f}" cy="{CY:.0f}" r="4" fill="{c["light"]}" opacity="0"/>
<g class="w1"><text x="470" y="122" font-size="17" font-weight="600" letter-spacing="2.4" fill="{c["kicker"]}">ON GITHUB · SET UP BY A FRIEND, CHRISTOPHER</text>
<text x="467" y="190" font-size="66" font-weight="700" letter-spacing="-1.6" fill="{c["title"]}">The Entheos Project</text></g>
<g class="w2"><text class="his" x="469" y="252" font-size="42" fill="{c["his"]}">“Keep the walls. Build the doors.”</text>
<text x="470" y="296" font-size="18" font-weight="500" fill="{c["foot"]}">His words, from theentheosproject.com</text></g>
</svg>
'''


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--theme", default="dark", choices=THEMES)
    ap.add_argument("--archivo", required=True); ap.add_argument("--cormorant", required=True); ap.add_argument("--out", required=True); a = ap.parse_args()
    s = turning(a.theme, a.archivo, a.cormorant); open(a.out, "w", encoding="utf-8").write(s); print(a.out, f"{len(s.encode()) / 1024:.0f} KB")
