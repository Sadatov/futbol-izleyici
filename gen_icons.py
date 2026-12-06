import math
from PIL import Image, ImageDraw

BG = (10, 19, 16, 255)
BALL = (240, 245, 242, 255)
SEAM = (15, 25, 22, 255)


def make(size, path):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    r = int(size * 0.22)
    d.rounded_rectangle([0, 0, size - 1, size - 1], radius=r, fill=BG)

    cx = cy = size / 2
    R = size * 0.31
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=BALL)

    pr = R * 0.36
    pts = [
        (cx + pr * math.cos(math.radians(-90 + i * 72)),
         cy + pr * math.sin(math.radians(-90 + i * 72)))
        for i in range(5)
    ]
    d.polygon(pts, fill=SEAM)

    lw = max(2, int(size * 0.024))
    for i in range(5):
        a = math.radians(-90 + i * 72)
        x1 = cx + pr * math.cos(a) * 0.98
        y1 = cy + pr * math.sin(a) * 0.98
        x2 = cx + R * math.cos(a)
        y2 = cy + R * math.sin(a)
        d.line([x1, y1, x2, y2], fill=SEAM, width=lw)

    # small side patches between seams
    for i in range(5):
        a = math.radians(-90 + i * 72 + 36)
        px = cx + R * 0.72 * math.cos(a)
        py = cy + R * 0.72 * math.sin(a)
        pr2 = R * 0.13
        ppts = [
            (px + pr2 * math.cos(math.radians(-90 + j * 72)),
             py + pr2 * math.sin(math.radians(-90 + j * 72)))
            for j in range(5)
        ]
        d.polygon(ppts, fill=SEAM)

    img.save(path)
    print("saved", path, size)


for s, n in [(180, "icon-180.png"), (192, "icon-192.png"), (512, "icon-512.png")]:
    make(s, n)
