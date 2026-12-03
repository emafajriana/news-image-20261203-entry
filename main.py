# main.py — "The World in One Page": Thursday 3 December 2026.
# Draws the whole front page from code (bitmap font, vector scenes, a
# blocky world map, a timeline strip) and writes /output/entry.png.
# Standard library only; deterministic — the same code always writes the
# same bytes, so the grader's two runs agree.
#
# Layout, 1024x1024: masthead (62) | 3 heroes (170) | world map (100) |
# timeline (34) | 6 medium scenes (104) | 3 small scenes (84) |
# 34-item grid, 2 columns x 17 rows of 25 (425). Grid rows give each
# headline 2px of air above its dek and 2px below it.

import os
import sys

# The grader runs this file as `python3 -P -s /bot/main.py` with working
# directory /, and -P keeps the script's own directory off sys.path, so the
# sibling imports below (render, scenes, data) would fail there with
# ModuleNotFoundError even though a plain local run works. Put this file's
# directory on sys.path first, wherever the file actually lives.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from render import Canvas, png_bytes
from scenes import SCENES, draw_map
from data import STORIES, TIMELINE

W, H = 1024, 1024
INK = (25, 25, 25)
RED = (185, 28, 28)
GREY = (100, 116, 139)
PAPER = (255, 253, 247)
RULE = (200, 200, 200)

cv = Canvas(W, H, PAPER)


def border(x, y, w, h, color=INK, thick=1):
    cv.rect(x, y, w, thick, color)
    cv.rect(x, y + h - thick, w, thick, color)
    cv.rect(x, y, thick, h, color)
    cv.rect(x + w - thick, y, thick, h, color)


def centre(text, y, color, scale=1):
    w = cv.text_width(text, scale)
    cv.text((W - w) // 2, y, text, color, scale)


def masthead():
    centre('THE WORLD IN ONE PAGE', 4, INK, 4)
    centre('THURSDAY 3 DECEMBER 2026 | 46 DATED STORIES | 10 REGIONS | 12 DRAWN SCENES',
           36, INK, 2)
    centre('KIM IN BEIJING | ALASKA QUAKE | BUFFETT AT 96 - Sources: Reuters, AP, BBC, Al Jazeera, Washington Post',
           52, GREY, 1)
    cv.rect(0, 62, W, 3, RED)


def heroes():
    heroes = [s for s in STORIES if s['kind'] == 'hero']
    for i, st in enumerate(heroes):
        x = 8 + i * 340
        y = 68
        w = 328
        border(x, y, w, 170, INK, 1)
        SCENES[st['scene']](cv, x + 4, y + 4, w - 8, 124)
        # region chip on the scene, top left
        tag = st['region']
        cv.rect(x + 8, y + 8, cv.text_width(tag, 1) + 8, 11, RED)
        cv.text(x + 12, y + 10, tag, (255, 255, 255), 1)
        cv.text(x + 8, y + 134, st['head'], INK, 2)
        cv.text(x + 8, y + 152, st['dek'], GREY, 1)


def world_map():
    y = 244
    draw_map(cv, 8, y, 560, 100)
    border(8, y, 560, 100, INK, 1)
    # legend: where the numbered dots are
    lx = 584
    cv.text(lx, y + 2, 'WHERE IT HAPPENED', INK, 2)
    legend = [
        '1 Beijing - Kim first state visit',
        '2 Aleutians - M7.5 quake, tsunami alert',
        '3 Omaha - Buffett dies at 96',
        '4 London - Caine dies at 93',
        '5 Lebanon/Gaza - UN report, clinic hit',
        '6 Mexico City - M6.8 quake',
        '7 Yangon - bus crash kills 24',
        '8 Kinshasa - cobalt exports halted',
        '9 Brasilia - GDP shrinks 0.4%',
        '10 Sydney - gas warning, $2bn at risk',
    ]
    for i, line in enumerate(legend):
        cv.text(lx, y + 18 + i * 8, line, INK, 1)


def timeline():
    y = 350
    cv.text(8, y, 'THE DAY IN ORDER - 3 DECEMBER 2026 (UTC)', INK, 1)
    ly = y + 22
    cv.hline(8, ly, W - 16, INK)
    # fixed market opens above the line: true clock times, the anchors
    anchors = [(0.0, 'TOKYO 00:00'), (0.333, 'LONDON 08:00'),
               (0.604, 'NEW YORK 14:30')]
    for frac, label in anchors:
        ax = 8 + int(frac * (W - 16))
        cv.vline(ax, ly - 4, 9, RED)
        lx = ax - cv.text_width(label, 1) // 2
        cv.text(max(8, lx), ly - 12, label, RED, 1)
    # the day's events below the line, in rough order through the day
    events = [(0.06, "Kim arrives"), (0.2, 'Alaska warning'),
              (0.38, 'UN report'), (0.55, 'FTSE record'),
              (0.72, 'Huang grilled'), (0.9, 'Tributes')]
    for frac, label in events:
        ex = 8 + int(frac * (W - 16))
        cv.circle(ex, ly, 4, RED)
        cv.text(ex - cv.text_width(label, 1) // 2, ly + 8, label, INK, 1)


def medium_scenes():
    med = [s for s in STORIES if s['kind'] == 'medium']
    for i, st in enumerate(med):
        x = 8 + i * 169
        y = 390
        w = 161
        border(x, y, w, 104, INK, 1)
        SCENES[st['scene']](cv, x + 4, y + 4, w - 8, 54)
        cv.text(x + 6, y + 62, st['label'], INK, 2)
        yy = y + 80
        dek_lines = cv.wrap(st['dek'], w - 12, 1)
        for ln in dek_lines[:2]:
            cv.text(x + 6, yy, ln, GREY, 1)
            yy += 8


def small_scenes():
    small = [s for s in STORIES if s['kind'] == 'small']
    for i, st in enumerate(small):
        x = 8 + i * 340
        y = 500
        w = 328
        border(x, y, w, 84, INK, 1)
        SCENES[st['scene']](cv, x + 4, y + 4, w - 8, 44)
        cv.text(x + 8, y + 54, st['head'], INK, 2)
        cv.text(x + 8, y + 72, st['dek'], GREY, 1)


def grid():
    items = [s for s in STORIES if s['kind'] == 'grid']
    y0 = 590
    for i, st in enumerate(items):
        col = i % 2
        row = i // 2
        x = 8 + col * 510
        y = y0 + row * 25
        cv.text(x, y + 3, st['region'], RED, 1)
        hx = x + 76
        cv.text(hx, y, st['head'], INK, 2)
        cv.text(hx, y + 16, st['dek'], GREY, 1)
        cv.hline(x, y + 24, 498, RULE)


def check_widths():
    """Warn on stderr about any text that would run past its box."""
    bad = []
    for st in STORIES:
        if st['kind'] == 'hero':
            if cv.text_width(st['head'], 2) > 312:
                bad.append('hero head: ' + st['head'])
            if cv.text_width(st['dek'], 1) > 312:
                bad.append('hero dek: ' + st['dek'])
        if st['kind'] == 'medium':
            if cv.text_width(st['label'], 2) > 149:
                bad.append('medium label: ' + st['label'])
        if st['kind'] == 'small':
            if cv.text_width(st['head'], 2) > 312:
                bad.append('small head: ' + st['head'])
        if st['kind'] == 'grid':
            if cv.text_width(st['region'], 1) > 72:
                bad.append('grid region: ' + st['region'])
            if cv.text_width(st['head'], 2) > 420:
                bad.append('grid head: ' + st['head'])
            if cv.text_width(st['dek'], 1) > 420:
                bad.append('grid dek: ' + st['dek'])
    for line in bad:
        print('OVERFLOW: ' + line, file=sys.stderr)
    return not bad


def main():
    masthead()
    heroes()
    world_map()
    timeline()
    medium_scenes()
    small_scenes()
    grid()
    # page frame
    border(0, 0, W, H, INK, 2)
    if not check_widths():
        print('warning: some text overflows its box', file=sys.stderr)
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, 'entry.png')
    data = png_bytes(cv)
    with open(path, 'wb') as f:
        f.write(data)
    # the grader reads entry.png back as a different user; set its mode
    # explicitly instead of depending on this process's umask
    os.chmod(path, 0o644)
    print(f'wrote {path}: {len(data)} bytes, {W}x{H}')


if __name__ == '__main__':
    main()
