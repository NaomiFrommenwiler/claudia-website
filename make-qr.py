#!/usr/bin/env python3
"""
QR code for the business card, in the site's own colours.

    python3 make-qr.py https://claudia-meier.ch

Writes two files into qr/:
  qr-<host>.png   for screen and for printing
  qr-<host>.svg   vector, for a print shop — scales to any size
Error-correction level Q: 25% of the code can be damaged and it still
reads. Level H survives more but needs 37 modules instead of 29 for this
URL, which makes every square 23% smaller at the same printed size — and
small squares are what actually stops a phone reading a card.
"""
import pathlib, re, sys
import qrcode
from qrcode.image.svg import SvgPathImage
from qrcode.constants import ERROR_CORRECT_Q

ESPRESSO = "#4A3E36"   # the site's darkest brown
IVORY    = "#FCFAF6"   # the site's lightest ground

url = sys.argv[1] if len(sys.argv) > 1 else "https://claudia-meier.ch"
if not url.startswith(("http://", "https://")):
    url = "https://" + url

out = pathlib.Path(__file__).parent / "qr"
out.mkdir(exist_ok=True)
stem = "qr-" + re.sub(r'[^a-z0-9]+', '-', url.split("//", 1)[1].lower()).strip('-')

def build():
    q = qrcode.QRCode(version=None, error_correction=ERROR_CORRECT_Q, box_size=20, border=3)
    q.add_data(url)
    q.make(fit=True)
    return q

png = build().make_image(fill_color=ESPRESSO, back_color=IVORY)
png.save(out / f"{stem}.png")

svg = build().make_image(image_factory=SvgPathImage)
svg.save(str(out / f"{stem}.svg"))

print(f"{url}")
print(f"  {out / (stem + '.png')}  ({png.size[0]}x{png.size[1]} px)")
print(f"  {out / (stem + '.svg')}  (vector)")
