#!/usr/bin/env python3
"""Generate the 1024x1024 broadsheet PNG for Saturday 28 November 2026.

Concept: "THE GLOBAL CHRONICLE — Saturday Front Page"
Rendered end-to-end at 3x resolution (3072x3072) and downscaled to 1024x1024
with LANCZOS resampling for crisp, anti-aliased typography, badges, vectors,
and Natural Earth coastlines.

Three-tier illustrated broadsheet covering 36 verified Saturday 28 November 2026
stories strictly ordered by importance (#01-#36) across 6 continents, 7 regions,
and 12 canonical beats:
  - Enlarged, connected DAY IN UTC chronology bar with story cross-references
  - Tier 1: 4 big illustrated hero leads (#01-#04) with "WHY IT MATTERS" synthesis
  - Mid-page anchor: dark navy "KEY FIGURES / BY STORY #" 6-figure KPI band
  - Tier 2: 8 illustrated briefs (#05-#12)
  - Weekend Markets Tape ("Friday 27 November close · closed Saturday")
  - Tier 3: 24 global wires (#13-#36) + 12-beat index + compact bottom-right map
  - Date Check strip + merged "HOW TO READ THIS PAGE" reader-guide footer

Standard library + Pillow only. Deterministic byte-identical output.
"""

from __future__ import annotations

import argparse
import os
from typing import Sequence

from PIL import Image, ImageDraw, ImageFont

from illustrations import render_brief_scene, render_hero_scene, render_world_map
from stories import (
    CANONICAL_BEATS,
    GLOBAL_WIRES,
    HERO_LEADS,
    ILLUSTRATED_BRIEFS,
    KPI_ITEMS,
    MARKETS_ROW_1,
    MARKETS_ROW_2,
    REGION_META,
    UTC_TIMELINE,
    SummaryCounts,
    validate_dataset,
)

WIDTH = 1024
HEIGHT = 1024
SCALE = 3
MARGIN_X = 14
CONTENT_W = WIDTH - 2 * MARGIN_X  # 996 logical px

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_OUT = os.path.join(HERE, "entry.png")

PALETTE = {
    "paper": "#F8F4EA",
    "card": "#FFFDF9",
    "tint": "#F2ECE0",
    "navy": "#111E33",
    "navy_mid": "#1B2A42",
    "gold": "#E8B84B",
    "gold_soft": "#FDE68A",
    "crimson": "#9E1B24",
    "crimson_bg": "#FFF6F6",
    "ink": "#141619",
    "ink_soft": "#3B3934",
    "ink_muted": "#666157",
    "rule": "#D2C9B6",
    "rule_light": "#E4DDD0",
    "up": "#15803D",
    "down": "#B91C1C",
    "claimed_fg": "#92400E",
    "claimed_bg": "#FEF3C7",
    "claimed_bd": "#D97706",
    "reported_fg": "#334155",
    "reported_bg": "#E2E8F0",
    "reported_bd": "#94A3B8",
    "confirmed_fg": "#2A6041",
    "confirmed_bg": "#EEF5F0",
    "confirmed_bd": "#B4D1BF",
    "utc_fg": "#1E3A5F",
    "utc_bg": "#EAF0F6",
    "utc_bd": "#94A3B8",
}

FONT_DIR = "/usr/share/fonts/truetype/noto"
LOCAL_FONT_DIR = os.path.join(HERE, "fonts")
FONT_PATHS = {
    "display": os.path.join(LOCAL_FONT_DIR, "Merriweather-Black.ttf"),
    "serif_bold": os.path.join(LOCAL_FONT_DIR, "Merriweather-Black.ttf"),
    "serif_italic": f"{FONT_DIR}/NotoSerif-BoldItalic.ttf",
    "sans_reg": f"{FONT_DIR}/NotoSans-Regular.ttf",
    "sans_med": f"{FONT_DIR}/NotoSans-Medium.ttf",
    "sans_semi": f"{FONT_DIR}/NotoSans-SemiBold.ttf",
    "sans_bold": f"{FONT_DIR}/NotoSans-Bold.ttf",
    "sans_sc_reg": f"{FONT_DIR}/NotoSans-SemiCondensed.ttf",
    "sans_sc_med": f"{FONT_DIR}/NotoSans-SemiCondensedMedium.ttf",
    "sans_sc_bold": f"{FONT_DIR}/NotoSans-SemiCondensedBold.ttf",
    "sans_c_reg": f"{FONT_DIR}/NotoSans-Condensed.ttf",
    "sans_c_bold": f"{FONT_DIR}/NotoSans-CondensedBold.ttf",
}


class FontPack:
    """Cached loader for local Merriweather Black and system Noto TrueType fonts scaled for 3x render."""

    def __init__(self, scale: int = SCALE) -> None:
        self.scale = scale
        self._cache: dict[tuple[str, float], ImageFont.FreeTypeFont] = {}

    def get(self, key: str, size: float) -> ImageFont.FreeTypeFont:
        cache_key = (key, size)
        if cache_key not in self._cache:
            self._cache[cache_key] = ImageFont.truetype(FONT_PATHS[key], size=size * self.scale)
        return self._cache[cache_key]


def s(v: float) -> float:
    return v * SCALE


def si(v: float) -> int:
    return int(round(v * SCALE))


def sw(v: float) -> int:
    return max(1, int(round(v * SCALE)))


def text_w(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont) -> float:
    return draw.textlength(text, font=font) / SCALE


def draw_text(
    draw: ImageDraw.ImageDraw,
    x: float,
    y: float,
    text: str,
    font: ImageFont.FreeTypeFont,
    fill: str,
) -> None:
    draw.text((s(x), s(y)), text, font=font, fill=fill)


def draw_centered_text(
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
    draw.text((s(cx) - tw / 2 - bbox[0], s(cy) - th / 2 - bbox[1]), text, font=font, fill=fill)


def draw_rect(
    draw: ImageDraw.ImageDraw,
    x0: float,
    y0: float,
    x1: float,
    y1: float,
    fill: str | None = None,
    outline: str | None = None,
    width: float = 1.0,
) -> None:
    draw.rectangle(
        [s(x0), s(y0), s(x1), s(y1)],
        fill=fill,
        outline=outline,
        width=sw(width) if outline else 0,
    )


def draw_rrect(
    draw: ImageDraw.ImageDraw,
    x0: float,
    y0: float,
    x1: float,
    y1: float,
    radius: float,
    fill: str | None = None,
    outline: str | None = None,
    width: float = 1.0,
) -> None:
    draw.rounded_rectangle(
        [s(x0), s(y0), s(x1), s(y1)],
        radius=si(radius),
        fill=fill,
        outline=outline,
        width=sw(width) if outline else 0,
    )


def draw_line(
    draw: ImageDraw.ImageDraw,
    x0: float,
    y0: float,
    x1: float,
    y1: float,
    fill: str,
    width: float = 1.0,
) -> None:
    draw.line([(s(x0), s(y0)), (s(x1), s(y1))], fill=fill, width=sw(width))


def draw_ellipse(
    draw: ImageDraw.ImageDraw,
    x0: float,
    y0: float,
    x1: float,
    y1: float,
    fill: str | None = None,
    outline: str | None = None,
    width: float = 1.0,
) -> None:
    draw.ellipse(
        [s(x0), s(y0), s(x1), s(y1)],
        fill=fill,
        outline=outline,
        width=sw(width) if outline else 0,
    )


def check_single_line_width(
    draw: ImageDraw.ImageDraw,
    segments: Sequence[tuple[str, ImageFont.FreeTypeFont, str]],
    max_width: float,
    label: str,
) -> float:
    total = sum(text_w(draw, t, f) for t, f, _ in segments)
    if total > max_width:
        joined = "".join(t for t, _, _ in segments)
        raise ValueError(f"Line overflow in {label}: {total:.1f}px > {max_width:.1f}px: {joined}")
    return total


def draw_segments_single_line(
    draw: ImageDraw.ImageDraw,
    x: float,
    y: float,
    max_width: float,
    segments: Sequence[tuple[str, ImageFont.FreeTypeFont, str]],
    label: str,
) -> float:
    """Draw mixed-font inline segments on one line; raise ValueError on overflow."""
    check_single_line_width(draw, segments, max_width, label)
    cx = x
    for txt, font, fill in segments:
        draw_text(draw, cx, y, txt, font, fill)
        cx += text_w(draw, txt, font)
    return cx


def draw_wrapped_segments(
    draw: ImageDraw.ImageDraw,
    x: float,
    y: float,
    max_width: float,
    segments: Sequence[tuple[str, ImageFont.FreeTypeFont, str]],
    line_height: float,
    max_lines: int,
    label: str,
) -> int:
    """Wrap mixed-font inline segments onto fixed lines; raise ValueError on overflow."""
    tokens: list[tuple[str, ImageFont.FreeTypeFont, str]] = []
    for txt, font, fill in segments:
        parts = txt.split(" ")
        for idx, part in enumerate(parts):
            tok = part + (" " if idx < len(parts) - 1 else "")
            if tok:
                tokens.append((tok, font, fill))

    lines: list[list[tuple[str, ImageFont.FreeTypeFont, str]]] = [[]]
    cur_w = 0.0
    for tok, font, fill in tokens:
        stripped = tok.rstrip(" ")
        w_tok = text_w(draw, tok, font)
        w_strip = text_w(draw, stripped, font)
        if lines[-1] and cur_w + w_strip > max_width:
            pt, pf, pc = lines[-1][-1]
            lines[-1][-1] = (pt.rstrip(" "), pf, pc)
            lines.append([(tok, font, fill)])
            cur_w = w_tok
        else:
            lines[-1].append((tok, font, fill))
            cur_w += w_tok

    if lines and lines[-1]:
        t, f, c = lines[-1][-1]
        lines[-1][-1] = (t.rstrip(" "), f, c)

    if len(lines) > max_lines:
        joined = " / ".join("".join(t for t, _, _ in ln) for ln in lines)
        raise ValueError(f"Text overflow in {label}: {len(lines)} > {max_lines} lines: {joined}")

    for li, line in enumerate(lines):
        cx = x
        cy = y + li * line_height
        for txt, font, fill in line:
            draw_text(draw, cx, cy, txt, font, fill)
            cx += text_w(draw, txt, font)
    return len(lines)


def draw_pill(
    draw: ImageDraw.ImageDraw,
    x: float,
    y: float,
    text: str,
    font: ImageFont.FreeTypeFont,
    bg: str,
    fg: str,
    pad_x: float = 4.2,
    pad_y: float = 1.6,
    radius: float = 2.5,
    outline: str | None = None,
) -> float:
    tw = text_w(draw, text, font)
    bbox = font.getbbox(text)
    th = (bbox[3] - bbox[1]) / SCALE
    w = tw + 2 * pad_x
    h = th + 2 * pad_y + 1.4
    draw_rrect(draw, x, y, x + w, y + h, radius=radius, fill=bg, outline=outline, width=0.65)
    draw_centered_text(draw, x + w / 2, y + h / 2, text, font, fg)
    return x + w


def draw_status_pill(
    draw: ImageDraw.ImageDraw,
    x: float,
    y: float,
    tag: str | None,
    font: ImageFont.FreeTypeFont,
    pad_x: float = 3.6,
    pad_y: float = 0.5,
) -> float:
    """Draw CONFIRMED, CLAIMED, or REPORTED verification status pill."""
    status = tag if tag in ("CLAIMED", "REPORTED") else "CONFIRMED"
    key = status.lower()
    return draw_pill(
        draw,
        x,
        y,
        status,
        font,
        PALETTE[f"{key}_bg"],
        PALETTE[f"{key}_fg"],
        pad_x=pad_x,
        pad_y=pad_y,
        outline=PALETTE[f"{key}_bd"],
    )


def split_source_tail(text: str) -> tuple[str, str]:
    """Split trailing ' (Source)' attribution from body copy when present."""
    if text.endswith(")") and " (" in text:
        idx = text.rfind(" (")
        return text[:idx], text[idx:]
    return text, ""


def draw_folio_bar(draw: ImageDraw.ImageDraw, fonts: FontPack, counts: SummaryCounts) -> None:
    """y=0..22 dark-navy folio bar with title and verified breadth counts."""
    draw_rect(draw, 0, 0, WIDTH, 22, fill=PALETTE["navy"])
    f_left = fonts.get("sans_bold", 10.5)
    f_right = fonts.get("sans_semi", 9.8)
    draw_text(draw, MARGIN_X, 4.5, "THE GLOBAL CHRONICLE · SATURDAY FRONT PAGE", f_left, PALETTE["gold"])
    right_txt = (
        f"{counts.total} VERIFIED STORIES · {counts.continents} CONTINENTS · "
        f"{counts.beats} BEATS · SATURDAY 28 NOVEMBER 2026"
    )
    rw = text_w(draw, right_txt, f_right)
    draw_text(draw, WIDTH - MARGIN_X - rw, 5.0, right_txt, f_right, "#F8FAFC")


def draw_masthead(draw: ImageDraw.ImageDraw, fonts: FontPack) -> None:
    """y=22..86 centered serif date masthead + 4-lead italic deck + classic double rule."""
    f_title = fonts.get("display", 37.0)
    title = "Saturday 28 November 2026"
    tw = text_w(draw, title, f_title)
    draw_text(draw, (WIDTH - tw) / 2, 19.5, title, f_title, PALETTE["navy"])

    f_deck = fonts.get("serif_italic", 10.8)
    deck = (
        "Russia claims 1,246 drones downed · Taiwan votes under jet patrol · "
        "Germany passes €556 billion budget · Afghan school blast kills 7+"
    )
    dw = text_w(draw, deck, f_deck)
    if dw > CONTENT_W:
        raise ValueError(f"Masthead deck overflow: {dw:.1f} > {CONTENT_W}")
    draw_text(draw, (WIDTH - dw) / 2, 67.2, deck, f_deck, PALETTE["crimson"])

    draw_line(draw, MARGIN_X, 83.5, WIDTH - MARGIN_X, 83.5, fill=PALETTE["navy"], width=1.6)
    draw_line(draw, MARGIN_X, 86.2, WIDTH - MARGIN_X, 86.2, fill=PALETTE["navy"], width=0.6)


def draw_utc_strip(draw: ImageDraw.ImageDraw, fonts: FontPack, story_regions: dict[int, str]) -> None:
    """y=90..136 enlarged connected DAY IN UTC chronology bar with story cross-references."""
    y0, y1 = 90, 136
    hdr_w = 104
    draw_rect(draw, MARGIN_X, y0, WIDTH - MARGIN_X, y1, fill=PALETTE["navy_mid"], outline="#2B4162", width=0.7)
    draw_rect(draw, MARGIN_X, y0, MARGIN_X + hdr_w, y1, fill=PALETTE["navy"])
    draw_line(draw, MARGIN_X + hdr_w, y0, MARGIN_X + hdr_w, y1, fill=PALETTE["gold"], width=0.8)

    f_hdr = fonts.get("sans_bold", 11.4)
    f_sub = fonts.get("sans_sc_bold", 8.2)
    draw_centered_text(draw, MARGIN_X + hdr_w / 2, y0 + 16.0, "DAY IN UTC", f_hdr, PALETTE["gold"])
    draw_centered_text(draw, MARGIN_X + hdr_w / 2, y0 + 31.5, "28 NOVEMBER", f_sub, "#CBD5E1")

    start_x = MARGIN_X + hdr_w + 10
    slot_w = (CONTENT_W - hdr_w - 16) / len(UTC_TIMELINE)
    rail_y = y0 + 21.5

    first_node_x = start_x + 6.0
    last_node_x = start_x + (len(UTC_TIMELINE) - 1) * slot_w + 6.0
    draw_line(draw, first_node_x, rail_y, last_node_x, rail_y, fill="#3B5980", width=1.4)

    f_t = fonts.get("sans_bold", 11.8)
    f_ref = fonts.get("sans_bold", 7.5)
    f_ev = fonts.get("sans_sc_med", 11.1)
    for idx, (ts, ev, snum) in enumerate(UTC_TIMELINE):
        sx = start_x + idx * slot_w
        if idx > 0:
            draw_line(draw, sx - 6, y0 + 5, sx - 6, y1 - 5, fill="#263B59", width=0.6)

        # Top row: timestamp + region-colored story cross-reference pill
        draw_segments_single_line(
            draw,
            sx + 2.0,
            y0 + 2.5,
            slot_w - 10,
            [(ts, f_t, PALETTE["gold_soft"])],
            f"utc_ts_{ts}",
        )
        pill_x = sx + 2.0 + text_w(draw, ts, f_t) + 5.0
        reg_col = REGION_META[story_regions[snum]].color
        pill_end = draw_pill(
            draw,
            pill_x,
            y0 + 4.0,
            f"#{snum:02d}",
            f_ref,
            reg_col,
            "#FFFFFF",
            pad_x=3.2,
            pad_y=0.4,
            radius=2.2,
        )
        if pill_end > sx + slot_w - 8:
            raise ValueError(f"UTC pill overflow in {ts} #{snum:02d}: {pill_end:.1f} > {sx + slot_w - 8:.1f}")

        # Timeline node on rail
        nx = sx + 6.0
        draw_ellipse(draw, nx - 5.0, rail_y - 5.0, nx + 5.0, rail_y + 5.0, fill=PALETTE["navy_mid"])
        draw_ellipse(draw, nx - 3.5, rail_y - 3.5, nx + 3.5, rail_y + 3.5, fill=PALETTE["gold"])
        draw_ellipse(draw, nx - 1.3, rail_y - 1.3, nx + 1.3, rail_y + 1.3, fill=PALETTE["navy"])

        # Bottom row: event description
        draw_segments_single_line(
            draw,
            sx + 2.0,
            y0 + 27.5,
            slot_w - 9,
            [(ev, f_ev, "#F8FAFC")],
            f"utc_ev_{ts}",
        )


def draw_hero_leads(img: Image.Image, fonts: FontPack) -> None:
    """y=141..376 Tier 1: 4 big illustrated hero lead cards."""
    y0, card_h = 141, 235
    card_w, gap = 243, 8
    f_num = fonts.get("sans_bold", 10.6)
    f_stat = fonts.get("sans_sc_bold", 9.1)
    f_kick = fonts.get("sans_bold", 9.2)
    f_beat = fonts.get("sans_sc_bold", 8.5)
    f_tag = fonts.get("sans_bold", 7.8)
    f_hl = fonts.get("serif_bold", 15.0)
    f_hl_fb = fonts.get("serif_bold", 14.6)
    f_body = fonts.get("sans_reg", 10.5)
    f_src = fonts.get("sans_sc_med", 9.7)
    f_why_lbl = fonts.get("sans_bold", 8.7)
    f_why_txt = fonts.get("sans_sc_med", 9.7)

    draw = ImageDraw.Draw(img)
    for idx, lead in enumerate(HERO_LEADS):
        x0 = MARGIN_X + idx * (card_w + gap)
        x1 = x0 + card_w
        y1 = y0 + card_h
        reg_col = REGION_META[lead.region].color

        draw_rect(draw, x0, y0, x1 - 1, y1 - 1, fill=PALETTE["card"], outline=PALETTE["rule"], width=0.7)
        draw_rect(draw, x0, y0, x1 - 1, y0 + 3, fill=reg_col)

        scene = render_hero_scene(lead, card_w - 2, 93, f_num, f_stat, scale=SCALE)
        img.paste(scene, (si(x0 + 1), si(y0 + 3)))
        draw = ImageDraw.Draw(img)

        pad_x = 9
        tx = x0 + pad_x
        tw_max = card_w - 2 * pad_x  # 225px

        # Kicker + status badge (CONFIRMED / CLAIMED / REPORTED) + beat right
        ky = y0 + 99.5
        draw_text(draw, tx, ky, lead.kicker, f_kick, reg_col)
        kx = tx + text_w(draw, lead.kicker, f_kick) + 5
        chip_end = draw_status_pill(draw, kx, ky - 0.4, lead.tag, f_tag, pad_x=3.6, pad_y=0.5)
        bw = text_w(draw, lead.beat, f_beat)
        if chip_end + 4 > x1 - pad_x - bw:
            raise ValueError(f"Hero kicker/status overlap in #{lead.num}: {chip_end:.1f} > {x1 - pad_x - bw:.1f}")
        draw_text(draw, x1 - pad_x - bw, ky + 0.5, lead.beat, f_beat, PALETTE["ink_muted"])

        # Headline (2 lines max; fallback cleanly to 14.6pt if 15.0pt wraps)
        try:
            draw_wrapped_segments(
                draw,
                tx,
                y0 + 112.5,
                tw_max,
                [(lead.headline, f_hl, PALETTE["ink"])],
                line_height=18.5,
                max_lines=2,
                label=f"hero_hl_{lead.num}",
            )
        except ValueError:
            draw_wrapped_segments(
                draw,
                tx,
                y0 + 112.5,
                tw_max,
                [(lead.headline, f_hl_fb, PALETTE["ink"])],
                line_height=18.2,
                max_lines=2,
                label=f"hero_hl_{lead.num}",
            )

        # Body + muted source attribution (3 lines max)
        body_main, body_src = split_source_tail(lead.body)
        body_segs: list[tuple[str, ImageFont.FreeTypeFont, str]] = [
            (body_main, f_body, PALETTE["ink_soft"]),
        ]
        if body_src:
            body_segs.append((body_src, f_src, PALETTE["ink_muted"]))
        draw_wrapped_segments(
            draw,
            tx,
            y0 + 153.5,
            tw_max,
            body_segs,
            line_height=12.8,
            max_lines=3,
            label=f"hero_body_{lead.num}",
        )

        # WHY IT MATTERS synthesis footer inside card with crimson left accent bar
        wy0 = y1 - 36.0
        draw_rect(draw, x0 + 1, wy0, x1 - 2, y1 - 2, fill=PALETTE["tint"])
        draw_rect(draw, x0 + 1, wy0, x0 + 3.5, y1 - 2, fill=PALETTE["crimson"])
        draw_line(draw, x0 + 1, wy0, x1 - 2, wy0, fill=PALETTE["rule_light"], width=0.7)
        draw_wrapped_segments(
            draw,
            tx + 1.5,
            wy0 + 4.5,
            tw_max - 2,
            [("WHY IT MATTERS: ", f_why_lbl, PALETTE["crimson"]), (lead.why, f_why_txt, PALETTE["ink"])],
            line_height=12.4,
            max_lines=2,
            label=f"hero_why_{lead.num}",
        )


def draw_kpi_band(draw: ImageDraw.ImageDraw, fonts: FontPack, story_regions: dict[int, str]) -> None:
    """y=380..418 Mid-page dark-navy KPI anchor ('KEY FIGURES / BY STORY #')."""
    y0, y1 = 380, 418
    hdr_w = 82
    draw_rect(draw, MARGIN_X, y0, WIDTH - MARGIN_X, y1, fill=PALETTE["navy"])
    draw_line(draw, MARGIN_X, y0, WIDTH - MARGIN_X, y0, fill=PALETTE["gold"], width=1.6)
    draw_line(draw, MARGIN_X, y1, WIDTH - MARGIN_X, y1, fill=PALETTE["gold"], width=1.6)
    draw_line(draw, MARGIN_X + hdr_w, y0, MARGIN_X + hdr_w, y1, fill=PALETTE["gold"], width=0.9)

    draw_centered_text(draw, MARGIN_X + hdr_w / 2, y0 + 13.5, "KEY FIGURES", fonts.get("sans_sc_bold", 9.6), PALETTE["gold"])
    draw_centered_text(draw, MARGIN_X + hdr_w / 2, y0 + 26.5, "BY STORY #", fonts.get("sans_sc_bold", 7.6), "#CBD5E1")

    kpi_x0 = MARGIN_X + hdr_w
    col_w = (CONTENT_W - hdr_w) / len(KPI_ITEMS)
    f_val = fonts.get("serif_bold", 15.2)
    f_lbl = fonts.get("sans_sc_med", 9.7)
    f_ref = fonts.get("sans_bold", 7.5)
    pill_pad_x = 3.2
    pill_gap = 5.0
    for idx, (val, lbl, snum) in enumerate(KPI_ITEMS):
        cx0 = kpi_x0 + idx * col_w
        if idx > 0:
            draw_line(draw, cx0, y0 + 5, cx0, y1 - 5, fill="#2B4162", width=0.8)
        vw = text_w(draw, val, f_val)
        lw = text_w(draw, lbl, f_lbl)
        ref_txt = f"#{snum:02d}"
        pill_w = text_w(draw, ref_txt, f_ref) + 2 * pill_pad_x
        top_w = vw + pill_gap + pill_w
        if top_w > col_w - 8:
            raise ValueError(f"KPI value+pill overflow in #{snum:02d}: {top_w:.1f} > {col_w - 8:.1f}")
        if lw > col_w - 6:
            raise ValueError(f"KPI label overflow: {lbl} ({lw:.1f} > {col_w - 6:.1f})")
        val_x = cx0 + (col_w - top_w) / 2
        pill_x = val_x + vw + pill_gap
        reg_col = REGION_META[story_regions[snum]].color
        draw_text(draw, val_x, y0 + 2.2, val, f_val, PALETTE["gold"])
        draw_pill(
            draw,
            pill_x,
            y0 + 7.6,
            ref_txt,
            f_ref,
            reg_col,
            "#FFFFFF",
            pad_x=pill_pad_x,
            pad_y=0.4,
            radius=2.2,
        )
        draw_text(draw, cx0 + (col_w - lw) / 2, y0 + 22.0, lbl, f_lbl, "#E2E8F0")


def draw_briefs_grid(img: Image.Image, fonts: FontPack) -> None:
    """y=422..612 Tier 2: 8 illustrated briefs in a 2x4 horizontal grid."""
    y_start = 422
    card_w, card_h = 243, 92
    h_gap, v_gap = 8, 6
    f_num = fonts.get("sans_bold", 9.2)
    f_stat = fonts.get("sans_sc_bold", 8.3)
    f_kick = fonts.get("sans_bold", 8.8)
    f_beat = fonts.get("sans_sc_bold", 8.1)
    f_hl = fonts.get("serif_bold", 11.6)
    f_hl_fb = fonts.get("serif_bold", 11.2)
    f_body = fonts.get("sans_sc_reg", 9.9)
    f_src = fonts.get("sans_sc_med", 9.3)
    f_btag = fonts.get("sans_bold", 7.3)

    draw = ImageDraw.Draw(img)
    for idx, brief in enumerate(ILLUSTRATED_BRIEFS):
        row = idx // 4
        col = idx % 4
        x0 = MARGIN_X + col * (card_w + h_gap)
        y0 = y_start + row * (card_h + v_gap)
        x1 = x0 + card_w
        y1 = y0 + card_h
        reg_col = REGION_META[brief.region].color

        draw_rect(draw, x0, y0, x1 - 1, y1 - 1, fill=PALETTE["card"], outline=PALETTE["rule"], width=0.7)
        draw_rect(draw, x0, y0, x0 + 3, y1 - 1, fill=reg_col)

        scene = render_brief_scene(brief, 82, 80, f_num, f_stat, scale=SCALE)
        img.paste(scene, (si(x0 + 7), si(y0 + 6)))
        draw = ImageDraw.Draw(img)

        tx = x0 + 95
        tw_max = card_w - 102
        draw_text(draw, tx, y0 + 3.5, brief.kicker, f_kick, reg_col)
        bw = text_w(draw, brief.beat, f_beat)
        draw_text(draw, x1 - 7 - bw, y0 + 4.0, brief.beat, f_beat, PALETTE["ink_muted"])

        try:
            draw_wrapped_segments(
                draw,
                tx,
                y0 + 14.5,
                tw_max,
                [(brief.headline, f_hl, PALETTE["ink"])],
                line_height=14.5,
                max_lines=2,
                label=f"brief_hl_{brief.num}",
            )
        except ValueError:
            draw_wrapped_segments(
                draw,
                tx,
                y0 + 14.5,
                tw_max,
                [(brief.headline, f_hl_fb, PALETTE["ink"])],
                line_height=14.2,
                max_lines=2,
                label=f"brief_hl_{brief.num}",
            )

        b_main, b_src = split_source_tail(brief.body)
        b_segs: list[tuple[str, ImageFont.FreeTypeFont, str]] = [
            (b_main, f_body, PALETTE["ink_soft"]),
        ]
        if b_src:
            b_segs.append((b_src, f_src, PALETTE["ink_muted"]))
        draw_wrapped_segments(
            draw,
            tx,
            y0 + 46.8,
            tw_max,
            b_segs,
            line_height=11.6,
            max_lines=2,
            label=f"brief_body_{brief.num}",
        )

        # Bottom trust row: status chip left
        chip_y = y0 + 75.0
        draw_status_pill(draw, tx, chip_y, brief.tag, f_btag, pad_x=3.4, pad_y=0.4)


def draw_markets_tape(draw: ImageDraw.ImageDraw, fonts: FontPack) -> None:
    """y=616..649 Weekend markets tape explicitly labeled Friday 27 November close · closed Saturday."""
    y0, y1 = 616, 649
    hdr_w = 172
    draw_rect(draw, MARGIN_X, y0, MARGIN_X + hdr_w, y1, fill=PALETTE["navy"])
    draw_rect(draw, MARGIN_X + hdr_w, y0, WIDTH - MARGIN_X, y1, fill=PALETTE["tint"], outline=PALETTE["rule"], width=0.7)

    f_mh = fonts.get("sans_sc_bold", 9.8)
    f_ms = fonts.get("sans_sc_bold", 9.3)
    draw_text(draw, MARGIN_X + 9, y0 + 2.8, "MARKETS · CLOSED SATURDAY", f_mh, PALETTE["gold"])
    draw_text(draw, MARGIN_X + 9, y0 + 17.8, "Friday 27 November close", f_ms, "#F8FAFC")

    f_name = fonts.get("sans_sc_bold", 10.5)
    f_val = fonts.get("sans_sc_reg", 10.5)
    f_chg = fonts.get("sans_sc_bold", 10.5)

    tape_x0 = MARGIN_X + hdr_w + 8
    slot_w = (CONTENT_W - hdr_w - 12) / 5
    draw_line(draw, MARGIN_X + hdr_w + 4, y0 + 16.5, WIDTH - MARGIN_X - 4, y0 + 16.5, fill=PALETTE["rule_light"], width=0.6)
    for c_idx in range(1, 5):
        vx = tape_x0 + c_idx * slot_w - 4
        draw_line(draw, vx, y0 + 3.5, vx, y1 - 3.5, fill=PALETTE["rule_light"], width=0.6)

    for r_idx, row_items in enumerate((MARKETS_ROW_1, MARKETS_ROW_2)):
        ry = y0 + 2.2 + r_idx * 15.3
        for c_idx, (name, val, chg, is_up) in enumerate(row_items):
            sx = tape_x0 + c_idx * slot_w
            col = PALETTE["up"] if is_up else PALETTE["down"]
            draw_segments_single_line(
                draw,
                sx,
                ry,
                slot_w - 4,
                [
                    (name + " ", f_name, PALETTE["ink"]),
                    (val + " ", f_val, PALETTE["ink_soft"]),
                    (chg, f_chg, col),
                ],
                f"mkt_{name}",
            )


def draw_wires_and_atlas(img: Image.Image, fonts: FontPack, counts: SummaryCounts) -> None:
    """y=653..934 Tier 3: 24 global wires + 12-beat index (left) and compact map + key (right)."""
    y0 = 653
    wire_x0 = MARGIN_X
    wire_w = 716
    map_x0 = wire_x0 + wire_w + 10  # 740
    map_w = WIDTH - MARGIN_X - map_x0  # 270

    draw = ImageDraw.Draw(img)
    f_sec = fonts.get("sans_bold", 10.5)
    f_sub = fonts.get("sans_sc_bold", 8.8)

    # Left section header
    draw_line(draw, wire_x0, y0, wire_x0 + wire_w, y0, fill=PALETTE["navy"], width=1.6)
    draw_text(draw, wire_x0, y0 + 3.5, f"ALSO ON SATURDAY — {counts.wires} MORE DISPATCHES", f_sec, PALETTE["navy"])
    r_note = "UNBADGED = CONFIRMED · SATURDAY 28 NOVEMBER 2026 (UTC)"
    rn_w = text_w(draw, r_note, f_sub)
    draw_text(draw, wire_x0 + wire_w - rn_w, y0 + 4.5, r_note, f_sub, PALETTE["ink_muted"])

    # Two balanced wire columns: #13-#24 (12 rows) and #25-#36 (12 rows)
    col_w = 353
    col_gap = 10
    row_h = 19.5
    wy_start = y0 + 21

    f_badge = fonts.get("sans_sc_bold", 8.5)
    f_place = fonts.get("sans_sc_bold", 9.5)
    f_copy = fonts.get("sans_sc_reg", 9.5)
    f_src = fonts.get("sans_sc_reg", 8.8)
    f_tag = fonts.get("sans_bold", 7.4)

    col1 = GLOBAL_WIRES[:12]
    col2 = GLOBAL_WIRES[12:]
    div_x = wire_x0 + col_w + col_gap / 2
    draw_line(draw, div_x, wy_start, div_x, wy_start + 12 * row_h - 4, fill=PALETTE["rule"], width=0.7)
    for col_idx, items in enumerate((col1, col2)):
        cx0 = wire_x0 + col_idx * (col_w + col_gap)
        for r_idx, item in enumerate(items):
            ry = wy_start + r_idx * row_h
            if r_idx > 0:
                draw_line(draw, cx0, ry - 1.5, cx0 + col_w, ry - 1.5, fill=PALETTE["rule_light"], width=0.6)
            reg_col = REGION_META[item.region].color
            draw_rrect(draw, cx0, ry + 1.5, cx0 + 18.5, ry + 15.5, radius=2.5, fill=reg_col)
            draw_centered_text(draw, cx0 + 9.25, ry + 8.5, str(item.num), f_badge, "#FFFFFF")

            tx = cx0 + 22
            segs: list[tuple[str, ImageFont.FreeTypeFont, str]] = [
                (item.place + ": ", f_place, PALETTE["ink"]),
            ]
            if item.tag == "REPORTED":
                draw_segments_single_line(draw, tx, ry + 1.8, col_w - 22, segs, f"wire_p_{item.num}")
                tx_after = tx + text_w(draw, item.place + ": ", f_place)
                pill_end = draw_pill(
                    draw,
                    tx_after,
                    ry + 2.1,
                    "REPORTED",
                    f_tag,
                    PALETTE["reported_bg"],
                    PALETTE["reported_fg"],
                    pad_x=3.2,
                    pad_y=0.3,
                    outline=PALETTE["reported_bd"],
                )
                rest_segs: list[tuple[str, ImageFont.FreeTypeFont, str]] = [
                    (" " + item.copy, f_copy, PALETTE["ink_soft"]),
                ]
                if item.src:
                    rest_segs.append((f" ({item.src})", f_src, PALETTE["ink_muted"]))
                draw_segments_single_line(
                    draw,
                    pill_end,
                    ry + 1.8,
                    cx0 + col_w - pill_end,
                    rest_segs,
                    f"wire_r_{item.num}",
                )
            else:
                segs.append((item.copy, f_copy, PALETTE["ink_soft"]))
                if item.src:
                    segs.append((f" ({item.src})", f_src, PALETTE["ink_muted"]))
                draw_segments_single_line(draw, tx, ry + 1.8, col_w - 22, segs, f"wire_{item.num}")

    # 12-Beat Index strip under wires (y=913..934)
    by0, by1 = 913, 934
    draw_rect(draw, wire_x0, by0, wire_x0 + wire_w, by1, fill=PALETTE["tint"], outline=PALETTE["rule"], width=0.7)
    f_b_lbl = fonts.get("sans_bold", 8.9)
    f_b_txt = fonts.get("sans_sc_reg", 8.8)
    f_b_cnt = fonts.get("sans_sc_bold", 8.9)
    beat_segs: list[tuple[str, ImageFont.FreeTypeFont, str]] = [
        (f"STORIES BY BEAT ({counts.beats}): ", f_b_lbl, PALETTE["navy"]),
    ]
    for b_idx, b in enumerate(CANONICAL_BEATS):
        if b_idx > 0:
            beat_segs.append((" · ", f_b_txt, PALETTE["ink_muted"]))
        beat_segs.append((f"{b} ", f_b_txt, PALETTE["ink_soft"]))
        beat_segs.append((f"{counts.by_beat[b]}", f_b_cnt, PALETTE["navy"]))
    draw_segments_single_line(
        draw,
        wire_x0 + 7,
        by0 + 4.3,
        wire_w - 14,
        beat_segs,
        "beat_index",
    )

    # Right column: Compact Natural Earth map + Regional Breadth Card
    draw_line(draw, map_x0, y0, map_x0 + map_w, y0, fill=PALETTE["navy"], width=1.6)
    draw_text(draw, map_x0, y0 + 3.5, "WHERE IT HAPPENED", f_sec, PALETTE["navy"])
    sub_m = f"pins 1–{counts.leads + counts.briefs} · dots {counts.leads + counts.briefs + 1}–{counts.total}"
    smw = text_w(draw, sub_m, f_sub)
    draw_text(draw, map_x0 + map_w - smw, y0 + 4.5, sub_m, f_sub, PALETTE["ink_muted"])

    map_box = (map_x0, 673, map_x0 + map_w, 818)  # 270 x 145 px
    render_world_map(img, map_box, fonts.get("sans_sc_bold", 8.8), scale=SCALE)
    draw = ImageDraw.Draw(img)

    # Region Legend & Verification Card (y=822..934, 112px tall) — sole verification summary
    ky0, ky1 = 822, 934
    draw_rect(draw, map_x0, ky0, map_x0 + map_w, ky1, fill=PALETTE["tint"], outline=PALETTE["rule"], width=0.7)
    f_kh = fonts.get("sans_bold", 9.0)
    f_kl = fonts.get("sans_sc_med", 9.5)
    f_ktot = fonts.get("sans_sc_bold", 9.2)
    f_kb = fonts.get("sans_sc_bold", 9.3)
    draw_text(draw, map_x0 + 8, ky0 + 3.5, f"REGIONAL BREADTH ({counts.continents} CONTINENTS · COLOR KEY)", f_kh, PALETTE["navy"])

    # Proportional 7-region segmented color bar (ky0+16.5..20.5)
    bar_x0 = float(map_x0 + 8)
    bar_w = float(map_w - 16)
    bar_y0, bar_y1 = ky0 + 16.5, ky0 + 20.5
    reg_list = list(REGION_META.keys())
    cx_bar = bar_x0
    for r_idx, reg in enumerate(reg_list):
        seg_w = bar_w * (counts.by_region[reg] / counts.total)
        nx_bar = bar_x0 + bar_w if r_idx == len(reg_list) - 1 else cx_bar + seg_w
        draw_rect(draw, cx_bar, bar_y0, nx_bar, bar_y1, fill=REGION_META[reg].color)
        if r_idx > 0:
            draw_line(draw, cx_bar, bar_y0, cx_bar, bar_y1, fill=PALETTE["tint"], width=0.6)
        cx_bar = nx_bar

    for idx, reg in enumerate(reg_list):
        col_i = idx % 2
        row_i = idx // 2
        rx = map_x0 + 8 + col_i * 130
        ry = ky0 + 23.5 + row_i * 12.8
        draw_rrect(draw, rx, ry + 2.2, rx + 8.2, ry + 10.4, radius=1.5, fill=REGION_META[reg].color)
        draw_text(draw, rx + 11.5, ry, f"{reg.title()} ({counts.by_region[reg]})", f_kl, PALETTE["ink"])

    # 8th grid cell: total story count aligned with right column
    draw_text(draw, map_x0 + 8 + 130, ky0 + 23.5 + 3 * 12.8, f"Total: {counts.total} stories", f_ktot, PALETTE["ink_muted"])

    draw_line(draw, map_x0 + 8, ky0 + 75.5, map_x0 + map_w - 8, ky0 + 75.5, fill=PALETTE["rule"], width=0.7)
    tier_line = f"{counts.leads} Hero Leads · {counts.briefs} Briefs · {counts.wires} Wires = {counts.total}"
    draw_text(draw, map_x0 + 8, ky0 + 78.5, tier_line, f_kb, PALETTE["navy"])

    claimed_str = ", ".join(f"#{n:02d}" for n in counts.claimed_nums)
    reported_str = ", ".join(f"#{n:02d}" for n in counts.reported_nums)
    pill_specs = [
        (f"{counts.confirmed} CONFIRMED", "confirmed"),
        (f"{len(counts.claimed_nums)} CLAIMED ({claimed_str})", "claimed"),
        (f"{len(counts.reported_nums)} REPORTED ({reported_str})", "reported"),
    ]
    vp_x0 = float(map_x0 + 8)
    vp_max_x = float(map_x0 + map_w - 8)
    vp_y = ky0 + 92.5
    chosen_vp = None
    for font_sz, px_pad, p_gap in ((7.6, 3.0, 3.5), (7.3, 2.6, 3.0)):
        f_vp = fonts.get("sans_sc_bold", font_sz)
        total_vp_w = sum(text_w(draw, lbl, f_vp) + 2 * px_pad for lbl, _ in pill_specs) + (len(pill_specs) - 1) * p_gap
        if vp_x0 + total_vp_w <= vp_max_x:
            chosen_vp = (f_vp, px_pad, p_gap)
            break
    if chosen_vp is None:
        raise ValueError(f"Regional verification pills overflow {vp_max_x - vp_x0:.1f}px")
    f_vp, px_pad, p_gap = chosen_vp
    vx = vp_x0
    for p_idx, (lbl, key) in enumerate(pill_specs):
        if p_idx > 0:
            vx += p_gap
        vx = draw_pill(
            draw,
            vx,
            vp_y,
            lbl,
            f_vp,
            PALETTE[f"{key}_bg"],
            PALETTE[f"{key}_fg"],
            pad_x=px_pad,
            pad_y=0.6,
            outline=PALETTE[f"{key}_bd"],
        )


def draw_date_check_and_footer(draw: ImageDraw.ImageDraw, fonts: FontPack, counts: SummaryCounts) -> None:
    """y=939..974 Date Check box + y=978..1016 merged HOW TO READ THIS PAGE reader guide."""
    dy0, dy1 = 939, 974
    draw_rect(draw, MARGIN_X, dy0, WIDTH - MARGIN_X, dy1, fill=PALETTE["crimson_bg"], outline=PALETTE["crimson"], width=0.8)
    draw_rect(draw, MARGIN_X, dy0, MARGIN_X + 84, dy1, fill=PALETTE["crimson"])

    f_dc = fonts.get("sans_bold", 10.0)
    draw_centered_text(draw, MARGIN_X + 42, dy0 + 11.5, "DATE", f_dc, "#FFFFFF")
    draw_centered_text(draw, MARGIN_X + 42, dy0 + 23.5, "CHECK", f_dc, "#FFFFFF")

    f_b = fonts.get("sans_sc_bold", 10.4)
    f_t = fonts.get("sans_sc_reg", 10.4)
    tx = MARGIN_X + 92
    max_w = WIDTH - MARGIN_X - tx - 6
    draw_segments_single_line(
        draw,
        tx,
        dy0 + 3.0,
        max_w,
        [
            (f"All {counts.total} stories occurred or were reported Saturday 28 November 2026 (UTC). ", f_b, PALETTE["ink"]),
            ("Gaza MSF was late Friday; Bithumb's October hack widened Saturday.", f_t, PALETTE["ink_soft"]),
        ],
        "date_check_1",
    )
    draw_segments_single_line(
        draw,
        tx,
        dy0 + 18.2,
        max_w,
        [
            ("Excluded (other days): ", f_b, PALETTE["crimson"]),
            ("Thanksgiving Day (Thursday 26 November), Friday live markets (shown closed), Spain vote (Sunday 29 November).", f_t, PALETTE["ink_soft"]),
        ],
        "date_check_2",
    )

    # Merged Reader Guide Footer (y=978..1016)
    gy0, gy1 = 978, 1016
    draw_rect(draw, MARGIN_X, gy0, WIDTH - MARGIN_X, gy1, fill=PALETTE["tint"], outline=PALETTE["navy"], width=0.8)
    draw_rect(draw, MARGIN_X, gy0, MARGIN_X + 84, gy1, fill=PALETTE["navy"])

    f_gh = fonts.get("sans_sc_bold", 9.2)
    draw_centered_text(draw, MARGIN_X + 42, gy0 + 12.5, "HOW TO READ", f_gh, PALETTE["gold"])
    draw_centered_text(draw, MARGIN_X + 42, gy0 + 25.5, "THIS PAGE", f_gh, "#F8FAFC")

    gx = MARGIN_X + 91
    g_max_w = WIDTH - MARGIN_X - gx - 6
    f_gt = fonts.get("sans_c_reg", 8.9)
    f_tag = fonts.get("sans_bold", 7.1)

    line1 = (
        "#01 to #36 are the story numbers, ordered from most important to least important. "
        "Map pins 1\u201312 and dots 13\u201336 match the same story numbers; "
        "timeline pills and Key Figures (#NN) point to the story they describe; "
        "times are when events happened (UTC)."
    )
    draw_segments_single_line(
        draw,
        gx,
        gy0 + 4.0,
        g_max_w,
        [(line1, f_gt, PALETTE["ink"])],
        "reader_guide_1",
    )

    ly2 = gy0 + 20.5
    py2 = gy0 + 19.8
    cx = float(gx)
    cx = draw_status_pill(draw, cx, py2, None, f_tag, pad_x=2.6, pad_y=0.9)
    t_ver = " = verified; "
    draw_text(draw, cx, ly2, t_ver, f_gt, PALETTE["ink_soft"])
    cx += text_w(draw, t_ver, f_gt)

    cx = draw_status_pill(draw, cx, py2, "CLAIMED", f_tag, pad_x=2.6, pad_y=0.9)
    t_clm = " = one-sided unverified claim; "
    draw_text(draw, cx, ly2, t_clm, f_gt, PALETTE["ink_soft"])
    cx += text_w(draw, t_clm, f_gt)

    cx = draw_status_pill(draw, cx, py2, "REPORTED", f_tag, pad_x=2.6, pad_y=0.9)
    t_rep = " = single-source report; stories without a badge are confirmed \u2014 badges appear only on leads and briefs to avoid clutter."
    draw_text(draw, cx, ly2, t_rep, f_gt, PALETTE["ink_soft"])
    cx += text_w(draw, t_rep, f_gt)

    r_foot = "Original vector scenes (no photos) \u00b7 Map: Natural Earth"
    rfw = text_w(draw, r_foot, f_gt)
    right_x = WIDTH - MARGIN_X - 6 - rfw
    if cx + 8 > right_x:
        raise ValueError(f"Reader guide line 2 overlap: left={cx:.1f} > right={right_x:.1f}")
    draw_text(draw, right_x, ly2, r_foot, f_gt, PALETTE["ink_muted"])


def build_image(out_path: str) -> None:
    """Validate dataset, render at 3x (3072x3072), downscale with LANCZOS to 1024x1024."""
    counts = validate_dataset()
    fonts = FontPack(scale=SCALE)
    img = Image.new("RGB", (WIDTH * SCALE, HEIGHT * SCALE), PALETTE["paper"])
    draw = ImageDraw.Draw(img)

    story_regions = {item.num: item.region for item in [*HERO_LEADS, *ILLUSTRATED_BRIEFS, *GLOBAL_WIRES]}

    draw_folio_bar(draw, fonts, counts)
    draw_masthead(draw, fonts)
    draw_utc_strip(draw, fonts, story_regions)
    draw_hero_leads(img, fonts)
    draw = ImageDraw.Draw(img)
    draw_kpi_band(draw, fonts, story_regions)
    draw_briefs_grid(img, fonts)
    draw = ImageDraw.Draw(img)
    draw_markets_tape(draw, fonts)
    draw_wires_and_atlas(img, fonts, counts)
    draw = ImageDraw.Draw(img)
    draw_date_check_and_footer(draw, fonts, counts)

    final_img = img.resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS)
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    final_img.save(out_path, format="PNG", optimize=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Build 1024x1024 Saturday 28 November 2026 news image.")
    parser.add_argument("--out", default=DEFAULT_OUT, help="Output PNG path")
    args = parser.parse_args()
    build_image(args.out)


if __name__ == "__main__":
    main()
