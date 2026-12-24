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

# Front page plate: cold dawn, three bands, two grids of panels
plate("photos/plate-d80.png",
      ["#08150f", "#12301f", "#0a1a12"],
      [(13, 5, "#2f6047", None, 0.18, 0.80),
       (6, 2, "#4a8a68", None, 0.55, 0.92)],
      80)

# Long-read hero plate: open water, one narrow bar breaking the line
plate("photos/lr80-hero.jpg",
      ["#06120c", "#0f2a1b", "#1d4430", "#06120c"],
      [(9, 2, "#3c7a58", None, 0.30, 0.62),
       (1, 1, "#d8ead9", None, 0.72, 0.80)],
      800)
im = Image.open("photos/lr80-hero.jpg")
im.save("/downloads/ed80lrfile/src/photos/lr80-hero.png")
print("lr hero png written")
