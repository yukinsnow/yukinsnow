"""Generate assets/buy-me-a-coffee.svg: a wide support card with a vector QR.
Usage: python tools/make_coffee_card.py   (needs `segno`)"""
import segno, pathlib

URL = "https://buy.stripe.com/aFa9AV1vKfSDfTY88Tc3m00"
W, H = 1200, 400
INK, GREEN, MUTED, LINE, PAPER, MIST = "#26372c", "#386c4c", "#788078", "#dfe4db", "#f8f9f5", "#edf1e7"

qr = segno.make(URL, error="q")
m = [list(r) for r in qr.matrix]
n = len(m)
QS = 264                      # QR drawing size
cx, cy = 962, 200             # QR card centre
cell = QS / n
ox, oy = cx - QS / 2, cy - QS / 2

def finder(r, c):
    return any(r0 <= r < r0 + 7 and c0 <= c < c0 + 7
               for r0, c0 in ((0, 0), (0, n - 7), (n - 7, 0)))

# data modules as rounded dots, finder patterns drawn separately
dots = []
for r in range(n):
    for c in range(n):
        if m[r][c] and not finder(r, c):
            x, y = ox + c * cell, oy + r * cell
            dots.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{cell+.4:.2f}" height="{cell+.4:.2f}" rx="{cell*.12:.2f}"/>')

finders = []
for r0, c0 in ((0, 0), (0, n - 7), (n - 7, 0)):
    x, y = ox + c0 * cell, oy + r0 * cell
    finders.append(
        f'<rect x="{x+cell/2:.2f}" y="{y+cell/2:.2f}" width="{cell*6:.2f}" height="{cell*6:.2f}" rx="{cell*1.1:.2f}" fill="none" stroke="{INK}" stroke-width="{cell:.2f}"/>'
        f'<rect x="{x+cell*2:.2f}" y="{y+cell*2:.2f}" width="{cell*3:.2f}" height="{cell*3:.2f}" rx="{cell*.5:.2f}" fill="{GREEN}"/>')

card = QS + 56
font = "'Noto Sans SC','Noto Sans CJK SC','PingFang SC','Microsoft YaHei',sans-serif"
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">请我喝咖啡 · Buy me a coffee</title>
<desc id="d">扫码通过 Stripe 支持 yukinsnow。Scan to support yukinsnow via Stripe.</desc>
<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="18" fill="{PAPER}" stroke="{LINE}"/>
<g font-family="{font}">
<g fill="none" stroke="#699368" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M48 56h13v7a5 5 0 0 1-5 5h-3a5 5 0 0 1-5-5z"/><path d="M61 58h1.5a3 3 0 0 1 0 6H61"/><path d="M52 52c-1.5-2 1.5-3 0-5M57 52c-1.5-2 1.5-3 0-5"/></g>
<text x="74" y="66" fill="{MUTED}" font-size="12" letter-spacing="2.5">SUPPORT · 支持创作</text>
<text x="48" y="146" fill="{INK}" font-size="46" font-weight="700">请我喝杯咖啡</text>
<text x="48" y="200" fill="{GREEN}" font-size="34" font-weight="700">Buy me a coffee</text>
<text x="50" y="252" fill="{MUTED}" font-size="16">如果这些小工具帮到了你，一杯咖啡就能让它们继续被认真打磨。</text>
<text x="50" y="278" fill="{MUTED}" font-size="15">If my tools helped you, a coffee keeps them getting polished.</text>
<path d="M48 312H640" stroke="{LINE}"/>
<rect x="48" y="332" width="176" height="34" rx="17" fill="{GREEN}"/>
<text x="136" y="354" fill="#ffffff" font-size="14" font-weight="700" text-anchor="middle">扫码 · Scan to pay</text>
<text x="240" y="354" fill="{MUTED}" font-size="13">Stripe 安全支付 · Secure checkout</text>
</g>
<circle cx="{cx}" cy="{cy}" r="{card/2+40}" fill="{MIST}"/>
<circle cx="{cx}" cy="{cy}" r="{card/2+62}" fill="none" stroke="{LINE}"/>
<rect x="{cx-card/2}" y="{cy-card/2}" width="{card}" height="{card}" rx="22" fill="#ffffff" stroke="#d8e0ce"/>
<g fill="{INK}">{"".join(dots)}</g>
{"".join(finders)}
</svg>
'''
out = pathlib.Path(__file__).resolve().parent.parent / "assets" / "buy-me-a-coffee.svg"
out.write_text(svg)
print(out, n, len(svg))
