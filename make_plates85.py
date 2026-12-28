from PIL import Image, ImageDraw
import random

def plate(path, bands, cells, seed, w=1600, h=900):
    random.seed(seed)
    im = Image.new("RGB", (w, h), bands[0])
    d = ImageDraw.Draw(im)
    n = len(bands)
    for i, c in enumerate(bands):
        y0 = int(h * i / n); y1 = int(h * (i + 1) / n)
        d.rectangle([0, y0, w, y1], fill=c)
    for (cols, rows, col, alpha, ytop, ybot) in cells:
        bw = w / (cols * 1.6); bh = (h * (ybot - ytop)) / (rows * 1.5)
        for r in range(rows):
            for c2 in range(cols):
                x = (w / cols) * c2 + (w / cols - bw) / 2 + (bw * 0.12 if r % 2 else 0)
                y = h * ytop + (h * (ybot - ytop) / rows) * r + (h * (ybot - ytop) / rows - bh) / 2
                d.rectangle([x, y, x + bw, y + bh], fill=col)
    im.save(path)
    print(path, im.size)

# Front page plate: pre-dawn water, three bands, two grids of panels
plate("photos/plate-d85.png",
      ["#0b1118", "#1b2b38", "#0a1017"],
      [(12, 4, "#2e6a55", None, 0.20, 0.80),
       (7, 2, "#4f6a88", None, 0.56, 0.93)],
      85)

# Long-read hero plate: stacked bands, one warm bar
plate("photos/lr85-hero.jpg",
      ["#0a0f16", "#16222e", "#2b4256", "#0a0f16"],
      [(8, 3, "#3a5a7c", None, 0.28, 0.64),
       (1, 1, "#e8dcc0", None, 0.70, 0.80)],
      851)
im = Image.open("photos/lr85-hero.jpg")
im.save("/downloads/ed85lrfile/src/photos/lr85-hero.png")
print("lr hero png written")
