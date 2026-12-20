"""Refresh the QR inside the illustrated coffee ticket: python -m pip install segno
Run python tools/make_coffee_card.py after updating .github/FUNDING.yml.
The surrounding vector art and lettering are deliberately independent of Segno.
"""

import json
from pathlib import Path
import re
from urllib.parse import urlparse

import segno

ROOT = Path(__file__).resolve().parents[1]
CARD = ROOT / 'assets' / 'buy-me-a-coffee.svg'
START = '<!-- stripe-qr:start -->'
END = '<!-- stripe-qr:end -->'


def funding_url():
    custom = (ROOT / '.github' / 'FUNDING.yml').read_text(encoding='utf-8')
    # FUNDING.yml uses an inline JSON array for its sole custom link.
    url, = json.loads(re.search(r'^custom:\s*(\[.*\])$', custom, re.M)[1])
    if urlparse(url).netloc != 'buy.stripe.com' or not url.startswith('https://'):
        raise ValueError('Expected a Stripe payment link in .github/FUNDING.yml')
    return url


def qr_svg(url):
    matrix = segno.make_qr(url, error='q').matrix
    size = len(matrix)
    # 132 x 132 in a 176 x 176 white well. Keep >= 4 blank modules per edge.
    unit = min(132 / size, 176 / (size + 8))
    runs = []
    for y, row in enumerate(matrix):
        for run in re.finditer('1+', ''.join(map(str, row))):
            length = run.end() - run.start()
            runs.append(f'M{run.start()} {y}h{length}v1h-{length}z')
    return (f'<g id="stripe-qr" transform="translate(474 108) scale({unit:g}) '
            f'translate({-size/2:g} {-size/2:g})" shape-rendering="crispEdges">\n'
            f'<path fill="#19172f" d="{"".join(runs)}"/>\n</g>')


if __name__ == '__main__':
    before, buf = CARD.read_text(encoding='utf-8').split(START)
    _, after = buf.split(END)
    url = funding_url()
    if f'href="{url}"' not in (ROOT / 'README.md').read_text(encoding='utf-8'):
        raise SystemExit('Update the README.md support link to match FUNDING.yml first.')
    CARD.write_text(f'{before}{START}\n{qr_svg(url)}\n{END}{after}', encoding='utf-8')
