"""Render the two self-contained profile banners from the original portrait."""

import argparse
import base64
from io import BytesIO
from pathlib import Path
from random import Random

from PIL import Image, ImageOps


ROOT = Path(__file__).resolve().parents[1]
THEMES = {
    "dark": ("#08141b", "#10232c", "#2a454d", "#ecfff9", "#a1bbb9", "#59eac4"),
    "light": ("#edf6f4", "#fbfffd", "#adcbc6", "#142e34", "#445e64", "#006b59"),
}


def load_portrait(path):
    with Image.open(path) as original:
        image = ImageOps.exif_transpose(original).convert("RGB")
        return ImageOps.fit(
            image, (560, 512), Image.Resampling.LANCZOS, centering=(0.42, 0.02)
        )


def binary_layers(portrait):
    samples = ImageOps.grayscale(portrait).resize((40, 32), Image.Resampling.BOX)
    random = Random(17)
    rows = []
    for y in range(samples.height):
        digits = []
        for x in range(samples.width):
            light = samples.getpixel((x, y)) / 255
            if random.random() < 0.12 + 0.88 * light:
                digit = random.choice("01")
                digits.append(
                    f'<tspan x="{507 + x * 7}" opacity="{0.24 + 0.76 * light:.2f}">{digit}</tspan>'
                )
        rows.append(
            f'<text y="{85 + y * 8}" class="bits" style="animation-delay:{y * 24}ms">'
            + "".join(digits) + "</text>"
        )
    return "".join(rows)


def render(theme, portrait):
    background, panel, line, ink, muted, accent = THEMES[theme]
    photo = BytesIO()
    portrait.save(photo, format="JPEG", quality=87, optimize=True)
    encoded = base64.b64encode(photo.getvalue()).decode("ascii")
    binary = binary_layers(portrait)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 400" width="820" height="400" role="img" aria-labelledby="title description">
  <title id="title">Abdoullah Bahny — Field Terminal</title>
  <desc id="description">Full-Stack Developer in Morocco, YouCode – UM6P. Building, Learning. A binary animation resolves into Abdoullah’s portrait.</desc>
  <style>
    text {{ font-family: ui-monospace, Consolas, monospace; }}
    .bits {{ opacity:0; animation:decode 2.65s both; }}
    .photo {{ animation:resolve 3.4s both; }}
    .status {{ transform-box:fill-box; transform-origin:left; animation:type 1.65s steps(19,end) 850ms both; }}
    .live {{ animation:pulse 1.7s ease-in-out 4; }}
    .marker {{ animation:travel 6s ease-in-out 2; }}
    .cursor {{ animation:sweep 6s ease-in-out 1.1s 2 both; }}
    @keyframes decode {{ 0%,100% {{opacity:0}} 25%,70% {{opacity:1}} }}
    @keyframes resolve {{ 0%,58% {{opacity:0}} 100% {{opacity:1}} }}
    @keyframes type {{ from {{clip-path:inset(0 100% 0 0)}} to {{clip-path:inset(0)}} }}
    @keyframes pulse {{ 50% {{opacity:.35}} }}
    @keyframes travel {{ 50% {{transform:translateX(52px)}} }}
    @keyframes sweep {{
      0%,100% {{transform:translate(530px,197px);opacity:0}}
      15% {{transform:translate(542px,182px);opacity:1}}
      46% {{transform:translate(720px,123px);opacity:1}}
      65% {{transform:translate(751px,224px);opacity:1}}
      85% {{transform:translate(620px,311px);opacity:1}}
    }}
    @media (prefers-reduced-motion:reduce) {{
      * {{animation:none!important}}
      .cursor {{display:none}}
    }}
  </style>
  <defs>
    <pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M20 0H0V20" fill="none" stroke="{line}" opacity=".42"/>
    </pattern>
    <clipPath id="portrait"><rect x="500" y="72" width="280" height="256" rx="8"/></clipPath>
  </defs>
  <rect x="1" y="1" width="818" height="398" rx="22" fill="{background}" stroke="{line}"/>
  <rect x="19" y="19" width="782" height="362" rx="13" fill="url(#grid)"/>
  <rect x="29" y="29" width="762" height="28" rx="6" fill="{panel}" stroke="{line}"/>
  <text x="45" y="48" fill="{accent}" font-size="12" letter-spacing="2">FIELD TERMINAL</text>
  <circle class="live" cx="724" cy="43" r="4" fill="{accent}"/>
  <text x="736" y="48" fill="{ink}" font-size="12" letter-spacing="2">LIVE</text>
  <rect x="29" y="72" width="451" height="256" rx="8" fill="{panel}" stroke="{line}"/>
  <path d="M48 99h23m-23 0v18m412 193h-23m23 0v-18" fill="none" stroke="{accent}"/>
  <text x="62" y="133" fill="{muted}" font-size="13">@abdoullah111</text>
  <text x="59" y="182" fill="{ink}" font-size="37" font-weight="700" letter-spacing="-1">ABDOULLAH BAHNY</text>
  <text x="62" y="218" fill="{accent}" font-size="18">Full-Stack Developer</text>
  <text x="62" y="246" fill="{muted}" font-size="14">Morocco · YouCode – UM6P</text>
  <text x="62" y="294" fill="{ink}" font-size="15">Building, Learning</text>
  <rect x="500" y="72" width="280" height="256" rx="8" fill="#0a1a20"/>
  <g clip-path="url(#portrait)">
    <image class="photo" href="data:image/jpeg;base64,{encoded}" x="500" y="72" width="280" height="256"/>
    <g fill="#7bf6d1" font-size="7">{binary}</g>
    <g class="cursor" fill="#a8ffdf">
      <path d="M0 0v16l4-4 4 7 3-2-4-7h6z" stroke="#082420" stroke-width="1.5"/>
      <path d="M-7 6h4v4h-4z M-15 10h3v3h-3z M-24 14h2v2h-2z" opacity=".65"/>
    </g>
  </g>
  <rect x="500" y="72" width="280" height="256" rx="8" fill="none" stroke="{line}"/>
  <path d="M509 94v-13h13m237 0h13v13m0 212v13h-13m-237 0h-13v-13" fill="none" stroke="{accent}" stroke-width="2"/>
  <rect x="29" y="345" width="762" height="29" rx="6" fill="{panel}" stroke="{line}"/>
  <text x="45" y="364" fill="{accent}" font-size="14">›</text>
  <text class="status" x="61" y="364" fill="{ink}" font-size="13">STILL DEVELOPING...</text>
  <path d="M485 359h270" stroke="{line}" stroke-dasharray="3 5"/>
  <g class="marker" font-size="13" fill="{accent}">
    <rect x="499" y="350" width="113" height="19" rx="4" fill="{panel}"/>
    <text x="507" y="364">&lt;/&gt;</text><text x="549" y="364">{{ }}</text><text x="594" y="364">$</text>
  </g>
</svg>
'''


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("portrait", type=Path, help="Path to the original portrait image")
    args = parser.parse_args()
    portrait = load_portrait(args.portrait)
    assets = ROOT / "assets"
    assets.mkdir(exist_ok=True)
    for theme in THEMES:
        (assets / f"terminal-{theme}.svg").write_text(render(theme, portrait), encoding="utf-8")


if __name__ == "__main__":
    main()
