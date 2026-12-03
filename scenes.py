# scenes.py — the drawn pictures. Each scene is a small vector picture drawn
# from code into a box (x, y, w, h) on the canvas: no photos, no borrowed
# art. Colours are flat newsprint tones.

INK = (25, 25, 25)
RED = (185, 28, 28)
BLUE = (29, 78, 216)
SKY = (147, 197, 253)
SEA = (37, 99, 235)
SAND = (253, 230, 138)
GREEN = (22, 163, 74)
GREY = (148, 163, 184)
DARK = (51, 65, 85)
GOLD = (217, 119, 6)
WHITE = (255, 255, 255)
AQUA = (34, 211, 238)


def _skyline(cv, x, y, w, h, color):
    """A row of plain building silhouettes along the bottom of a box."""
    n = 6
    bw = w // n
    for i in range(n):
        bh = h * (0.35 + 0.1 * ((i * 7) % 5)) / 1.0
        bh = int(bh)
        cv.rect(x + i * bw + 2, y + h - bh, bw - 4, bh, color)


def train(cv, x, y, w, h):
    """Kim's armoured train rolls into Beijing at night."""
    cv.rect(x, y, w, h, (15, 23, 42))
    cv.circle(x + int(w * 0.82), y + int(h * 0.2), max(6, h // 8), (253, 224, 71))
    _skyline(cv, x, y + int(h * 0.45), w, int(h * 0.35), (30, 41, 59))
    # the train: long dark body, lit windows, red star on the front car
    ty = y + int(h * 0.62)
    th = int(h * 0.22)
    cv.rect(x + 8, ty, w - 16, th, (100, 116, 139))
    cv.rect(x + 8, ty, w - 16, 3, RED)
    for i in range(9):
        wx = x + 16 + i * ((w - 40) // 9)
        cv.rect(wx, ty + 5, max(4, (w - 40) // 18), th - 10, (253, 230, 138))
    cv.circle(x + w - 22, ty + th // 2, 6, RED)
    # rails
    cv.hline(x, ty + th + 6, w, GREY)
    cv.hline(x, ty + th + 10, w, GREY)
    for i in range(0, w, 14):
        cv.vline(x + i, ty + th + 6, 5, GREY)


def quake(cv, x, y, w, h):
    """A 7.5 quake off the Aleutians: big waves, a warning triangle."""
    cv.rect(x, y, w, h, SKY)
    # distant volcanoes
    cv.triangle([(x + 8, y + h // 2), (x + 34, y + h // 8),
                 (x + 60, y + h // 2)], DARK)
    cv.triangle([(x + w - 70, y + h // 2), (x + w - 44, y + h // 6),
                 (x + w - 18, y + h // 2)], DARK)
    # the sea: solid water with white wavy crests rolling in
    sea_top = y + int(h * 0.55)
    cv.rect(x, sea_top, w, h - int(h * 0.55), SEA)
    for k in range(3):
        wy = sea_top + int(h * 0.13 * k) + 4
        prev = (x, wy)
        for step in range(1, 25):
            nx = x + step * (w // 24)
            ny = wy + (5 if step % 2 else -5)
            cv.line(prev[0], prev[1], nx, ny, WHITE)
            cv.line(prev[0], prev[1] + 1, nx, ny + 1, WHITE)
            prev = (nx, ny)
    # warning triangle with a wave mark
    tx, ty = x + w - 52, y + 8
    cv.triangle([(tx, ty + 34), (tx + 17, ty), (tx + 34, ty + 34)], (250, 204, 21))
    cv.triangle([(tx + 4, ty + 30), (tx + 17, ty + 5), (tx + 30, ty + 30)], INK)
    cv.rect(tx + 15, ty + 14, 4, 12, (250, 204, 21))
    cv.rect(tx + 15, ty + 28, 4, 4, (250, 204, 21))


def buffett(cv, x, y, w, h):
    """The Oracle at his desk: suit, bow tie, glasses, a rising chart."""
    cv.rect(x, y, w, h, (254, 243, 199))
    # rising-then-flat market line across the top, drawn double for weight
    pts = [(x + 8, y + h - 30), (x + w // 3, y + h - 55),
           (x + 2 * w // 3, y + h - 70), (x + w - 10, y + h - 66)]
    for a, b in zip(pts, pts[1:]):
        cv.line(a[0], a[1], b[0], b[1], GREEN)
        cv.line(a[0], a[1] + 2, b[0], b[1] + 2, GREEN)
    # the man: head, glasses, suit, bow tie
    cx = x + w // 2
    cv.circle(cx, y + int(h * 0.42), int(h * 0.2), (232, 196, 162))
    cv.rect(cx - int(h * 0.16), y + int(h * 0.34), int(h * 0.32),
            int(h * 0.06), (245, 245, 244))
    cv.ring(cx - int(h * 0.09), y + int(h * 0.4), max(4, h // 16), INK, 2)
    cv.ring(cx + int(h * 0.09), y + int(h * 0.4), max(4, h // 16), INK, 2)
    cv.rect(cx - int(h * 0.28), y + int(h * 0.62), int(h * 0.56),
            int(h * 0.38), DARK)
    cv.triangle([(cx - 10, y + int(h * 0.66)), (cx, y + int(h * 0.72)),
                 (cx + 10, y + int(h * 0.66))], RED)
    # desk and a newspaper
    cv.rect(x + 6, y + h - 14, w - 12, 10, (120, 53, 15))
    cv.rect(x + w - 58, y + h - 34, 48, 22, WHITE)
    cv.hline(x + w - 54, y + h - 28, 40, INK)
    cv.hline(x + w - 54, y + h - 22, 40, INK)


def caine(cv, x, y, w, h):
    """A film camera and the London skyline for Michael Caine."""
    cv.rect(x, y, w, h, (30, 41, 59))
    # Big Ben silhouette on the left
    cv.rect(x + 8, y + int(h * 0.2), 12, int(h * 0.8), (226, 232, 240))
    cv.triangle([(x + 6, y + int(h * 0.2)), (x + 14, y + 4),
                 (x + 22, y + int(h * 0.2))], (226, 232, 240))
    cv.circle(x + 14, y + int(h * 0.3), 4, (253, 224, 71))
    # film camera body, lens and reel
    bx, by = x + int(w * 0.3), y + int(h * 0.3)
    cv.rect(bx, by, int(w * 0.55), int(h * 0.4), DARK)
    cv.circle(bx + int(w * 0.55), by + int(h * 0.2), int(h * 0.16), GREY)
    cv.circle(bx + int(w * 0.55), by + int(h * 0.2), int(h * 0.08), SKY)
    cv.circle(bx + int(w * 0.14), by - int(h * 0.12), int(h * 0.12), GREY)
    cv.circle(bx + int(w * 0.14), by - int(h * 0.12), 3, WHITE)
    # clapperboard
    cv.rect(x + int(w * 0.3), y + int(h * 0.78), int(w * 0.55), int(h * 0.16), WHITE)
    for i in range(5):
        cv.rect(x + int(w * 0.3) + i * 12, y + int(h * 0.78), 6,
                int(h * 0.08), INK)


def un(cv, x, y, w, h):
    """The UN flag and the scales of justice for the Lebanon report."""
    cv.rect(x, y, w, h, (219, 234, 254))
    # flag: blue field, white circle, olive branches as two arcs
    cv.rect(x + int(w * 0.08), y + int(h * 0.08), int(w * 0.84),
            int(h * 0.4), (0, 85, 164))
    cv.circle(x + w // 2, y + int(h * 0.28), int(h * 0.14), WHITE)
    cv.line(x + int(w * 0.2), y + int(h * 0.44), x + int(w * 0.38),
            y + int(h * 0.3), GREEN)
    cv.line(x + int(w * 0.8), y + int(h * 0.44), x + int(w * 0.62),
            y + int(h * 0.3), GREEN)
    # scales: beam, two pans
    sy = y + int(h * 0.62)
    cv.vline(x + w // 2, sy, int(h * 0.3), INK)
    cv.hline(x + int(w * 0.25), sy, int(w * 0.5), INK)
    for dx in (-1, 1):
        px = x + w // 2 + dx * int(w * 0.25)
        cv.line(px, sy, px, sy + int(h * 0.14), INK)
        cv.triangle([(px - 14, sy + int(h * 0.14)), (px + 14, sy + int(h * 0.14)),
                     (px, sy + int(h * 0.26))], GOLD)


def starlink(cv, x, y, w, h):
    """Satellites beaming dotted signals down to a coastline."""
    cv.rect(x, y, w, h, (15, 23, 42))
    for sx, sy in [(0.2, 0.2), (0.55, 0.14), (0.8, 0.3), (0.35, 0.38)]:
        cv.circle(x + int(w * sx), y + int(h * sy), 2, WHITE)
    # two satellites with solar panels
    for sx, sy in [(0.3, 0.3), (0.68, 0.22)]:
        px, py = x + int(w * sx), y + int(h * sy)
        cv.rect(px - 14, py - 2, 10, 4, BLUE)
        cv.rect(px + 4, py - 2, 10, 4, BLUE)
        cv.rect(px - 4, py - 3, 8, 6, GREY)
    # dotted signal arcs down to the land
    for k in range(3):
        bx = x + int(w * (0.25 + 0.22 * k))
        for t in range(0, 11):
            yy = y + int(h * 0.45) + t * (h // 22)
            xx = bx + int(8 * (1 - t / 10.0))
            cv.rect(xx, yy, 2, 2, (253, 224, 71))
    # coastline at the bottom
    cv.poly([(x, y + h), (x, y + int(h * 0.86)), (x + w // 3, y + int(h * 0.8)),
             (x + 2 * w // 3, y + int(h * 0.9)), (x + w, y + int(h * 0.84)),
             (x + w, y + h)], GREEN)


def mexquake(cv, x, y, w, h):
    """Cracked ground and tilting buildings in Mexico City."""
    cv.rect(x, y, w, h, (254, 242, 226))
    # two buildings leaning apart
    cv.poly([(x + 12, y + h), (x + 12, y + int(h * 0.25)),
             (x + 44, y + int(h * 0.2)), (x + 52, y + h)], (148, 163, 184))
    cv.poly([(x + w - 52, y + h), (x + w - 44, y + int(h * 0.18)),
             (x + w - 12, y + int(h * 0.24)), (x + w - 12, y + h)], (100, 116, 139))
    # windows
    for wy in range(y + int(h * 0.3), y + int(h * 0.85), 14):
        cv.rect(x + 20, wy, 6, 6, (253, 224, 71))
        cv.rect(x + w - 34, wy, 6, 6, (253, 224, 71))
    # the crack: a zigzag down the middle of the street
    cx = x + w // 2
    pts = [(cx, y + int(h * 0.45)), (cx - 8, y + int(h * 0.6)),
           (cx + 6, y + int(h * 0.72)), (cx - 4, y + int(h * 0.85)),
           (cx + 2, y + h)]
    for a, b in zip(pts, pts[1:]):
        cv.line(a[0], a[1], b[0], b[1], INK)
        cv.line(a[0] + 1, a[1], b[0] + 1, b[1], INK)
    # seismograph zigzag across the top
    sx = x + 6
    sy = y + int(h * 0.12)
    prev = (sx, sy)
    for i, dy in enumerate([0, -8, 10, -14, 18, -10, 6, 0]):
        nxt = (sx + (i + 1) * 12, sy + dy)
        cv.line(prev[0], prev[1], nxt[0], nxt[1], RED)
        prev = nxt


def openai(cv, x, y, w, h):
    """A chat bubble and an apple, with a gavel between them."""
    cv.rect(x, y, w, h, (240, 253, 250))
    # chat bubble on the left
    bx, by = x + 10, y + int(h * 0.14)
    bw, bh = int(w * 0.42), int(h * 0.42)
    cv.rect(bx, by, bw, bh, WHITE)
    cv.rect(bx, by, bw, 3, INK)
    cv.triangle([(bx + 8, by + bh), (bx + 22, by + bh),
                 (bx + 8, by + bh + 10)], WHITE)
    cv.text(bx + 8, by + 8, 'AI', INK, 2)
    # apple on the right
    ax, ay = x + int(w * 0.62), y + int(h * 0.16)
    cv.circle(ax, ay + 10, 14, RED)
    cv.circle(ax + 12, ay + 10, 14, RED)
    cv.rect(ax + 4, ay - 6, 4, 8, GREEN)
    # gavel at the bottom
    gy = y + int(h * 0.72)
    cv.rect(x + int(w * 0.3), gy, int(w * 0.4), 8, (120, 53, 15))
    cv.rect(x + int(w * 0.32), gy - 10, 10, 10, (120, 53, 15))
    cv.rect(x + int(w * 0.62), gy - 10, 10, 10, (120, 53, 15))
    cv.rect(x + int(w * 0.48), gy + 8, 4, 12, (120, 53, 15))


def clinic(cv, x, y, w, h):
    """A white clinic tent with a red cross, under a grey sky."""
    cv.rect(x, y, w, h, (226, 232, 240))
    cv.rect(x, y + int(h * 0.62), w, int(h * 0.38), SAND)
    # tent
    tx, ty = x + int(w * 0.2), y + int(h * 0.3)
    cv.poly([(tx, ty + int(h * 0.4)), (tx + int(w * 0.3), ty),
             (tx + int(w * 0.6), ty + int(h * 0.4))], WHITE)
    cv.rect(tx, ty + int(h * 0.4), int(w * 0.6), int(h * 0.22), WHITE)
    cv.rect(tx + int(w * 0.26), ty + int(h * 0.42), int(w * 0.08),
            int(h * 0.2), DARK)
    # red cross on the tent
    cx = tx + int(w * 0.3)
    cy = ty + int(h * 0.18)
    cv.rect(cx - 3, cy - 10, 6, 20, RED)
    cv.rect(cx - 10, cy - 3, 20, 6, RED)
    # smoke column
    for i in range(4):
        cv.circle(x + int(w * 0.82), y + int(h * (0.2 + 0.12 * i)),
                  6 + i * 2, GREY)


def space(cv, x, y, w, h):
    """A rocket climbing past an orbit ring and a satellite."""
    cv.rect(x, y, w, h, (15, 23, 42))
    for sx, sy in [(0.1, 0.2), (0.25, 0.7), (0.7, 0.15), (0.9, 0.6)]:
        cv.circle(x + int(w * sx), y + int(h * sy), 2, WHITE)
    # orbit ring
    cv.ellipse(x + int(w * 0.62), y + int(h * 0.5), int(w * 0.3),
               int(h * 0.32), (148, 163, 184))
    cv.ellipse(x + int(w * 0.62), y + int(h * 0.5), int(w * 0.3) - 3,
               int(h * 0.32) - 3, (15, 23, 42))
    # satellite on the ring
    cv.rect(x + int(w * 0.8), y + int(h * 0.3), 16, 8, GREY)
    # rocket, nose up, flame below — big enough to read at a glance
    rx = x + int(w * 0.28)
    ry = y + int(h * 0.12)
    rh = int(h * 0.62)
    cv.triangle([(rx, ry), (rx - 13, ry + rh // 3),
                 (rx + 13, ry + rh // 3)], RED)
    cv.rect(rx - 13, ry + rh // 3, 26, rh // 2, WHITE)
    cv.rect(rx - 20, ry + rh // 2, 7, rh // 4, RED)
    cv.rect(rx + 13, ry + rh // 2, 7, rh // 4, RED)
    cv.circle(rx, ry + rh // 3 + 8, 5, SKY)
    cv.triangle([(rx - 7, ry + rh * 5 // 6), (rx, ry + rh),
                 (rx + 7, ry + rh * 5 // 6)], (250, 204, 21))


def nvidia(cv, x, y, w, h):
    """A chip with a red falling arrow: Nvidia slides on the Hill."""
    cv.rect(x, y, w, h, (240, 253, 250))
    # falling chart line
    pts = [(x + 8, y + 12), (x + w // 3, y + 20), (x + 2 * w // 3, y + 34),
           (x + w - 12, y + h - 16)]
    for a, b in zip(pts, pts[1:]):
        cv.line(a[0], a[1], b[0], b[1], RED)
        cv.line(a[0], a[1] + 1, b[0], b[1] + 1, RED)
    # the chip, centre-left
    cx, cy = x + int(w * 0.32), y + int(h * 0.45)
    cv.rect(cx - 22, cy - 18, 44, 36, DARK)
    cv.rect(cx - 14, cy - 10, 28, 20, GREEN)
    for i in range(5):
        cv.hline(cx - 28, cy - 14 + i * 7, 6, INK)
        cv.hline(cx + 22, cy - 14 + i * 7, 6, INK)
        cv.vline(cx - 14 + i * 7, cy - 24, 6, INK)
        cv.vline(cx - 14 + i * 7, cy + 18, 6, INK)
    # red down arrow on the right
    ax = x + int(w * 0.78)
    cv.vline(ax, y + int(h * 0.2), int(h * 0.5), RED)
    cv.triangle([(ax - 10, y + int(h * 0.55)), (ax + 10, y + int(h * 0.55)),
                 (ax, y + int(h * 0.75))], RED)


def pantone(cv, x, y, w, h):
    """A fan of paint swatches, the aqua one on top."""
    cv.rect(x, y, w, h, (255, 255, 255))
    swatches = [(34, 211, 238), (147, 197, 253), (45, 212, 191),
                (253, 224, 71), (248, 113, 113)]
    sw = w // len(swatches)
    for i, col in enumerate(swatches):
        sx = x + i * sw
        cv.rect(sx + 3, y + 6, sw - 6, h - 12, col)
        cv.rect(sx + 3, y + 6, sw - 6, 3, INK)
    # a brush tipping the aqua swatch
    bx = x + 14
    cv.line(bx, y + h - 8, bx + 26, y + 14, (120, 53, 15))
    cv.line(bx + 1, y + h - 8, bx + 27, y + 14, (120, 53, 15))
    cv.rect(bx + 22, y + 8, 12, 8, AQUA)


# Continents as blocky polygons in a 560x110 box, equirectangular-ish.
CONTINENTS = [
    [(30, 18), (60, 10), (110, 12), (140, 20), (150, 32), (120, 40),
     (105, 55), (80, 52), (55, 45), (30, 38), (22, 28)],          # N America
    [(140, 58), (165, 55), (185, 62), (180, 80), (165, 98),
     (150, 95), (140, 75)],                                         # S America
    [(268, 12), (288, 8), (300, 14), (296, 26), (284, 32), (272, 28),
     (264, 18)],                                                    # Europe
    [(272, 40), (296, 36), (318, 44), (322, 58), (310, 80), (292, 86),
     (276, 68), (266, 50)],                                         # Africa
    [(330, 10), (375, 8), (425, 10), (480, 14), (520, 22), (510, 38),
     (470, 45), (430, 52), (400, 48), (372, 55), (348, 44), (330, 30)],  # Asia
    [(465, 72), (500, 70), (520, 78), (510, 92), (480, 95), (462, 84)],  # Australia
]

# Story dots on the map, as fractions of the map box: (fx, fy, label).
MAP_DOTS = [
    (0.84, 0.20, '1'),   # Beijing — Kim arrives
    (0.06, 0.15, '2'),   # Alaska — the quake
    (0.17, 0.30, '3'),   # Omaha — Buffett
    (0.50, 0.15, '4'),   # London — Caine
    (0.56, 0.30, '5'),   # Lebanon / Gaza
    (0.13, 0.45, '6'),   # Mexico City — the quake
    (0.75, 0.38, '7'),   # Yangon — bus crash
    (0.54, 0.58, '8'),   # Kinshasa — cobalt
    (0.30, 0.70, '9'),   # Brasilia — GDP
    (0.90, 0.75, '10'),  # Sydney — gas warning
]


def draw_map(cv, x, y, w, h):
    """The world, blocky and flat, with numbered dots on the big stories."""
    cv.rect(x, y, w, h, (219, 234, 254))
    sx = w / 560.0
    sy = h / 110.0
    for poly in CONTINENTS:
        pts = [(x + int(px * sx), y + int(py * sy)) for px, py in poly]
        cv.poly(pts, (134, 239, 172))
    for fx, fy, label in MAP_DOTS:
        dx = x + int(fx * w)
        dy = y + int(fy * h)
        cv.circle(dx, dy, 7, RED)
        cv.circle(dx, dy, 4, WHITE)
        lw = cv.text_width(label, 1)
        cv.text(dx - lw // 2, dy - 3, label, RED, 1)


SCENES = {
    'train': train, 'quake': quake, 'buffett': buffett,
    'caine': caine, 'un': un, 'starlink': starlink,
    'mexquake': mexquake, 'openai': openai, 'clinic': clinic,
    'space': space, 'nvidia': nvidia, 'pantone': pantone,
}
