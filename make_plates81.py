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
plate("photos/plate-d81.png",
      ["#0b1018", "#1b2740", "#0d1520"],
      [(13, 5, "#2f6047", None, 0.18, 0.81),
       (6, 2, "#5c74a8", None, 0.55, 0.92)],
      81)

# Long-read hero plate: open water, one narrow bar breaking the line
plate("photos/lr81-hero.jpg",
      ["#080d16", "#13203a", "#22405f", "#080d16"],
      [(9, 2, "#456a9a", None, 0.30, 0.62),
       (1, 1, "#d8ead9", None, 0.72, 0.81)],
      810)
im = Image.open("photos/lr81-hero.jpg")
im.save("/downloads/ed81lrfile/src/photos/lr80-hero.png")
print("lr hero png written")
