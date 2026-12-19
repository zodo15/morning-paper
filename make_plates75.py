from PIL import Image, ImageDraw
import random

def plate(path, bands, cells, seed, w=1600, h=900):
    random.seed(seed)
    im = Image.new("RGB", (w, h), bands[0])
    d = ImageDraw.Draw(im)
    # flat horizontal bands
    n = len(bands)
    for i, c in enumerate(bands):
        y0 = int(h * i / n); y1 = int(h * (i + 1) / n)
        d.rectangle([0, y0, w, y1], fill=c)
    # staggered rectangles suggesting screens / panels
    for (cols, rows, col, alpha, ytop, ybot) in cells:
        bw = w / (cols * 1.6); bh = (h * (ybot - ytop)) / (rows * 1.5)
        for r in range(rows):
            for c2 in range(cols):
                x = (w / cols) * c2 + (w / cols - bw) / 2 + (bw * 0.12 if r % 2 else 0)
                y = h * ytop + (h * (ybot - ytop) / rows) * r + (h * (ybot - ytop) / rows - bh) / 2
                d.rectangle([x, y, x + bw, y + bh], fill=col)
    im.save(path)
    print(path, im.size)

# Front page plate: cool night, three bands, two panels of screens
plate("photos/plate-d75.png",
      ["#0b1220", "#16233a", "#0e1726"],
      [(14, 5, "#2b3f5e", None, 0.18, 0.80),
       (7, 2, "#3d5c86", None, 0.55, 0.92)],
      75)

# Long read plate: warm assembly floor, staggered panels
plate("photos/lr75-hero.png",
      ["#101014", "#1c1a17", "#2a2218"],
      [(12, 6, "#3a3126", None, 0.12, 0.78),
       (6, 3, "#8a6a3a", None, 0.42, 0.86)],
      750)
