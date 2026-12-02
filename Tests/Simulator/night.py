"""Generate an original 512 px synthetic night skyline with deterministic sensor noise."""
import random
import struct
import zlib
from pathlib import Path

rng = random.Random(701)
rows = bytearray()
for y in range(512):
    rows.append(0)
    for x in range(512):
        roof = 275 + ((x // 53) * 39 % 110)
        color = (12, 23, 45) if y < roof else (16, 18, 23)
        if (x - 345)**2 + (y - 105)**2 < 24**2:
            color = (209, 209, 179)
        if y > roof + 10 and x % 22 < 7 and y % 31 < 10:
            color = (183, 141, 77)
        noise = rng.randrange(-8, 9)
        rows.extend(max(0, min(255, c + noise)) for c in color)

def chunk(name, data):
    return struct.pack(">I", len(data)) + name + data + struct.pack(">I", zlib.crc32(name + data))

header = struct.pack(">IIBBBBB", 512, 512, 8, 2, 0, 0, 0)
Path("Night.png").write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header)
                            + chunk(b"IDAT", zlib.compress(rows)) + chunk(b"IEND", b""))
