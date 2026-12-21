#!/usr/bin/env python3
"""Generate original Minecraft-inspired wallpapers, preview, and icon for Omarchy Craft."""

from __future__ import annotations

import struct
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
THEME = ROOT / "themes" / "minecraft"
BACKGROUNDS = THEME / "backgrounds"

# Palette
OBSIDIAN = (11, 12, 11)
DEEPSLATE = (26, 28, 26)
DEEPSLATE_DARK = (18, 20, 18)
DEEPSLATE_LIGHT = (42, 46, 42)
STONE = (90, 90, 90)
STONE_DARK = (62, 62, 62)
STONE_LIGHT = (122, 122, 122)
DIRT = (134, 96, 67)
DIRT_DARK = (96, 68, 46)
GRASS = (85, 170, 51)
GRASS_DARK = (55, 120, 35)
GRASS_LIGHT = (110, 196, 68)
CREEPER = (74, 237, 84)
CREEPER_DARK = (40, 140, 48)
DIAMOND = (74, 237, 217)
DIAMOND_DARK = (36, 150, 140)
GOLD = (252, 219, 92)
GOLD_DARK = (184, 148, 42)
REDSTONE = (224, 70, 58)
REDSTONE_DARK = (140, 32, 28)
OAK = (162, 114, 64)
OAK_DARK = (110, 76, 40)
LEAF = (48, 112, 40)
NIGHT = (10, 14, 28)
NIGHT_MID = (16, 22, 42)
MOON = (232, 228, 196)
STAR = (220, 226, 210)
LAVA = (232, 112, 32)
WATER = (42, 78, 140)
SKY_DUSK = (28, 36, 64)


def write_png(path: Path, width: int, height: int, rgb: bytes) -> None:
    def chunk(tag: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    raw = b"".join(b"\x00" + rgb[y * width * 3 : (y + 1) * width * 3] for y in range(height))
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    path.write_bytes(
        b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b"")
    )


class Canvas:
    def __init__(self, width: int, height: int, color: tuple[int, int, int]):
        self.width = width
        self.height = height
        self.px = bytearray(width * height * 3)
        self.fill(color)

    def fill(self, color: tuple[int, int, int]) -> None:
        r, g, b = color
        for i in range(0, len(self.px), 3):
            self.px[i] = r
            self.px[i + 1] = g
            self.px[i + 2] = b

    def set(self, x: int, y: int, color: tuple[int, int, int]) -> None:
        if 0 <= x < self.width and 0 <= y < self.height:
            i = (y * self.width + x) * 3
            self.px[i : i + 3] = bytes(color)

    def get(self, x: int, y: int) -> tuple[int, int, int]:
        i = (y * self.width + x) * 3
        return self.px[i], self.px[i + 1], self.px[i + 2]

    def rect(self, x: int, y: int, w: int, h: int, color: tuple[int, int, int]) -> None:
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                self.set(xx, yy, color)

    def scale(self, factor: int) -> "Canvas":
        out = Canvas(self.width * factor, self.height * factor, (0, 0, 0))
        for y in range(self.height):
            for x in range(self.width):
                color = self.get(x, y)
                out.rect(x * factor, y * factor, factor, factor, color)
        return out

    def to_rgb(self) -> bytes:
        return bytes(self.px)


def hash2(x: int, y: int, seed: int = 0) -> int:
    n = (x * 374761393 + y * 668265263 + seed * 1274126177) & 0xFFFFFFFF
    n = (n ^ (n >> 13)) * 1274126177 & 0xFFFFFFFF
    return n ^ (n >> 16)


def shade(color: tuple[int, int, int], delta: int) -> tuple[int, int, int]:
    return tuple(max(0, min(255, c + delta)) for c in color)  # type: ignore[return-value]


CREEPER_FACE = [
    "11111111",
    "11111111",
    "11011011",
    "11011011",
    "11111111",
    "11100111",
    "11011011",
    "11011011",
]


def draw_creeper(canvas: Canvas, ox: int, oy: int, scale: int, face: tuple[int, int, int], eye: tuple[int, int, int]) -> None:
    for y, row in enumerate(CREEPER_FACE):
        for x, cell in enumerate(row):
            color = eye if cell == "0" else face
            canvas.rect(ox + x * scale, oy + y * scale, scale, scale, color)


def wallpaper_creeper_deepslate() -> Canvas:
    w, h = 160, 90
    c = Canvas(w, h, DEEPSLATE)
    for y in range(h):
        for x in range(w):
            n = hash2(x, y, 11)
            if n % 17 == 0:
                c.set(x, y, DEEPSLATE_LIGHT)
            elif n % 13 == 0:
                c.set(x, y, DEEPSLATE_DARK)
            elif n % 29 == 0:
                c.set(x, y, OBSIDIAN)
    # Block grid
    for y in range(0, h, 8):
        for x in range(w):
            c.set(x, y, OBSIDIAN)
    for x in range(0, w, 8):
        for y in range(h):
            c.set(x, y, OBSIDIAN)
    # Ore flecks
    ores = [DIAMOND, GOLD, REDSTONE, CREEPER_DARK]
    for i in range(48):
        x = 2 + (hash2(i, 3, 7) % (w - 4))
        y = 2 + (hash2(i, 9, 5) % (h - 4))
        c.rect(x, y, 2, 2, ores[i % len(ores)])
    draw_creeper(c, 64, 25, 4, CREEPER, OBSIDIAN)
    # Pixel frame around the face
    c.rect(60, 21, 40, 2, CREEPER_DARK)
    c.rect(60, 57, 40, 2, CREEPER_DARK)
    c.rect(60, 21, 2, 38, CREEPER_DARK)
    c.rect(98, 21, 2, 38, CREEPER_DARK)
    return c.scale(16)


def wallpaper_overworld_night() -> Canvas:
    w, h = 160, 90
    c = Canvas(w, h, NIGHT)
    for y in range(52):
        band = NIGHT if y < 28 else NIGHT_MID if y < 42 else SKY_DUSK
        for x in range(w):
            c.set(x, y, band)
            if hash2(x, y, 21) % 47 == 0 and y < 40:
                c.set(x, y, STAR)
    # Square moon
    c.rect(128, 8, 14, 14, MOON)
    c.rect(132, 10, 4, 4, shade(MOON, -28))
    c.rect(136, 16, 3, 3, shade(MOON, -18))
    # Terrain
    heights = []
    height = 58
    for x in range(w):
        height += (hash2(x, 1, 4) % 3) - 1
        height = max(50, min(68, height))
        heights.append(height)
    for x, ground in enumerate(heights):
        for y in range(ground, h):
            if y == ground:
                c.set(x, y, GRASS_LIGHT if hash2(x, y, 2) % 3 else GRASS)
            elif y < ground + 4:
                c.set(x, y, DIRT if hash2(x, y, 6) % 4 else DIRT_DARK)
            else:
                n = hash2(x, y, 8)
                c.set(x, y, STONE_DARK if n % 5 == 0 else STONE if n % 7 else DEEPSLATE)
        # Grass tufts
        if hash2(x, 0, 12) % 9 == 0 and ground > 0:
            c.set(x, ground - 1, GRASS)
    # Block trees
    for tx in (18, 46, 92, 118):
        ground = heights[tx]
        trunk_h = 8 + (hash2(tx, 2, 3) % 4)
        c.rect(tx, ground - trunk_h, 2, trunk_h, OAK)
        c.rect(tx - 3, ground - trunk_h - 6, 8, 6, LEAF)
        c.rect(tx - 2, ground - trunk_h - 8, 6, 2, GRASS_DARK)
    # Small oak hut
    hx, hy = 70, heights[74] - 10
    c.rect(hx, hy, 12, 10, OAK)
    c.rect(hx + 1, hy + 1, 10, 8, OAK_DARK)
    c.rect(hx + 4, hy + 4, 3, 6, OBSIDIAN)
    c.rect(hx + 8, hy + 3, 2, 2, GOLD)
    c.rect(hx - 1, hy - 3, 14, 3, OAK)
    return c.scale(16)


def wallpaper_underground() -> Canvas:
    w, h = 160, 90
    c = Canvas(w, h, STONE_DARK)
    for y in range(h):
        for x in range(w):
            n = hash2(x, y, 19)
            if y > 78:
                c.set(x, y, LAVA if n % 4 else shade(LAVA, -30))
            elif n % 11 == 0:
                c.set(x, y, STONE)
            elif n % 8 == 0:
                c.set(x, y, DEEPSLATE)
            elif n % 19 == 0:
                c.set(x, y, STONE_LIGHT)
            else:
                c.set(x, y, STONE_DARK)
    # Cave mouth
    for y in range(18, 72):
        for x in range(28, 132):
            dx = (x - 80) / 52
            dy = (y - 44) / 28
            if dx * dx + dy * dy < 1:
                c.set(x, y, OBSIDIAN if hash2(x, y, 1) % 6 else DEEPSLATE_DARK)
    # Ore clusters
    def cluster(cx: int, cy: int, color: tuple[int, int, int], dark: tuple[int, int, int], count: int) -> None:
        for i in range(count):
            x = cx + (hash2(i, cx, cy) % 7) - 3
            y = cy + (hash2(i, cy, cx) % 5) - 2
            c.rect(x, y, 2, 2, color if i % 2 == 0 else dark)

    cluster(42, 36, DIAMOND, DIAMOND_DARK, 10)
    cluster(108, 30, GOLD, GOLD_DARK, 9)
    cluster(88, 58, REDSTONE, REDSTONE_DARK, 12)
    cluster(58, 62, CREEPER, CREEPER_DARK, 6)
    # Redstone dust trail
    x, y = 36, 50
    for step in range(40):
        c.set(x, y, REDSTONE)
        c.set(x + 1, y, REDSTONE_DARK)
        x += 1
        if step % 5 == 0:
            y += 1 if hash2(step, 2, 9) % 2 == 0 else -1
        y = max(28, min(66, y))
    # Diamond vein highlight
    for i, (x, y) in enumerate(((48, 40), (50, 41), (47, 42), (52, 39), (51, 43))):
        c.rect(x, y, 2, 2, DIAMOND if i % 2 == 0 else DIAMOND_DARK)
    return c.scale(16)


def make_preview(wallpaper: Canvas) -> Canvas:
    preview = Canvas(2560, 1440, DEEPSLATE)
    preview.px[:] = wallpaper.px
    # Top bar
    preview.rect(0, 0, 2560, 52, DEEPSLATE_DARK)
    preview.rect(0, 52, 2560, 4, CREEPER)
    for i, color in enumerate((CREEPER, DIAMOND, GOLD, REDSTONE, OAK)):
        preview.rect(24 + i * 36, 14, 24, 24, color)
    preview.rect(1180, 18, 200, 16, DEEPSLATE_LIGHT)
    # Focused window
    preview.rect(180, 160, 1400, 1080, DEEPSLATE)
    preview.rect(180, 160, 1400, 8, CREEPER)
    preview.rect(180, 160, 8, 1080, CREEPER)
    preview.rect(1572, 160, 8, 1080, CREEPER)
    preview.rect(180, 1232, 1400, 8, CREEPER)
    preview.rect(220, 220, 520, 28, CREEPER)
    preview.rect(220, 280, 900, 18, (216, 224, 208))
    preview.rect(220, 320, 760, 18, (197, 208, 190))
    preview.rect(220, 360, 840, 18, DIAMOND)
    preview.rect(220, 400, 640, 18, GOLD)
    preview.rect(220, 460, 980, 36, (42, 58, 40))
    # Unfocused window
    preview.rect(1680, 220, 700, 900, DEEPSLATE_DARK)
    preview.rect(1680, 220, 700, 6, DEEPSLATE_LIGHT)
    preview.rect(1720, 280, 280, 18, (107, 117, 104))
    preview.rect(1720, 320, 420, 18, (216, 224, 208))
    # Palette chips
    for i, color in enumerate((REDSTONE, GOLD, GRASS, DIAMOND, (60, 125, 219), CREEPER)):
        preview.rect(220 + i * 140, 1080, 120, 80, color)
    return preview


def make_icon() -> Canvas:
    c = Canvas(16, 16, (0, 0, 0))
    # Transparent-looking black is fine; repo icon is a filled mark.
    c.fill(OBSIDIAN)
    draw_creeper(c, 4, 4, 1, CREEPER, OBSIDIAN)
    return c.scale(16)


def main() -> None:
    BACKGROUNDS.mkdir(parents=True, exist_ok=True)
    walls = {
        "1-creeper-deepslate.png": wallpaper_creeper_deepslate(),
        "2-overworld-night.png": wallpaper_overworld_night(),
        "3-redstone-diamond.png": wallpaper_underground(),
    }
    for name, canvas in walls.items():
        write_png(BACKGROUNDS / name, canvas.width, canvas.height, canvas.to_rgb())
        print(f"wrote {BACKGROUNDS / name} ({canvas.width}x{canvas.height})")
    preview = make_preview(walls["1-creeper-deepslate.png"])
    write_png(THEME / "preview.png", preview.width, preview.height, preview.to_rgb())
    print(f"wrote {THEME / 'preview.png'}")
    icon = make_icon()
    write_png(ROOT / "icon.png", icon.width, icon.height, icon.to_rgb())
    print(f"wrote {ROOT / 'icon.png'}")


if __name__ == "__main__":
    main()
