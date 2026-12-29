"""Значок навыка 224x224: хрустальный шар из точек светодиодной панели. Только стандартная библиотека."""
import math, struct, zlib
N, C = 224, 7                      # 32x32 светодиода по 7 точек
def led(x, y):
    dx, dy = x - 15.5, y - 13.5
    r = math.hypot(dx, dy)
    if r < 10.5:
        star = abs(dx) * abs(dy) < 1.3 and abs(dx) + abs(dy) < 8
        if star: return (255, 236, 150)
        k = 1 - r / 14 + max(0, -(dx + dy)) / 40
        return tuple(int(min(255, v * k)) for v in (110, 90, 255))
    if r < 11.6: return (150, 210, 255)
    if 24 <= y <= 27 and abs(dx) < 5 + (y - 24) * 1.6: return (255, 170, 60)
    return (24, 22, 44)
rows = b""
for py in range(N):
    row = b"\0"
    for px in range(N):
        c = led(px // C, py // C)
        d = math.hypot(px % C - 3, py % C - 3)
        row += bytes(c if d < 3.1 else (10, 9, 20))
    rows += row
def chunk(t, d): return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
open("icon.png", "wb").write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", N, N, 8, 2, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(rows, 9)) + chunk(b"IEND", b""))
