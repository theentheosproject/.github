#!/usr/bin/env python3
"""draw-constellation.py: twelve stars, one for each repository of this home, each with a thin line to one lit doorway.

    python3 -I scripts/draw-constellation.py --out raw.svg
    python3 -I make-banner.py --again 180 --from raw.svg --out profile/assets/banner-constellation.svg

make-banner.py is drasticstatic/my-template's scripts/make-banner.py: it makes the picture play again every three minutes.
Nothing of his is in it, and the stars are deliberately not placed as his mark.
After the opening the stars brighten in turn, one a second, and the light round the doorway breathes, without end. When the number of repositories changes,
change STARS. House rules: motion only inside @media (prefers-reduced-motion: no-preference), everything outside it in its
finished state; no script, no filter, no outside request; system fonts.
"""
import argparse

# twelve stars, scattered by hand as a plain night sky, and the doorway every line leads to
STARS = [(704, 62), (668, 142), (742, 206), (770, 116), (818, 44), (842, 172), (884, 98), (908, 218), (936, 40), (968, 150), (1010, 82), (1026, 212)]
DOOR = (1104, 86, 44, 92)                # x, y, width, height


def constellation():
    x, y, w, h = DOOR; g0, g1, line, soft, tint = "#0b2a3a", "#010a10", "#0f6b96", "#7cc4e6", "#e8f4fa"
    T = 3.4; pct = lambda t: f"{100 * t / T:.2f}%"
    lines = "".join(f'<path class="l{i}" pathLength="100" stroke-dasharray="100" d="M{a} {b}L{x + 6} {y + 24 + 4 * i}"/>' for i, (a, b) in enumerate(STARS))
    stars = "".join(f'<circle class="s{i}" cx="{a}" cy="{b}" r="{4.6 if i % 3 else 6}"/>' for i, (a, b) in enumerate(STARS))
    plays = "".join(f".s{i}{{animation:s{i} {T}s linear both}}.l{i}{{animation:l{i} {T}s linear both}}" for i in range(len(STARS)))
    keys = "".join(f"@keyframes s{i}{{0%,{pct(.1 * i)}{{opacity:0}}{pct(.1 * i + .5)},to{{opacity:1}}}}@keyframes l{i}{{0%,{pct(.6 + .1 * i)}{{stroke-dashoffset:100}}{pct(1.5 + .1 * i)},to{{stroke-dashoffset:0}}}}" for i in range(len(STARS)))
    twinkle = "".join(f".t{i}{{animation:t{i} 12s steps(12) infinite}}" for i in range(len(STARS)))
    over = "".join(f'<circle class="t{i}" cx="{a}" cy="{b}" r="11" fill="{soft}" opacity="0"/>' for i, (a, b) in enumerate(STARS))
    for i in range(len(STARS)):   # one star a second, in turn, for ever: up over .8 s, down over 1.8 s, wrapped at 12 s
        at = i + .8 if i < 10 else i - 11.2; f = lambda s: max(0, 1 - s / 1.8) if s <= 1.8 else max(0, 1 - (12 - s) / .8)
        stops = sorted({0, 12, at % 12, (at - .8) % 12, (at + 1.8) % 12})
        keys += f"@keyframes t{i}{{" + "".join(f"{100 * s / 12:.2f}%{{opacity:{.5 * f((s - at) % 12):.2f}}}" for s in stops) + "}"
    keys += "@keyframes breath{0%,to{opacity:.10}50%{opacity:.42}}"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="260" viewBox="0 0 1200 260" role="img" aria-labelledby="t d">
<title id="t">The Entheos Project, on GitHub, set up by a friend, Christopher</title>
<desc id="d">A friend's doorway beside his own site. The picture: twelve stars, one for each repository, each joined by a thin line to one lit doorway. With reduced motion, the finished picture shows at once.</desc>
<style>
text{{font-family:"Helvetica Neue",Helvetica,Arial,sans-serif}}
/* Motion only for readers who have not asked for less. Outside this block everything is in its finished state. */
@media (prefers-reduced-motion: no-preference) {{
{plays} .d{{animation:d {T}s linear both}} .living{{animation:d {T}s linear both}}
{twinkle} .breath{{animation:breath 12s steps(48) infinite}}
}}
{keys}@keyframes d{{0%,{pct(1.4)}{{opacity:0}}{pct(2.8)},to{{opacity:1}}}}
</style>
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{g0}"/><stop offset="1" stop-color="{g1}"/></linearGradient>
<linearGradient id="k" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c2e4f5"/><stop offset="1" stop-color="#ffffff"/></linearGradient>
<radialGradient id="b"><stop offset="0" stop-color="#c2e4f5"/><stop offset="1" stop-color="#c2e4f5" stop-opacity="0"/></radialGradient></defs>
<rect width="1200" height="260" fill="url(#g)"/><rect width="12" height="260" fill="{line}"/>
<g fill="none" stroke="{soft}" stroke-opacity=".38" stroke-width="1.2">{lines}</g><g fill="{tint}">{stars}</g>
<g class="living">{over}<circle class="breath" cx="{x + w / 2 + 6}" cy="{y + h / 2}" r="70" fill="url(#b)" opacity=".10"/></g>
<g class="d"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#k)"/><path d="M{x} {y}L{x + 17} {y - 8}V{y + h + 9}L{x} {y + h}z" fill="{line}"/><path d="M1060 {y + h}H1180" stroke="{soft}" stroke-opacity=".5"/></g>
<text x="56" y="88" font-size="15" font-weight="700" letter-spacing="2.6" fill="{soft}">ON GITHUB · SET UP BY A FRIEND, CHRISTOPHER</text>
<text x="54" y="143" font-size="48" font-weight="800" fill="{tint}">The Entheos Project</text>
<text x="56" y="182" font-size="20" fill="#c2e4f5">A friend's doorway beside his own site,</text>
<text x="56" y="209" font-size="20" fill="#c2e4f5">theentheosproject.com</text>
</svg>
'''


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); a = ap.parse_args()
    open(a.out, "w", encoding="utf-8").write(constellation()); print(a.out)
