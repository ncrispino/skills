#!/usr/bin/env python3
"""Small helper library for clean, consistent research figures in SVG.

Why it exists: most problems in hand-written SVG figures are text running out of
its box. Every text call here is measured, and pass `maxw` to get a warning when
it does not fit. Save writes SVG, PNG and PDF in one call.

    from figlib import *
    f = Fig(1000, 320)
    f.card(20, 20, 300, 120)
    f.text(36, 46, "A short title", 15, bold=True, maxw=268)
    f.save("figure")

Canvas is 1000 units wide. At a 6.5 in text width, 1 unit is 0.47 pt, so size 14
prints at 6.6 pt. Do not go below 12.5.
Needs Pillow, and rsvg-convert or cairosvg. Uses Inter if installed.
"""
import math, shutil, subprocess, sys
from html import escape
from pathlib import Path
from PIL import ImageFont

# ---- palette: one meaning per color, kept across all figures of a paper ----
INK, SLATE, LINE, GRAY = "#1b2333", "#5d6679", "#dbe1ea", "#98a2b3"
BLUE, BLUE_BG = "#3a62d0", "#edf2fe"        # what one side says or sees
GREEN, GREEN_BG = "#0c8070", "#e4f5f1"      # what really happened, or our method
RED, RED_BG = "#d03a5c", "#fff0f3"          # the problem, and nothing else
AMBER, AMBER_BG = "#b06600", "#fff7e8"      # category 1, or an outside cause
PURPLE, PURPLE_BG = "#7049d0", "#f5f1fe"    # category 2
NOTE, NOTE_BG = "#8a6d1a", "#fff6d6"        # placeholders only


def _font(*names):
    """Find a font by exact family and style; '' if none is installed."""
    if not shutil.which("fc-match"):
        return ""
    for n in names:
        out = subprocess.run(["fc-match", "-f", "%{family}|%{file}", n],
                             capture_output=True, text=True).stdout
        fam, _, path = out.partition("|")
        if n.split(":")[0].lower() in fam.lower():
            return path
    return ""


_FALL = ("Liberation Sans", "Arial", "DejaVu Sans")
_FILES = {
    "r": _font("Inter:style=Regular", *_FALL),
    "b": _font("Inter:style=SemiBold", *(x + ":bold" for x in _FALL)),
    "i": _font("Inter:style=Italic", *(x + ":italic" for x in _FALL)),
    "m": _font("JetBrains Mono", "Liberation Mono", "DejaVu Sans Mono"),
}
_CACHE = {}


def width(s, size=14, bold=False, italic=False, mono=False):
    """Printed width of a string, in canvas units."""
    k = "m" if mono else "b" if bold else "i" if italic else "r"
    if not _FILES[k]:
        return len(s) * size * (0.6 if mono else 0.56)
    if k not in _CACHE:
        _CACHE[k] = ImageFont.truetype(_FILES[k], 200)
    return _CACHE[k].getlength(s) * size / 200


class Fig:
    def __init__(self, w=1000, h=400):
        self.w, self.h, self.o, self.warnings = w, h, [], []

    # ---- text ----
    def text(self, x, y, s, size=14, bold=False, italic=False, mono=False,
             color=INK, anchor="start", maxw=None):
        tw = width(s, size, bold, italic, mono)
        left = x - (tw if anchor == "end" else tw / 2 if anchor == "middle" else 0)
        if maxw and tw > maxw:
            self.warnings.append(f"too wide by {tw - maxw:.0f}: {s!r}")
        if left < 2 or left + tw > self.w - 2:
            self.warnings.append(f"off the canvas: {s!r}")
        if size < 12.5:
            self.warnings.append(f"too small to print ({size}): {s!r}")
        fam = ' font-family="JetBrains Mono, Liberation Mono, monospace"' if mono else ""
        wt = ' font-weight="600"' if bold else ""
        it = ' font-style="italic"' if italic else ""
        self.o.append(
            f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}" text-anchor="{anchor}"'
            f'{fam}{wt}{it}'
            f' xml:space="preserve">{escape(s)}</text>')
        return tw

    def para(self, x, y, w, s, size=14, lead=None, **k):
        """Wrapped text. Returns the y of the next line."""
        lead = lead or size * 1.3
        line, lines = "", []
        for q in s.split():
            t = (line + " " + q).strip()
            if line and width(t, size, k.get("bold"), k.get("italic"), k.get("mono")) > w:
                lines.append(line); line = q
            else:
                line = t
        for i, l in enumerate(lines + [line]):
            self.text(x, y + i * lead, l, size, **k)
        return y + (len(lines) + 1) * lead

    def pair(self, x, y, label, value, color=INK, gap=5, size=14, vsize=None):
        """'Really: the test set got easier': plain label, bold value."""
        self.text(x, y, label, size, color=color)
        self.text(x + width(label, size) + gap, y, value, vsize or size, bold=True, color=color)

    # ---- shapes ----
    def box(self, x, y, w, h, fill="#fff", stroke=LINE, sw=1.2, r=9, dash=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" '
                      f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def zone(self, x, y, w, h, fill):
        """Soft background that groups things. No outline."""
        self.box(x, y, w, h, fill, "none", 0, 14)

    def card(self, x, y, w, h, stroke=LINE, sw=1.2):
        self.box(x, y, w, h, "#fff", stroke, sw, 9)

    def strip(self, x, y, w, label, value, color, fill, h=29):
        """Conclusion line across the bottom of a card."""
        self.o.append(f'<path d="M{x} {y} H{x+w} V{y+h-9} Q{x+w} {y+h} {x+w-9} {y+h} '
                      f'H{x+9} Q{x} {y+h} {x} {y+h-9}Z" fill="{fill}"/>')
        self.pair(x + 12, y + h / 2 + 5, label, value, color)

    def pill(self, x, y, s, color, size=13.5):
        w = width(s, size, True) + 18
        self.box(x, y, w, 22, color, "none", 0, 11)
        self.text(x + w / 2, y + 16, s, size, bold=True, color="#fff", anchor="middle")
        return w

    def tag(self, x, y, w, s="Example"):
        """Quiet divider between the general case and its example."""
        self.line([(x, y), (x + w, y)], LINE, 1.2, arrow=False)
        tw = width(s, 12.5, True) + 18
        self.box(x + 6, y - 10, tw, 20, "#e8ecf3", "none", 0, 10)
        self.text(x + 6 + tw / 2, y + 4.5, s, 12.5, bold=True, color=SLATE, anchor="middle")

    def chip(self, x, y, w, s, state="ok", h=25):
        """state: ok, bad (wrong) or gap (missing, dashed)."""
        fill, st, dash, col = {"ok": ("#fff", LINE, "", INK), "bad": (RED_BG, RED, "", RED),
                               "gap": (RED_BG, RED, "4 3", RED)}[state]
        self.box(x, y, w, h, fill, st, 1.2 if state == "ok" else 1.5, 6, dash)
        self.text(x + w / 2, y + h / 2 + 4.5, s, 13, bold=state != "ok", color=col,
                  anchor="middle", maxw=w - 8)

    def placeholder(self, x, y, w, h, s):
        self.box(x, y, w, h, NOTE_BG, NOTE, 1.2, 9, "5 4")
        self.text(x + w / 2, y + h / 2 + 5, s, 13.5, color=NOTE, anchor="middle", maxw=w - 12)

    def line(self, pts, color=SLATE, sw=2, dash="", arrow=True, both=False):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.o.append('<path d="M' + " L".join(f"{x} {y}" for x, y in pts) +
                      f'" fill="none" stroke="{color}" stroke-width="{sw}"{d}/>')

        def head(a, b):
            t = math.atan2(b[1] - a[1], b[0] - a[0])
            p = [(b[0] - 9 * math.cos(t + g), b[1] - 9 * math.sin(t + g)) for g in (.42, -.42)]
            self.o.append(f'<path d="M{b[0]} {b[1]} L{p[0][0]:.1f} {p[0][1]:.1f} '
                          f'L{p[1][0]:.1f} {p[1][1]:.1f}Z" fill="{color}"/>')
        if arrow: head(pts[-2], pts[-1])
        if both: head(pts[1], pts[0])

    def cross(self, x, y, r=8, color=RED, sw=3):
        self.line([(x - r, y - r), (x + r, y + r)], color, sw, arrow=False)
        self.line([(x + r, y - r), (x - r, y + r)], color, sw, arrow=False)

    def check(self, x, y, color=GREEN, s=1):
        self._g(x, y, '<path d="M-6 0 L-1.5 5 L7 -6"/>', color, s, "none", 2.6)

    # ---- icons, all centered on (x, y), about 40 units tall at s=1 ----
    def _g(self, x, y, inner, color, s=1, fill="#fff", sw=1.8):
        self.o.append(f'<g transform="translate({x} {y}) scale({s})" fill="{fill}" stroke="{color}" '
                      f'stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round">{inner}</g>')

    def icon(self, name, x, y, color=GREEN, s=1):
        c = color
        self._g(x, y, {
            "robot": f'<path d="M0 -14 V-20"/><circle cy="-22" r="2.6" fill="{c}"/><rect x="-17" y="-14" width="34" height="26" rx="7"/><path d="M-21 -4 V4 M21 -4 V4"/><circle cx="-7" cy="-2" r="2.6" fill="{c}"/><circle cx="7" cy="-2" r="2.6" fill="{c}"/><path d="M-6 6 H6"/>',
            "person": '<circle cy="-10" r="8"/><path d="M-15 16 C-15 0 15 0 15 16Z"/>',
            "file": '<path d="M-13 -18 H5 L13 -10 V18 H-13Z M5 -18 V-10 H13 M-6 -2 H6 M-6 6 H6"/>',
            "terminal": '<rect x="-24" y="-19" width="48" height="38" rx="5"/><path d="M-24 -9 H24 M-15 -1 L-9 4 L-15 9 M-4 9 H8"/>',
            "server": f'<rect x="-15" y="-18" width="30" height="16" rx="3"/><rect x="-15" y="2" width="30" height="16" rx="3"/><circle cx="-8" cy="-10" r="2" fill="{c}"/><circle cx="-8" cy="10" r="2" fill="{c}"/><path d="M0 -10 H9 M0 10 H9"/>',
            "globe": '<circle r="15"/><path d="M-15 0 H15 M0 -15 C-9 -5 -9 5 0 15 C9 5 9 -5 0 -15"/>',
            "package": '<path d="M-14 -8 L0 -15 L14 -8 V8 L0 15 L-14 8Z M-14 -8 L0 -1 L14 -8 M0 -1 V15"/>',
            "key": '<circle cx="-7" r="6"/><path d="M-1 0 H13 M8 0 V6 M13 0 V5"/>',
            "eye": f'<path d="M-15 0 Q0 -16 15 0 Q0 16 -15 0Z"/><circle r="4.6" fill="{c}"/>',
            "stop": '<path d="M-8 -20 H8 L20 -8 V8 L8 20 H-8 L-20 8 V-8Z"/><path d="M-9 0 H9" stroke="#fff" stroke-width="4.5"/>',
        }[name], c, s, c if name == "stop" else "#fff")

    def state(self, x, y, changed=False, color=AMBER):
        """A small grid that stands for 'the state of something'; one cell changed."""
        self.box(x - 30, y - 24, 60, 48, "#fff", GREEN, 1.6, 7)
        for a in range(3):
            for b in range(2):
                hot = changed and (a, b) == (1, 1)
                self.box(x - 21 + a * 15, y - 15 + b * 16, 12, 13, color if hot else "#8fcabf", "none", 0, 3)

    # ---- output ----
    def svg(self):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" '
                f'height="{self.h}" font-family="Inter, Liberation Sans, Arial, Helvetica, sans-serif">'
                f'<rect width="{self.w}" height="{self.h}" fill="#fff"/>' + "\n".join(self.o) + "</svg>")

    def save(self, stem, png_width=2000):
        stem = str(stem)
        Path(stem + ".svg").write_text(self.svg(), encoding="utf-8")
        if shutil.which("rsvg-convert"):
            subprocess.run(["rsvg-convert", "-w", str(png_width), stem + ".svg", "-o", stem + ".png"], check=True)
            subprocess.run(["rsvg-convert", "-f", "pdf", stem + ".svg", "-o", stem + ".pdf"], check=True)
        else:
            import cairosvg
            cairosvg.svg2png(url=stem + ".svg", write_to=stem + ".png", output_width=png_width)
            cairosvg.svg2pdf(url=stem + ".svg", write_to=stem + ".pdf")
        for w in self.warnings:
            print("WARNING", w, file=sys.stderr)
        print(f"wrote {stem}.svg, .png, .pdf ({len(self.warnings)} warnings). Now look at the PNG.")
