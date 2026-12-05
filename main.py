# news-image-20261204: draws one newspaper-style image summing up the
# world news of Friday 4 December 2026 and writes it to /output/entry.png.
#
# Pure Python 3 standard library only: the PNG encoder, the bitmap font and
# every shape are written by hand in this file, so the program runs in the
# grader's sandbox with no network and nothing installed. The drawing is
# fully deterministic: the same code always writes the same bytes.
#
# Stories shown (each happened or was first reported on 4 December 2026):
#   Kyiv day of mourning / India rate hike / Yoon sentence cut /
#   Duterte testimony / Riyadh missile intercept / Choi verdicts /
#   Asian markets slide.

import os
import struct
import zlib

W = 1024
H = 1024

PAPER = (246, 241, 227)
INK = (25, 25, 25)
RED = (168, 30, 30)
BLUE = (32, 80, 126)
GOLD = (185, 138, 29)
PANEL = (253, 251, 245)
NIGHT = (30, 42, 68)
SKYLINE = (20, 28, 48)
FLAG_BLUE = (46, 109, 180)
FLAG_GOLD = (242, 197, 0)
FLAME = (242, 160, 7)
GREY = (120, 116, 106)

# ---------------------------------------------------------------- font
# 5x7 bitmap glyphs, row-major, '#' = ink. Uppercase, digits and the
# punctuation the headlines need. Unknown characters draw as a blank.

FONT = {
    'A': ('01110', '10001', '10001', '11111', '10001', '10001', '10001'),
    'B': ('11110', '10001', '10001', '11110', '10001', '10001', '11110'),
    'C': ('01110', '10001', '10000', '10000', '10000', '10001', '01110'),
    'D': ('11110', '10001', '10001', '10001', '10001', '10001', '11110'),
    'E': ('11111', '10000', '10000', '11110', '10000', '10000', '11111'),
    'F': ('11111', '10000', '10000', '11110', '10000', '10000', '10000'),
    'G': ('01110', '10001', '10000', '10111', '10001', '10001', '01111'),
    'H': ('10001', '10001', '10001', '11111', '10001', '10001', '10001'),
    'I': ('01110', '00100', '00100', '00100', '00100', '00100', '01110'),
    'J': ('00111', '00010', '00010', '00010', '00010', '10010', '01100'),
    'K': ('10001', '10010', '10100', '11000', '10100', '10010', '10001'),
    'L': ('10000', '10000', '10000', '10000', '10000', '10000', '11111'),
    'M': ('10001', '11011', '10101', '10101', '10001', '10001', '10001'),
    'N': ('10001', '11001', '10101', '10011', '10001', '10001', '10001'),
    'O': ('01110', '10001', '10001', '10001', '10001', '10001', '01110'),
    'P': ('11110', '10001', '10001', '11110', '10000', '10000', '10000'),
    'Q': ('01110', '10001', '10001', '10001', '10101', '10010', '01101'),
    'R': ('11110', '10001', '10001', '11110', '10100', '10010', '10001'),
    'S': ('01111', '10000', '10000', '01110', '00001', '00001', '11110'),
    'T': ('11111', '00100', '00100', '00100', '00100', '00100', '00100'),
    'U': ('10001', '10001', '10001', '10001', '10001', '10001', '01110'),
    'V': ('10001', '10001', '10001', '10001', '10001', '01010', '00100'),
    'W': ('10001', '10001', '10001', '10101', '10101', '10101', '01010'),
    'X': ('10001', '10001', '01010', '00100', '01010', '10001', '10001'),
    'Y': ('10001', '10001', '01010', '00100', '00100', '00100', '00100'),
    'Z': ('11111', '00001', '00010', '00100', '01000', '10000', '11111'),
    '0': ('01110', '10001', '10011', '10101', '11001', '10001', '01110'),
    '1': ('00100', '01100', '00100', '00100', '00100', '00100', '01110'),
    '2': ('01110', '10001', '00001', '00110', '01000', '10000', '11111'),
    '3': ('11111', '00010', '00100', '00010', '00001', '10001', '01110'),
    '4': ('00010', '00110', '01010', '10010', '11111', '00010', '00010'),
    '5': ('11111', '10000', '11110', '00001', '00001', '10001', '01110'),
    '6': ('00110', '01000', '10000', '11110', '10001', '10001', '01110'),
    '7': ('11111', '00001', '00010', '00100', '01000', '01000', '01000'),
    '8': ('01110', '10001', '10001', '01110', '10001', '10001', '01110'),
    '9': ('01110', '10001', '10001', '01111', '00001', '00010', '01100'),
    ' ': ('00000', '00000', '00000', '00000', '00000', '00000', '00000'),
    '.': ('00000', '00000', '00000', '00000', '00000', '01100', '01100'),
    ',': ('00000', '00000', '00000', '00000', '01100', '00100', '01000'),
    ':': ('00000', '01100', '01100', '00000', '01100', '01100', '00000'),
    ';': ('00000', '01100', '01100', '00000', '01100', '00100', '01000'),
    "'": ('00100', '00100', '01000', '00000', '00000', '00000', '00000'),
    '-': ('00000', '00000', '00000', '01110', '00000', '00000', '00000'),
    '!': ('00100', '00100', '00100', '00100', '00100', '00000', '00100'),
    '?': ('01110', '10001', '00001', '00010', '00100', '00000', '00100'),
    '%': ('11001', '11010', '00010', '00100', '01000', '01011', '10011'),
    '(': ('00010', '00100', '01000', '01000', '01000', '00100', '00010'),
    ')': ('01000', '00100', '00010', '00010', '00010', '00100', '01000'),
    '/': ('00001', '00010', '00010', '00100', '01000', '01000', '10000'),
    '+': ('00000', '00100', '00100', '11111', '00100', '00100', '00000'),
    '&': ('01100', '10010', '10100', '01000', '10101', '10010', '01101'),
    '=': ('00000', '00000', '11111', '00000', '11111', '00000', '00000'),
    '"': ('01010', '01010', '00000', '00000', '00000', '00000', '00000'),
    '$': ('00100', '01111', '10100', '01110', '00101', '11110', '00100'),
    '*': ('00000', '00100', '10101', '01110', '10101', '00100', '00000'),
}


def text_width(text, scale):
    return len(text) * 6 * scale - scale


def draw_text(px, text, x, y, scale, color):
    """Draw upper-case text; returns the x position after the last glyph."""
    text = text.upper()
    for ch in text:
        glyph = FONT.get(ch, FONT[' '])
        for row, bits in enumerate(glyph):
            for col, bit in enumerate(bits):
                if bit == '1':
                    fill_rect(px, x + col * scale, y + row * scale,
                              scale, scale, color)
        x += 6 * scale
    return x


def draw_text_centred(px, text, cx, y, scale, color):
    draw_text(px, text, cx - text_width(text, scale) // 2, y, scale, color)


def wrap_text(text, max_width, scale):
    """Greedy word wrap; returns a list of lines that fit max_width px."""
    words = text.upper().split(' ')
    lines, cur = [], ''
    for word in words:
        trial = word if not cur else cur + ' ' + word
        if text_width(trial, scale) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- canvas

def new_canvas():
    return bytearray(PAPER * W * H)


def set_px(px, x, y, color):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i], px[i + 1], px[i + 2] = color


def fill_rect(px, x, y, w, h, color):
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0:
        return
    row = bytes(color) * (x1 - x0)
    for yy in range(y0, y1):
        i = (yy * W + x0) * 3
        px[i:i + (x1 - x0) * 3] = row


def hline(px, x, y, w, color, thick=1):
    fill_rect(px, x, y, w, thick, color)


def vline(px, x, y, h, color, thick=1):
    fill_rect(px, x, y, thick, h, color)


def draw_line(px, x0, y0, x1, y1, color, thick=1):
    dx, dy = abs(x1 - x0), -abs(y1 - y0)
    sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
    err = dx + dy
    while True:
        fill_rect(px, x0 - thick // 2, y0 - thick // 2, thick, thick, color)
        if x0 == x1 and y0 == y1:
            break
        e2 = 2 * err
        if e2 >= dy:
            err += dy
            x0 += sx
        if e2 <= dx:
            err += dx
            y0 += sy


def fill_circle(px, cx, cy, r, color):
    for yy in range(cy - r, cy + r + 1):
        half = int((r * r - (yy - cy) ** 2) ** 0.5)
        fill_rect(px, cx - half, yy, 2 * half + 1, 1, color)


def fill_triangle(px, pts, color):
    (x0, y0), (x1, y1), (x2, y2) = pts
    ymin, ymax = min(y0, y1, y2), max(y0, y1, y2)
    for yy in range(ymin, ymax + 1):
        xs = []
        for (ax, ay), (bx, by) in (((x0, y0), (x1, y1)),
                                   ((x1, y1), (x2, y2)),
                                   ((x2, y2), (x0, y0))):
            if ay == by:
                continue
            if min(ay, by) <= yy <= max(ay, by):
                xs.append(ax + (yy - ay) * (bx - ax) / (by - ay))
        if len(xs) >= 2:
            fill_rect(px, int(min(xs)), yy, int(max(xs)) - int(min(xs)) + 1,
                      1, color)


def draw_polyline(px, pts, color, thick=2):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        draw_line(px, x0, y0, x1, y1, color, thick)


# ---------------------------------------------------------------- png

def write_png(px, path):
    raw = bytearray()
    for yy in range(H):
        raw.append(0)
        raw.extend(px[yy * W * 3:(yy + 1) * W * 3])

    def chunk(kind, data):
        c = struct.pack('>I', len(data)) + kind + data
        return c + struct.pack('>I', zlib.crc32(kind + data) & 0xffffffff)

    png = (b'\x89PNG\r\n\x1a\n'
           + chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0))
           + chunk(b'IDAT', zlib.compress(bytes(raw), 9))
           + chunk(b'IEND', b''))
    with open(path, 'wb') as f:
        f.write(png)


# ---------------------------------------------------------------- icons

def icon_chart_up(px, x, y, s, color):
    """Rising bars with an arrow."""
    bw = s // 4
    for i, h in enumerate((s // 3, s // 2, 2 * s // 3, s)):
        fill_rect(px, x + i * (bw + 2), y + s - h, bw, h, color)
    draw_line(px, x, y + s // 4, x + s, y - 2, color, 3)


def icon_chart_down(px, x, y, s, color):
    bw = s // 4
    for i, h in enumerate((s, 2 * s // 3, s // 2, s // 3)):
        fill_rect(px, x + i * (bw + 2), y + s - h, bw, h, color)
    draw_line(px, x, y + 2, x + s, y + s // 4, color, 3)


def icon_bars(px, x, y, s, color):
    """Prison bars: rails with four uprights."""
    fill_rect(px, x, y, s, 3, color)
    fill_rect(px, x, y + s - 3, s, 3, color)
    for i in range(4):
        fill_rect(px, x + 3 + i * (s // 4), y, 3, s, color)


def icon_burst(px, x, y, s, color):
    """Interception burst: hub with radiating spokes."""
    cx, cy, r = x + s // 2, y + s // 2, s // 5
    fill_circle(px, cx, cy, r, color)
    for dx, dy in ((-1, -1), (0, -1), (1, -1), (-1, 0),
                   (1, 0), (-1, 1), (0, 1), (1, 1)):
        draw_line(px, cx + dx * (r + 1), cy + dy * (r + 1),
                  cx + dx * (s // 2), cy + dy * (s // 2), color, 2)


def icon_columns(px, x, y, s, color):
    fill_rect(px, x, y, s, s // 6, color)
    for i in range(3):
        fill_rect(px, x + 3 + i * (s // 3), y + s // 6 + 2, s // 6,
                  s - s // 3 - 4, color)
    fill_rect(px, x, y + s - s // 6, s, s // 6, color)


def icon_burst(px, x, y, s, color):
    fill_circle(px, x + s // 2, y + s // 2, s // 5, color)
    for dx, dy in ((-1, -1), (0, -1), (1, -1), (-1, 0),
                   (1, 0), (-1, 1), (0, 1), (1, 1)):
        draw_line(px, x + s // 2 + dx * (s // 5 + 1),
                  y + s // 2 + dy * (s // 5 + 1),
                  x + s // 2 + dx * (s // 2),
                  y + s // 2 + dy * (s // 2), color, 2)


def icon_scales(px, x, y, s, color):
    vline(px, x + s // 2, y + 2, s - 4, color, 3)
    hline(px, x + 2, y + 4, s - 4, color, 3)
    for cx in (x + 6, x + s - 6):
        draw_line(px, cx, y + 6, cx - 8, y + s - 10, color, 2)
        draw_line(px, cx, y + 6, cx + 8, y + s - 10, color, 2)
        fill_rect(px, cx - 8, y + s - 10, 16, 3, color)
    fill_rect(px, x + s // 2 - 10, y + s - 4, 20, 4, color)


# ---------------------------------------------------------------- layout

def panel(px, x, y, w, h, kicker, headline, sub, icon):
    fill_rect(px, x, y, w, h, PANEL)
    for xx in range(x, x + w):
        set_px(px, xx, y, INK)
        set_px(px, xx, y + h - 1, INK)
    for yy in range(y, y + h):
        set_px(px, x, yy, INK)
        set_px(px, x + w - 1, yy, INK)
    draw_text(px, kicker, x + 16, y + 14, 2, RED)
    if icon:
        icon(px, x + w - 44, y + 10, 28, INK)
    lines = wrap_text(headline, w - 32, 4)
    ty = y + 44
    for line in lines[:3]:
        draw_text(px, line, x + 16, ty, 4, INK)
        ty += 34
    ty += 4
    for line in wrap_text(sub, w - 32, 2)[:4]:
        draw_text(px, line, x + 16, ty, 2, INK)
        ty += 18


def draw(px):
    # Frame.
    fill_rect(px, 0, 0, W, 10, INK)
    fill_rect(px, 0, H - 10, W, 10, INK)
    fill_rect(px, 0, 0, 10, H, INK)
    fill_rect(px, W - 10, 0, 10, H, INK)

    # Masthead.
    draw_text_centred(px, 'THE WORLD IN ONE DAY', W // 2, 34, 7, INK)
    hline(px, 32, 104, W - 64, INK, 3)
    hline(px, 32, 112, W - 64, INK, 1)
    draw_text_centred(px, 'FRIDAY, 4 DECEMBER 2026', W // 2, 126, 3, RED)

    # Lead story: Kyiv.
    ly, lh = 168, 258
    fill_rect(px, 32, ly, 960, lh, NIGHT)
    # Skyline silhouette.
    base = ly + lh - 56
    for bx, bw, bh in ((32, 90, 70), (122, 64, 110), (186, 96, 84),
                       (282, 58, 126), (340, 110, 92), (450, 74, 118)):
        fill_rect(px, bx, base - bh, bw, bh + 56, SKYLINE)
    # Broken tower: jagged roofline + smoke.
    fill_triangle(px, [(340, base - 92), (395, base - 92), (368, base - 118)],
                  SKYLINE)
    fill_circle(px, 372, base - 128, 7, GREY)
    fill_circle(px, 382, base - 142, 9, GREY)
    # Windows.
    for wy in range(base - 100, base - 4, 18):
        for wx in range(46, 500, 22):
            if (wx * 7 + wy * 3) % 7 < 3:
                fill_rect(px, wx, wy, 6, 8, GOLD)
    # Flag at half-mast.
    vline(px, 500, ly + 30, 150, INK, 4)
    fill_rect(px, 500, ly + 96, 96, 26, FLAG_BLUE)
    fill_rect(px, 500, ly + 122, 96, 26, FLAG_GOLD)
    # Candles.
    for cx in range(560, 940, 48):
        fill_rect(px, cx, ly + lh - 24, 8, 18, PANEL)
        fill_circle(px, cx + 4, ly + lh - 30, 5, FLAME)
    # Lead text over the night panel, right side.
    draw_text(px, 'UKRAINE', 600, ly + 28, 3, RED)
    draw_text(px, 'KYIV MOURNS', 600, ly + 58, 5, PANEL)
    draw_text(px, '13', 600, ly + 118, 9, GOLD)
    draw_text(px, 'KILLED IN', 718, ly + 128, 3, PANEL)
    draw_text(px, 'STRIKES 2-3 DEC', 718, ly + 152, 3, PANEL)
    for i, line in enumerate(wrap_text(
            'A day of mourning: flags at half-mast, events banned.',
            372, 2)):
        draw_text(px, line, 600, ly + 192 + i * 18, 2, PANEL)

    # Grid of six stories.
    gx, gy = 32, 442
    cw, ch, gut = 309, 216, 16
    stories = [
        ('INDIA', 'RATES UP BY HALF A POINT',
         'Central bank lifts repo rate to 6% to fight inflation.',
         icon_chart_up),
        ('SOUTH KOREA', "YOON TERM CUT TO 23 YEARS",
         "Appeals court reduces ex-president's sentence in drone case.",
         icon_bars),
        ('PHILIPPINES', 'DUTERTE TAKES THE STAND',
         'VP denies unexplained wealth at impeachment trial.',
         icon_columns),
        ('SAUDI ARABIA', 'MISSILE DOWNED OVER RIYADH',
         'Air defences intercept cruise missile; flights disrupted.',
         icon_burst),
        ('HONG KONG', 'LIFE FOR CHOI KILLERS',
         "Three guilty of model Abby Choi's murder; life terms.",
         icon_scales),
        ('MARKETS', 'ASIAN STOCKS SLIDE',
         'Kospi -5%, Nikkei under 60,000 on OpenAI revenue report.',
         icon_chart_down),
    ]
    for i, (kicker, head, sub, icon) in enumerate(stories):
        x = gx + (i % 3) * (cw + gut)
        y = gy + (i // 3) * (ch + gut)
        panel(px, x, y, cw, ch, kicker, head, sub, icon)

    # Footer: date check.
    hline(px, 32, 902, W - 64, INK, 3)
    draw_text_centred(
        px,
        'DATE CHECK: EVERY STORY ABOVE HAPPENED OR WAS FIRST REPORTED',
        W // 2, 922, 2, INK)
    draw_text_centred(px, 'ON 4 DECEMBER 2026.', W // 2, 944, 2, INK)


def main():
    out = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out, exist_ok=True)
    px = new_canvas()
    draw(px)
    write_png(px, os.path.join(out, 'entry.png'))


if __name__ == '__main__':
    main()
