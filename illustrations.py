"""3x-supersampled editorial vector scenes and Natural Earth atlas renderer."""

from __future__ import annotations

import json
import math
import os
from typing import Callable

from PIL import Image, ImageDraw, ImageFont

from stories import (
    GLOBAL_WIRES,
    HERO_LEADS,
    ILLUSTRATED_BRIEFS,
    REGION_META,
    HeroLead,
    IllustratedBrief,
)

HERE = os.path.dirname(os.path.abspath(__file__))
WORLD_LAND_PATH = os.path.join(HERE, "world_land.json")


def _draw_centered_text(
    draw: ImageDraw.ImageDraw,
    cx: float,
    cy: float,
    text: str,
    font: ImageFont.FreeTypeFont,
    fill: str,
) -> None:
    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    draw.text(
        (cx - tw / 2 - bbox[0], cy - th / 2 - bbox[1]),
        text,
        font=font,
        fill=fill,
    )


def _sw(v: float, k: float) -> int:
    return max(1, round(v * k))


def _draw_hero_kunar(d: ImageDraw.ImageDraw, w: int, h: int, k: float) -> None:
    """Asadabad schoolhouse beside Kunar munitions depot blast."""
    sky_bands = ["#DCE9F5", "#E8EFF4", "#F4EAD7", "#F7DEC2"]
    band_h = h * 0.72 / len(sky_bands)
    for idx, col in enumerate(sky_bands):
        d.rectangle([0, idx * band_h, w, (idx + 1) * band_h + 2 * k], fill=col)

    d.polygon(
        [(0, h * 0.56), (w * 0.14, h * 0.24), (w * 0.30, h * 0.44), (w * 0.48, h * 0.20),
         (w * 0.66, h * 0.40), (w * 0.84, h * 0.22), (w, h * 0.46), (w, h), (0, h)],
        fill="#A49B92",
    )
    d.polygon(
        [(0, h * 0.64), (w * 0.20, h * 0.46), (w * 0.42, h * 0.58), (w * 0.62, h * 0.42),
         (w * 0.86, h * 0.55), (w, h * 0.48), (w, h), (0, h)],
        fill="#C6AA82",
    )
    d.rectangle([0, h * 0.70, w, h], fill="#AE8E62")

    sx0, sy0, sx1, sy1 = w * 0.10, h * 0.43, w * 0.48, h * 0.78
    d.rectangle([sx0, sy0, sx1, sy1], fill="#EAE0CE", outline="#5E5244", width=_sw(2, k))
    d.rectangle([sx0 - 4 * k, sy0 - 7 * k, sx1 + 4 * k, sy0 + 4 * k], fill="#6C493A")
    for wx in (0.14, 0.21, 0.34, 0.41):
        x = w * wx
        d.rectangle([x, h * 0.52, x + w * 0.04, h * 0.64], fill="#385470", outline="#5E5244", width=_sw(1, k))
    d.rectangle([w * 0.265, h * 0.54, w * 0.315, sy1], fill="#4A382C")

    dx0, dy0, dx1, dy1 = w * 0.60, h * 0.56, w * 0.84, h * 0.78
    d.rectangle([dx0, dy0, dx1, dy1], fill="#75685A", outline="#3E362E", width=_sw(2, k))
    for cx, cy, rx, ry, col in (
        (w * 0.72, h * 0.24, w * 0.13, h * 0.16, "#3D3A3A"),
        (w * 0.67, h * 0.34, w * 0.10, h * 0.14, "#524C48"),
        (w * 0.78, h * 0.34, w * 0.10, h * 0.13, "#4A4440"),
        (w * 0.72, h * 0.44, w * 0.09, h * 0.12, "#D97706"),
        (w * 0.72, h * 0.50, w * 0.06, h * 0.08, "#FBBF24"),
    ):
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=col)

    bx, by = w * 0.72, h * 0.53
    for ang in (-145, -115, -75, -45):
        rad = math.radians(ang)
        d.line(
            [(bx, by), (bx + math.cos(rad) * 44 * k, by + math.sin(rad) * 44 * k)],
            fill="#DC2626",
            width=_sw(3, k),
        )


def _draw_hero_ukraine(d: ImageDraw.ImageDraw, w: int, h: int, k: float) -> None:
    """Night sky drone swarm, radar arcs, and Black Sea grain freighter."""
    d.rectangle([0, 0, w, h], fill="#0E1B31")
    rcx, rcy = w * 0.22, h * 0.80
    for rad in (w * 0.18, w * 0.32, w * 0.46, w * 0.60):
        d.arc([rcx - rad, rcy - rad, rcx + rad, rcy + rad], 200, 355, fill="#1E3F66", width=_sw(2, k))
    d.line([(rcx, rcy), (w * 0.52, h * 0.18)], fill="#2D6A9F", width=_sw(2, k))

    d.rectangle([0, h * 0.76, w, h], fill="#132D4C")
    d.line([(0, h * 0.76), (w, h * 0.76)], fill="#3B6E9C", width=_sw(2, k))

    bars = [(0.02, 0.50, 0.07), (0.08, 0.42, 0.14), (0.15, 0.54, 0.21), (0.22, 0.46, 0.28)]
    for b_idx, (x0, y0, x1) in enumerate(bars):
        d.rectangle([w * x0, h * y0, w * x1, h * 0.76], fill="#162844")
        # Subtle lit city-skyline windows
        bx_mid = w * (x0 + x1) / 2
        wy = h * y0 + 5 * k
        row_idx = 0
        while wy < h * 0.72:
            if (b_idx + row_idx) % 2 == 0:
                d.rectangle([bx_mid - 3.0 * k, wy, bx_mid - 0.8 * k, wy + 2.4 * k], fill="#FDE68A")
            if (b_idx + row_idx) % 3 == 0:
                d.rectangle([bx_mid + 0.8 * k, wy, bx_mid + 3.0 * k, wy + 2.4 * k], fill="#64748B")
            wy += 5.5 * k
            row_idx += 1

    d.polygon(
        [(w * 0.56, h * 0.70), (w * 0.90, h * 0.70), (w * 0.86, h * 0.79), (w * 0.60, h * 0.79)],
        fill="#7C2D12",
    )
    d.rectangle([w * 0.63, h * 0.62, w * 0.70, h * 0.70], fill="#D97706")
    d.rectangle([w * 0.71, h * 0.62, w * 0.78, h * 0.70], fill="#F59E0B")
    d.rectangle([w * 0.81, h * 0.58, w * 0.87, h * 0.70], fill="#E2E8F0")

    drones = [(0.34, 0.26), (0.50, 0.18), (0.64, 0.28), (0.72, 0.23), (0.88, 0.34)]
    for dx, dy in drones:
        px, py = w * dx, h * dy
        d.line([(px + 34 * k, py - 16 * k), (px, py)], fill="#991B1B", width=_sw(2, k))
        d.polygon(
            [(px - 12 * k, py + 4 * k), (px + 10 * k, py - 6 * k), (px + 4 * k, py + 8 * k)],
            fill="#E2E8F0",
        )
    for ix, iy in ((0.44, 0.38), (0.70, 0.34)):
        cx, cy = w * ix, h * iy
        d.line([(rcx, rcy), (cx, cy)], fill="#38BDF8", width=_sw(2, k))
        d.ellipse([cx - 10 * k, cy - 10 * k, cx + 10 * k, cy + 10 * k], fill="#F59E0B")
        d.ellipse([cx - 5 * k, cy - 5 * k, cx + 5 * k, cy + 5 * k], fill="#FEF3C7")


def _draw_hero_taiwan(d: ImageDraw.ImageDraw, w: int, h: int, k: float) -> None:
    """Ballot box + nuclear referendum split with Taiwan Strait jets & ships."""
    d.rectangle([0, 0, w * 0.47, h], fill="#EFEAE0")
    d.rectangle([w * 0.47, 0, w, h * 0.62], fill="#CBE2F0")
    d.rectangle([w * 0.47, h * 0.62, w, h], fill="#1D4E7A")

    step = max(2, round(14 * k))
    for yy in range(round(8 * k), int(h * 0.92), step):
        d.line([(w * 0.47, yy), (w * 0.47, min(h - 6 * k, yy + 8 * k))], fill="#B91C1C", width=_sw(3, k))

    bx0, by0, bx1, by1 = w * 0.11, h * 0.46, w * 0.37, h * 0.86
    d.rectangle([bx0, by0, bx1, by1], fill="#FFFFFF", outline="#1E3A5F", width=_sw(3, k))
    d.rectangle([bx0 - 4 * k, by0 - 6 * k, bx1 + 4 * k, by0 + 6 * k], fill="#1E3A5F")
    d.rectangle([w * 0.18, by0 - 1 * k, w * 0.30, by0 + 3 * k], fill="#0F172A")
    d.polygon(
        [(w * 0.19, h * 0.18), (w * 0.29, h * 0.16), (w * 0.30, h * 0.45), (w * 0.20, h * 0.45)],
        fill="#FFFDF9",
        outline="#1E3A5F",
        width=_sw(2, k),
    )
    d.line([(w * 0.22, h * 0.31), (w * 0.24, h * 0.36), (w * 0.28, h * 0.25)], fill="#0F766E", width=_sw(4, k))

    d.polygon(
        [(w * 0.03, h * 0.86), (w * 0.05, h * 0.64), (w * 0.09, h * 0.64), (w * 0.11, h * 0.86)],
        fill="#94A3B8",
        outline="#475569",
        width=_sw(2, k),
    )
    # Soft cooling-tower steam puffs above the nuclear tower
    for sx, sy, sr, scol in (
        (0.068, 0.59, 4.2, "#CBD5E1"),
        (0.060, 0.53, 5.2, "#E2E8F0"),
        (0.072, 0.47, 6.0, "#F8FAFC"),
    ):
        d.ellipse(
            [w * sx - sr * k, h * sy - sr * 0.65 * k, w * sx + sr * k, h * sy + sr * 0.65 * k],
            fill=scol,
        )

    for jx, jy in ((0.60, 0.20), (0.66, 0.18), (0.84, 0.32), (0.68, 0.36), (0.82, 0.40)):
        cx, cy = w * jx, h * jy
        d.polygon(
            [(cx - 16 * k, cy), (cx + 12 * k, cy - 8 * k), (cx + 6 * k, cy), (cx + 12 * k, cy + 8 * k)],
            fill="#334155",
        )

    for sx, sy in ((0.56, 0.68), (0.76, 0.72)):
        x, y = w * sx, h * sy
        d.polygon(
            [(x - 22 * k, y), (x + 22 * k, y), (x + 16 * k, y + 10 * k), (x - 18 * k, y + 10 * k)],
            fill="#475569",
        )
        d.rectangle([x - 6 * k, y - 9 * k, x + 6 * k, y], fill="#64748B")


def _draw_hero_germany(d: ImageDraw.ImageDraw, w: int, h: int, k: float) -> None:
    """Berlin Reichstag dome + €556 billion vs €210.4 billion fiscal bars."""
    d.rectangle([0, 0, w, h], fill="#EAE6DC")
    for gy in (0.22, 0.40, 0.58, 0.76):
        d.line([(w * 0.52, h * gy), (w * 0.94, h * gy)], fill="#D4CEC0", width=_sw(2, k))

    rx0, rx1, ry1 = w * 0.06, w * 0.46, h * 0.78
    d.rectangle([rx0, h * 0.50, rx1, ry1], fill="#D6CFC0", outline="#57534E", width=_sw(2, k))
    dcx, dcy = w * 0.26, h * 0.50
    d.pieslice(
        [dcx - 36 * k, dcy - 44 * k, dcx + 36 * k, dcy + 44 * k],
        180,
        360,
        fill="#93C5FD",
        outline="#334155",
        width=_sw(2, k),
    )
    for ox in (-16 * k, 0.0, 16 * k):
        d.arc(
            [dcx - abs(ox) - 10 * k, dcy - 44 * k, dcx + abs(ox) + 10 * k, dcy + 44 * k],
            180,
            360,
            fill="#475569",
            width=_sw(1, k),
        )
    d.line([(w * 0.12, h * 0.50), (w * 0.12, h * 0.28)], fill="#334155", width=_sw(2, k))
    for fi, fc in enumerate(("#111827", "#DC2626", "#FACC15")):
        d.rectangle([w * 0.12, h * 0.28 + fi * 6 * k, w * 0.19, h * 0.28 + (fi + 1) * 6 * k], fill=fc)
    step = max(2, round(16 * k))
    for px in range(int(rx0 + 14 * k), int(rx1 - 10 * k), step):
        d.rectangle([px, h * 0.56, px + 6 * k, ry1], fill="#EFECE4", outline="#78716C", width=_sw(1, k))

    base_y = h * 0.64
    d.rectangle([w * 0.56, h * 0.12, w * 0.70, base_y], fill="#1E4D7B")
    d.rectangle([w * 0.76, h * 0.43, w * 0.90, base_y], fill="#B45309")
    split_x = w * 0.56 + (w * 0.34) * (317 / 577)
    d.rectangle([w * 0.56, h * 0.68, split_x, h * 0.74], fill="#15803D")
    d.rectangle([split_x, h * 0.68, w * 0.90, h * 0.74], fill="#B91C1C")


def _draw_brief_kenya(d: ImageDraw.ImageDraw, w: int, h: int, k: float) -> None:
    d.rectangle([0, 0, w, h], fill="#F5EFE2")
    for i, c in enumerate(("#111827", "#B91C1C", "#15803D")):
        d.rectangle([0, h * 0.22 + i * 5 * k, w, h * 0.22 + (i + 1) * 5 * k], fill=c)
    d.line([(w * 0.5, h * 0.30), (w * 0.5, h * 0.72)], fill="#78350F", width=_sw(4, k))
    d.line([(w * 0.24, h * 0.38), (w * 0.76, h * 0.38)], fill="#B45309", width=_sw(4, k))
    d.polygon([(w * 0.18, h * 0.60), (w * 0.30, h * 0.60), (w * 0.24, h * 0.38)], outline="#92400E", width=_sw(2, k))
    d.polygon([(w * 0.70, h * 0.60), (w * 0.82, h * 0.60), (w * 0.76, h * 0.38)], outline="#92400E", width=_sw(2, k))
    d.rectangle([w * 0.32, h * 0.70, w * 0.68, h * 0.80], fill="#78350F")


def _draw_brief_australia(d: ImageDraw.ImageDraw, w: int, h: int, k: float) -> None:
    d.rectangle([0, 0, w, h], fill="#EFEBF6")
    d.rectangle([w * 0.18, h * 0.44, w * 0.44, h * 0.78], fill="#B91C1C")
    d.rectangle([w * 0.52, h * 0.24, w * 0.80, h * 0.78], fill="#1E3A8A")
    d.line([(w * 0.28, h * 0.35), (w * 0.66, h * 0.19)], fill="#5B3E8E", width=_sw(4, k))
    d.polygon([(w * 0.69, h * 0.17), (w * 0.58, h * 0.15), (w * 0.63, h * 0.26)], fill="#5B3E8E")


def _draw_brief_retail(d: ImageDraw.ImageDraw, w: int, h: int, k: float) -> None:
    d.rectangle([0, 0, w, h], fill="#10203A")
    for gy in (0.30, 0.50, 0.70):
        d.line([(8 * k, h * gy), (w - 8 * k, h * gy)], fill="#1E3A5F", width=_sw(1, k))
    for i, (bh, col) in enumerate(((0.22, "#38BDF8"), (0.34, "#38BDF8"), (0.48, "#10B981"), (0.62, "#F59E0B"))):
        x0 = w * (0.14 + i * 0.19)
        d.rectangle([x0, h * (0.80 - bh), x0 + w * 0.13, h * 0.80], fill=col)


def _draw_brief_hormuz(d: ImageDraw.ImageDraw, w: int, h: int, k: float) -> None:
    d.rectangle([0, 0, w, h * 0.58], fill="#F5DFC6")
    d.rectangle([0, h * 0.58, w, h], fill="#1E4D7B")
    d.polygon([(w * 0.18, h * 0.56), (w * 0.80, h * 0.56), (w * 0.74, h * 0.68), (w * 0.24, h * 0.68)], fill="#334155")
    d.rectangle([w * 0.26, h * 0.46, w * 0.42, h * 0.56], fill="#B91C1C")
    d.ellipse([w * 0.54, h * 0.36, w * 0.72, h * 0.56], fill="#EA580C")
    d.ellipse([w * 0.58, h * 0.42, w * 0.68, h * 0.54], fill="#FACC15")
    d.ellipse([w * 0.44, h * 0.18, w * 0.68, h * 0.42], fill="#52525B")


def _draw_brief_peru(d: ImageDraw.ImageDraw, w: int, h: int, k: float) -> None:
    d.rectangle([0, 0, w, h], fill="#D7E6DF")
    d.polygon([(0, h * 0.78), (w * 0.28, h * 0.32), (w * 0.55, h * 0.66), (w * 0.85, h * 0.28), (w, h * 0.62), (w, h), (0, h)], fill="#3F6212")
    cx, cy = w * 0.50, h * 0.44
    d.line([(cx - 34 * k, cy - 12 * k), (cx + 34 * k, cy - 12 * k)], fill="#1E293B", width=_sw(3, k))
    d.ellipse([cx - 18 * k, cy - 6 * k, cx + 16 * k, cy + 12 * k], fill="#1E293B")
    d.line([(cx + 14 * k, cy + 2 * k), (cx + 34 * k, cy - 2 * k)], fill="#1E293B", width=_sw(4, k))
    d.rectangle([cx - 4 * k, cy - 1 * k, cx + 4 * k, cy + 5 * k], fill="#EF4444")


def _draw_brief_techlaw(d: ImageDraw.ImageDraw, w: int, h: int, k: float) -> None:
    d.rectangle([0, 0, w * 0.5, h], fill="#0F172A")
    d.rectangle([w * 0.5, 0, w, h], fill="#E2E8F0")
    d.ellipse([w * 0.16, h * 0.30, w * 0.36, h * 0.56], outline="#38BDF8", width=_sw(3, k))
    d.ellipse([w * 0.22, h * 0.38, w * 0.30, h * 0.48], fill="#38BDF8")
    d.ellipse([w * 0.64, h * 0.32, w * 0.84, h * 0.58], fill="#334155")
    d.polygon([(w * 0.52, h * 0.16), (w * 0.44, h * 0.46), (w * 0.54, h * 0.46), (w * 0.46, h * 0.78), (w * 0.58, h * 0.42), (w * 0.49, h * 0.42)], fill="#DC2626")


def _draw_brief_football(d: ImageDraw.ImageDraw, w: int, h: int, k: float) -> None:
    d.rectangle([0, 0, w, h * 0.48], fill="#0F172A")
    d.rectangle([0, h * 0.48, w, h], fill="#15803D")
    d.line([(0, h * 0.57), (w, h * 0.57)], fill="#DCFCE7", width=_sw(2, k))
    d.rectangle([w * 0.28, h * 0.48, w * 0.72, h * 0.70], outline="#FFFFFF", width=_sw(2, k))
    d.rectangle([w * 0.30, h * 0.14, w * 0.86, h * 0.42], fill="#1E293B", outline="#E8B84B", width=_sw(2, k))
    x4, y4 = w * 0.40, h * 0.20
    d.line([(x4, y4), (x4, y4 + 12 * k), (x4 + 12 * k, y4 + 12 * k)], fill="#FDE68A", width=_sw(3, k))
    d.line([(x4 + 10 * k, y4), (x4 + 10 * k, y4 + 20 * k)], fill="#FDE68A", width=_sw(3, k))
    d.line([(w * 0.55, h * 0.28), (w * 0.62, h * 0.28)], fill="#94A3B8", width=_sw(3, k))
    d.rounded_rectangle([w * 0.67, h * 0.20, w * 0.77, h * 0.36], radius=_sw(4, k), outline="#F8FAFC", width=_sw(3, k))
    d.ellipse([w * 0.44, h * 0.64, w * 0.56, h * 0.78], fill="#FFFFFF", outline="#111827", width=_sw(2, k))


def _draw_brief_mariana(d: ImageDraw.ImageDraw, w: int, h: int, k: float) -> None:
    for i, col in enumerate(("#0284C7", "#0369A1", "#075985", "#0C4A6E", "#082F49")):
        d.rectangle([0, i * h * 0.2, w, (i + 1) * h * 0.2 + 2 * k], fill=col)
    d.polygon([(0, h * 0.36), (w * 0.42, h * 0.78), (0, h)], fill="#1E293B")
    d.polygon([(w, h * 0.34), (w * 0.58, h * 0.78), (w, h)], fill="#1E293B")
    d.ellipse([w * 0.42, h * 0.68, w * 0.58, h * 0.80], fill="#EA580C")
    d.ellipse([w * 0.46, h * 0.71, w * 0.54, h * 0.77], fill="#FACC15")
    d.ellipse([w * 0.36, h * 0.28, w * 0.62, h * 0.42], fill="#FACC15", outline="#713F12", width=_sw(2, k))
    d.arc([w * 0.34, h * 0.42, w * 0.66, h * 0.66], 20, 160, fill="#38BDF8", width=_sw(2, k))


HERO_PAINTERS: dict[str, Callable[[ImageDraw.ImageDraw, int, int, float], None]] = {
    "kunar": _draw_hero_kunar,
    "ukraine": _draw_hero_ukraine,
    "taiwan": _draw_hero_taiwan,
    "germany": _draw_hero_germany,
}

BRIEF_PAINTERS: dict[str, Callable[[ImageDraw.ImageDraw, int, int, float], None]] = {
    "kenya": _draw_brief_kenya,
    "australia": _draw_brief_australia,
    "retail": _draw_brief_retail,
    "hormuz": _draw_brief_hormuz,
    "peru": _draw_brief_peru,
    "techlaw": _draw_brief_techlaw,
    "football": _draw_brief_football,
    "mariana": _draw_brief_mariana,
}


def render_hero_scene(
    lead: HeroLead,
    w: int,
    h: int,
    font_num: ImageFont.FreeTypeFont,
    font_stat: ImageFont.FreeTypeFont,
    scale: int = 3,
) -> Image.Image:
    """Render a native-scale (3x) Tier-1 hero illustration with badge and stat pill."""
    w_px = int(round(w * scale))
    h_px = int(round(h * scale))
    im = Image.new("RGB", (w_px, h_px), "#F6F1E7")
    d = ImageDraw.Draw(im)
    HERO_PAINTERS[lead.scene_id](d, w_px, h_px, scale / 2.0)

    reg_col = REGION_META[lead.region].color
    # Top-left rounded-square number badge (consistent across tiers)
    bx0, by0 = 6.0 * scale, 6.0 * scale
    bx1, by1 = 29.0 * scale, 25.0 * scale
    d.rounded_rectangle(
        [bx0, by0, bx1, by1],
        radius=round(3.0 * scale),
        fill=reg_col,
        outline="#FFFFFF",
        width=max(1, round(1.3 * scale)),
    )
    _draw_centered_text(d, (bx0 + bx1) / 2, (by0 + by1) / 2, f"{lead.num:02d}", font_num, "#FFFFFF")

    # Bottom-right stat pill
    tw = d.textlength(lead.stat, font=font_stat)
    pw = tw + 13.0 * scale
    ph = 17.0 * scale
    px0, py0 = w_px - pw - 6.0 * scale, h_px - ph - 6.0 * scale
    d.rounded_rectangle(
        [px0, py0, px0 + pw, py0 + ph],
        radius=round(3.0 * scale),
        fill="#111E33",
        outline="#E8B84B",
        width=max(1, round(1.0 * scale)),
    )
    _draw_centered_text(d, px0 + pw / 2, py0 + ph / 2, lead.stat, font_stat, "#FDE68A")
    d.rectangle([0, 0, w_px - 1, h_px - 1], outline="#D2C9B6", width=max(1, round(0.7 * scale)))
    return im


def render_brief_scene(
    brief: IllustratedBrief,
    w: int,
    h: int,
    font_num: ImageFont.FreeTypeFont,
    font_stat: ImageFont.FreeTypeFont,
    scale: int = 3,
) -> Image.Image:
    """Render a native-scale (3x) Tier-2 brief scene with badge and bottom stat bar."""
    strip_h = 15
    scene_h = h - strip_h
    w_px = int(round(w * scale))
    h_px = int(round(h * scale))
    scene_px = int(round(scene_h * scale))

    out = Image.new("RGB", (w_px, h_px), "#111E33")
    scene = Image.new("RGB", (w_px, scene_px), "#F6F1E7")
    sd = ImageDraw.Draw(scene)
    BRIEF_PAINTERS[brief.scene_id](sd, w_px, scene_px, scale / 2.0)
    out.paste(scene, (0, 0))

    d = ImageDraw.Draw(out)
    reg_col = REGION_META[brief.region].color
    bx0, by0 = 3.5 * scale, 3.5 * scale
    bx1, by1 = 23.5 * scale, 19.5 * scale
    d.rounded_rectangle(
        [bx0, by0, bx1, by1],
        radius=round(2.5 * scale),
        fill=reg_col,
        outline="#FFFFFF",
        width=max(1, round(1.1 * scale)),
    )
    _draw_centered_text(d, (bx0 + bx1) / 2, (by0 + by1) / 2, f"{brief.num:02d}", font_num, "#FFFFFF")

    d.rectangle([0, scene_px, w_px, h_px], fill="#111E33")
    _draw_centered_text(d, w_px / 2, scene_px + (h_px - scene_px) / 2, brief.stat, font_stat, "#FDE68A")
    d.rectangle([0, 0, w_px - 1, h_px - 1], outline="#D2C9B6", width=max(1, round(0.7 * scale)))
    return out


def project_lon_lat(
    lon: float,
    lat: float,
    w: float,
    h: float,
    lon_min: float = -168.0,
    lon_max: float = 178.0,
    lat_min: float = -56.0,
    lat_max: float = 74.0,
) -> tuple[float, float]:
    """Equirectangular projection fitted to the compact atlas box."""
    x = (lon - lon_min) / (lon_max - lon_min) * w
    y = (lat_max - lat) / (lat_max - lat_min) * h
    return x, y


def render_world_map(
    base_img: Image.Image,
    box: tuple[int, int, int, int],
    font_pin: ImageFont.FreeTypeFont,
    scale: int = 3,
) -> None:
    """Draw native-scale (3x) Natural Earth map with 12 numbered pins + 24 wire dots."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    w_px, h_px = int(round(w * scale)), int(round(h * scale))

    map_im = Image.new("RGB", (w_px, h_px), "#DCEBF2")
    md = ImageDraw.Draw(map_im)

    for lon in range(-150, 181, 30):
        gx, _ = project_lon_lat(lon, 0, w_px, h_px)
        md.line([(gx, 0), (gx, h_px)], fill="#C8DDE8", width=max(1, round(0.7 * scale)))
    for lat in (-30, 0, 30, 60):
        _, gy = project_lon_lat(0, lat, w_px, h_px)
        lw = max(1, round((1.2 if lat == 0 else 0.7) * scale))
        md.line([(0, gy), (w_px, gy)], fill="#C8DDE8", width=lw)

    with open(WORLD_LAND_PATH, "r", encoding="utf-8") as f:
        land_polys = json.load(f)
    for poly in land_polys:
        pts = [project_lon_lat(lon, lat, w_px, h_px) for lon, lat in poly]
        if len(pts) >= 3:
            md.polygon(pts, fill="#E5DEC9", outline="#9D937F")

    # Subtle dots for Tier-3 wire stories (13..36)
    r_dot_out = 2.6 * scale
    r_dot_in = 1.85 * scale
    for wire in GLOBAL_WIRES:
        tx, ty = project_lon_lat(wire.lon, wire.lat, w_px, h_px)
        col = REGION_META[wire.region].color
        md.ellipse([tx - r_dot_out, ty - r_dot_out, tx + r_dot_out, ty + r_dot_out], fill="#FFFFFF")
        md.ellipse([tx - r_dot_in, ty - r_dot_in, tx + r_dot_in, ty + r_dot_in], fill=col)

    # Numbered pins for the 12 illustrated stories (1..12) in logical coords
    r_pin = 6.2
    illustrated = [*HERO_LEADS, *ILLUSTRATED_BRIEFS]
    placed: list[tuple[int, str, float, float, float, float]] = []
    for item in illustrated:
        tx, ty = project_lon_lat(item.lon, item.lat, w, h)
        tx = max(8.0, min(w - 8.0, tx))
        ty = max(8.0, min(h - 8.0, ty))
        px = max(8.0, min(w - 8.0, tx + item.dx))
        py = max(8.0, min(h - 8.0, ty + item.dy))
        placed.append((item.num, item.region, tx, ty, px, py))

    # Collision check among numbered pins 1..12
    min_dist = 2 * r_pin + 0.8
    collisions: list[str] = []
    for i in range(len(placed)):
        n1, _, _, _, ax, ay = placed[i]
        for j in range(i + 1, len(placed)):
            n2, _, _, _, bx, by = placed[j]
            dist = math.hypot(ax - bx, ay - by)
            if dist < min_dist:
                collisions.append(f"#{n1}-#{n2}={dist:.1f}px")
    if collisions:
        raise ValueError(f"Map pin overlap (<{min_dist:.1f}px): {', '.join(collisions)}")

    # Leader ticks for nudged pins
    for _, _, tx, ty, px, py in placed:
        if math.hypot(px - tx, py - ty) > 1.8:
            md.line([(tx * scale, ty * scale), (px * scale, py * scale)], fill="#334155", width=max(1, round(1.0 * scale)))

    # Smooth 3x circular pin discs + numbers
    rr = r_pin * scale
    halo = rr + 1.2 * scale
    for num, region, _, _, px, py in placed:
        lx, ly = px * scale, py * scale
        md.ellipse([lx - halo, ly - halo, lx + halo, ly + halo], fill="#FFFFFF")
        md.ellipse([lx - rr, ly - rr, lx + rr, ly + rr], fill=REGION_META[region].color)
        _draw_centered_text(md, lx, ly - 0.3 * scale, str(num), font_pin, "#FFFFFF")

    md.rectangle([0, 0, w_px - 1, h_px - 1], outline="#9D937F", width=max(1, round(0.8 * scale)))
    base_img.paste(map_im, (int(round(x0 * scale)), int(round(y0 * scale))))
