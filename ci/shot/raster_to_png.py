# Rebuild the picture an ESC/POS printer would print from GS v 0 raster commands.
import glob, sys
from PIL import Image
for path in sorted(glob.glob("out/ticket-*.bin")):
    data = open(path, "rb").read(); rows = []; i = 0; width = 0
    while (i := data.find(b"\x1dv0", i)) != -1:
        xl, xh, yl, yh = data[i + 4:i + 8]; w = xl + 256 * xh; h = yl + 256 * yh; width = w
        block = data[i + 8:i + 8 + w * h]; rows += [block[r * w:(r + 1) * w] for r in range(h)]; i += 8 + w * h
    if not rows: print(path, "no raster"); continue
    img = Image.frombytes("1", (width * 8, len(rows)), bytes(b ^ 0xFF for b in b"".join(rows)))
    out = path.replace(".bin", ".png"); img.save(out); print(path, len(data), "bytes ->", out, img.size)
