"""Draw the README's header: img/hero-light.svg and img/hero-dark.svg.

    uv run --with fonttools --with brotli --with uharfbuzz scripts/hero.py AnekLatin.woff2

The drawing is how a language model reads: each word looks back at itself and every word before it, and a bigger
dot means it looks harder. "them" looks at "things". The sizes are drawn by hand, not taken from a real model.
Text becomes outlines, because a picture on GitHub can't load fonts. Anek Latin is under the SIL Open Font License.
"""
import io
import sys
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

OUT = Path(__file__).resolve().parent.parent / "img"
WORDS = "I build things and put them live".split()
LOOKS = [[6], [4, 7], [2, 7, 6], [2, 3, 4, 5], [3, 4, 5, 3, 6], [2, 3, 11, 2, 5, 5], [2, 4, 6, 2, 6, 4, 7]]  # dot radius
FROM, TO = WORDS.index("them"), WORDS.index("things")
W, H, X0, Y0, STEP_X, STEP_Y = 880, 318, 548, 34, 41, 39
THEMES = {"light": ("#1f2328", "#59636e", "#b3bbc4", "#1a7f4b"), "dark": ("#f0f6fc", "#9198a1", "#59626d", "#b8f35a")}


class Type:
    def __init__(self, path, **axes):
        font = TTFont(path)
        self.font = instantiateVariableFont(font, {a.axisTag: axes.get(a.axisTag, a.defaultValue) for a in font["fvar"].axes})
        self.font.flavor = None
        data = io.BytesIO()
        self.font.save(data)
        self.shaper, self.glyphs = hb.Font(hb.Face(data.getvalue())), self.font.getGlyphSet()

    def path(self, text, x, y, size):
        buffer = hb.Buffer()
        buffer.add_str(text)
        buffer.guess_segment_properties()
        hb.shape(self.shaper, buffer)
        scale, pen = size / self.font["head"].unitsPerEm, SVGPathPen(self.glyphs, lambda n: f"{n:.1f}".rstrip("0").rstrip("."))
        for info, pos in zip(buffer.glyph_infos, buffer.glyph_positions):
            glyph = self.glyphs[self.font.getGlyphName(info.codepoint)]
            glyph.draw(TransformPen(pen, (scale, 0, 0, -scale, x + pos.x_offset * scale, y)))
            x += pos.x_advance * scale
        return pen.getCommands()


def draw(ink, soft, dot, accent, name, text, label):
    at = lambda row, col: (X0 + col * STEP_X, Y0 + row * STEP_Y)
    (tx, ty), (fx, fy) = at(TO, TO), at(FROM, FROM)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
           "<style>@media (prefers-reduced-motion:no-preference){.r{animation:r .5s ease-out both}"
           "@keyframes r{from{opacity:0}}.l{stroke-dasharray:400;animation:l .9s 2.3s ease-out both}"
           "@keyframes l{from{stroke-dashoffset:400}to{stroke-dashoffset:0}}}</style>",
           f'<path fill="{ink}" d="{name.path("Arush", 1, 118, 132)}{name.path("Karnatak", -3, 222, 132)}"/>',
           f'<path fill="{soft}" d="{text.path("AI engineer at Gravity AI", 0, 276, 31)}"/>',
           f'<path class="l" fill="none" stroke="{accent}" stroke-width="2" d="M{fx} {fy}H{tx}V{ty}"/>']
    for row, word in enumerate(WORDS):
        out.append(f'<g class="r" style="animation-delay:{row * .3:.1f}s">')
        for col, radius in enumerate(LOOKS[row]):
            x, y = at(row, col)
            lit = (row, col) in ((FROM, TO), (FROM, FROM), (TO, TO))
            out.append(f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{accent if lit else dot}"/>')
        x, y = at(row, row)
        out.append(f'<path fill="{accent if row in (FROM, TO) else ink}" d="{label.path(word, x + 17, y + 7, 23)}"/></g>')
    return "\n".join(out + ["</svg>\n"])


if __name__ == "__main__":
    name, text, label = (Type(sys.argv[1], wght=w, wdth=d) for w, d in ((750, 80), (450, 100), (550, 100)))
    for theme, colours in THEMES.items():
        (OUT / f"hero-{theme}.svg").write_text(draw(*colours, name, text, label), encoding="utf-8", newline="\n")
