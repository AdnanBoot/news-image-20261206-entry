#!/usr/bin/env python3
"""Deterministic 1024x1024 broadsheet PNG renderer for Sunday, 6 December 2026."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

CANVAS_SIZE = 1024
MARGIN_X = 26
INNER_WIDTH = CANVAS_SIZE - 2 * MARGIN_X
FONT_ROOT = Path("/usr/share/fonts/truetype/dejavu")

PALETTE = {
    "ivory": "#F7F2E7",
    "paper": "#FCF9F2",
    "strip": "#EDE5D2",
    "ink": "#132238",
    "body": "#1D2C40",
    "muted": "#536073",
    "rule": "#C4B99E",
    "lead": "#7D1E28",
    "teal": "#0D5C63",
}


@dataclass(frozen=True)
class StoryCard:
    kicker: str
    headline: str
    summary: str
    accent: str = PALETTE["ink"]
    is_lead: bool = False


STATS = (
    ("1961", "Last US military execution"),
    ("26", "Killed in Fujian tunnel (state media)"),
    ("600,000+", "Russian troops killed (UK spy chief)"),
    ("< $41,000", "Bitcoin after 1-month 50% drop"),
)

LEAD_STORY = StoryCard(
    kicker="USA • FORT HOOD",
    headline="Former Maj. Nidal Hasan executed by firing squad at Fort Hood",
    summary=(
        "Former US Army Maj. Nidal Malik Hasan was executed by firing squad on "
        "Saturday, 5 December 2026, at Fort Hood, Texas — the base where he shot "
        "dead 13 people in 2009. It was the first execution carried out by the US "
        "military after a court-martial conviction since 1961; President Trump "
        "approved the execution in October 2026."
    ),
    accent=PALETTE["lead"],
    is_lead=True,
)

HORMUZ_STORY = StoryCard(
    kicker="MIDDLE EAST • HORMUZ",
    headline="F-16 down near Hormuz; pilot rescued",
    summary=(
        "A US Air Force F-16 went down near the Strait of Hormuz on Friday, 5 Dec; "
        "the pilot was rescued by an unmanned boat, US officials said. Trump "
        "defended the Iran war, a Saudi-led coalition responded to Houthi threats "
        "against Riyadh, and the UN chief said Hormuz could reopen if US respects "
        "Iran's nuclear rights."
    ),
    accent=PALETTE["teal"],
)

CHINA_STORY = StoryCard(
    kicker="CHINA • FUJIAN",
    headline="Expressway tunnel fire kills 26, state media reports",
    summary=(
        "A heavy semi-trailer truck caught fire inside the Jikeng tunnel on the "
        "Shenyang–Haikou expressway in Fujian province around 23:50 local time on "
        "Friday, 5 December. Twenty-six people were killed in the blaze, Chinese "
        "state media reported."
    ),
    accent=PALETTE["lead"],
)

PAKISTAN_STORY = StoryCard(
    kicker="PAKISTAN • BALOCHISTAN",
    headline="Eight killed in mine attack; hostages seized, officials say",
    summary=(
        "Militants attacked the Barrick gold mine project in Balochistan, killing "
        "eight people including Australian and South African nationals and seizing "
        "foreign hostages. The gunmen were later killed in security operations, "
        "Pakistani officials said."
    ),
    accent=PALETTE["teal"],
)

UKRAINE_STORY = StoryCard(
    kicker="UKRAINE • INTELLIGENCE",
    headline="600,000+ Russian troops killed, UK spy chief says",
    summary=(
        "The head of Britain's intelligence service said more than 600,000 Russian "
        "troops have been killed in the war in Ukraine."
    ),
    accent=PALETTE["ink"],
)

POLITICS_SAROV_STORY = StoryCard(
    kicker="WASHINGTON & SAROV",
    headline="Waltz picked for press role; Sarov fire kills 5",
    summary=(
        "Trump named UN Ambassador Mike Waltz White House press secretary from "
        "1 Jan 2027. Separately, a 4 Dec fire at Russia's Sarov nuclear centre "
        "killed five employees, officials said."
    ),
    accent=PALETTE["ink"],
)

MARKETS_STORY = StoryCard(
    kicker="MARKETS • CRYPTO & TECH",
    headline="Bitcoin below $41,000; Nvidia's brutal week",
    summary=(
        "Bitcoin fell below $41,000, cut in half in one month on AI encryption "
        "fears, while Nvidia suffered a brutal week amid the Huang crisis."
    ),
    accent=PALETTE["lead"],
)

FOOTER_BRIEFS_LEFT = (
    "• India: PM Modi attends 61st DGP/IGP conference at IISER Tirupati.",
    "• Heritage: Henna recognised by UNESCO (India's 17th intangible listing).",
    "• Chess: D. Gukesh draws Game 8 vs Javokhir Sindarov at Worlds.",
)

FOOTER_BRIEFS_RIGHT = (
    "• Cricket: KL Rahul named India's ODI vice-captain for Sri Lanka.",
    "• Football: Chelsea beat Liverpool 3-0 as Moises Caicedo shines.",
    "• Asia: Indonesia pitches $194B pipeline at Bali's New Asia Forum.",
)


def load_font(filename: str, size: int) -> ImageFont.FreeTypeFont:
    """Load a DejaVu TrueType font at the requested pixel size."""
    return ImageFont.truetype(str(FONT_ROOT / filename), size)


def wrap_lines(
    draw: ImageDraw.ImageDraw,
    text: str,
    font: ImageFont.FreeTypeFont,
    max_width: int,
) -> list[str]:
    """Greedily wrap text into lines that fit within max_width pixels."""
    lines: list[str] = []
    current = ""
    for word in text.split():
        candidate = word if not current else f"{current} {word}"
        if draw.textlength(candidate, font=font) <= max_width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_story_panel(
    draw: ImageDraw.ImageDraw,
    box: tuple[int, int, int, int],
    story: StoryCard,
    fonts: dict[str, ImageFont.FreeTypeFont],
) -> None:
    """Render a bordered broadsheet story card within box=(x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=PALETTE["paper"], outline=PALETTE["rule"], width=1)
    bar_h = 5 if story.is_lead else 4
    draw.rectangle((x0, y0, x1, y0 + bar_h), fill=story.accent)

    pad_x = 14
    text_w = (x1 - x0) - 2 * pad_x
    cur_y = y0 + bar_h + 10

    kicker_font = fonts["kicker"]
    draw.text((x0 + pad_x, cur_y), story.kicker, font=kicker_font, fill=story.accent)
    cur_y += 18

    head_font = fonts["lead_head"] if story.is_lead else fonts["card_head"]
    head_step = 26 if story.is_lead else 21
    for line in wrap_lines(draw, story.headline, head_font, text_w):
        draw.text((x0 + pad_x, cur_y), line, font=head_font, fill=PALETTE["ink"])
        cur_y += head_step

    cur_y += 5
    draw.line((x0 + pad_x, cur_y, x1 - pad_x, cur_y), fill=PALETTE["rule"], width=1)
    cur_y += 8

    body_font = fonts["lead_body"] if story.is_lead else fonts["card_body"]
    body_step = 19 if story.is_lead else 17
    for line in wrap_lines(draw, story.summary, body_font, text_w):
        if cur_y + body_step > y1 - 8:
            break
        draw.text((x0 + pad_x, cur_y), line, font=body_font, fill=PALETTE["body"])
        cur_y += body_step


def render_broadsheet(output_path: Path) -> None:
    """Render the full 1024x1024 World News broadsheet to output_path."""
    img = Image.new("RGB", (CANVAS_SIZE, CANVAS_SIZE), PALETTE["ivory"])
    draw = ImageDraw.Draw(img)

    fonts = {
        "masthead": load_font("DejaVuSerif-Bold.ttf", 27),
        "dateline": load_font("DejaVuSans-Bold.ttf", 13),
        "stat_num": load_font("DejaVuSerif-Bold.ttf", 20),
        "stat_lbl": load_font("DejaVuSans.ttf", 11),
        "kicker": load_font("DejaVuSans-Bold.ttf", 11),
        "lead_head": load_font("DejaVuSerif-Bold.ttf", 21),
        "card_head": load_font("DejaVuSerif-Bold.ttf", 16),
        "lead_body": load_font("DejaVuSans.ttf", 14),
        "card_body": load_font("DejaVuSans.ttf", 13),
        "brief_head": load_font("DejaVuSans-Bold.ttf", 12),
        "brief_body": load_font("DejaVuSans.ttf", 12),
    }

    x0 = MARGIN_X
    x1 = CANVAS_SIZE - MARGIN_X
    y = 20

    # Masthead double rule and title
    draw.line((x0, y, x1, y), fill=PALETTE["ink"], width=3)
    y += 10
    title = "WORLD NEWS — SUNDAY, 6 DECEMBER 2026"
    tw = draw.textlength(title, font=fonts["masthead"])
    draw.text(((CANVAS_SIZE - tw) / 2, y), title, font=fonts["masthead"], fill=PALETTE["ink"])
    y += 38

    # Prominent dateline bar
    draw.rectangle((x0, y, x1, y + 26), fill=PALETTE["ink"])
    left_date = "Sunday, 6 December 2026"
    right_tag = "INTERNATIONAL BROADSHEET DIGEST  •  VERIFIED WIRE REPORTING"
    draw.text((x0 + 12, y + 5), left_date, font=fonts["dateline"], fill=PALETTE["ivory"])
    rw = draw.textlength(right_tag, font=fonts["stat_lbl"])
    draw.text((x1 - 12 - rw, y + 6), right_tag, font=fonts["stat_lbl"], fill=PALETTE["ivory"])
    y += 34

    # 4-cell key figures strip
    strip_h = 54
    draw.rectangle((x0, y, x1, y + strip_h), fill=PALETTE["strip"], outline=PALETTE["rule"], width=1)
    cell_w = INNER_WIDTH / len(STATS)
    for idx, (num, label) in enumerate(STATS):
        cx0 = int(x0 + idx * cell_w)
        cx1 = int(x0 + (idx + 1) * cell_w)
        if idx > 0:
            draw.line((cx0, y + 8, cx0, y + strip_h - 8), fill=PALETTE["rule"], width=1)
        nw = draw.textlength(num, font=fonts["stat_num"])
        lw = draw.textlength(label, font=fonts["stat_lbl"])
        draw.text((cx0 + (cx1 - cx0 - nw) / 2, y + 7), num, font=fonts["stat_num"], fill=PALETTE["lead"])
        draw.text((cx0 + (cx1 - cx0 - lw) / 2, y + 33), label, font=fonts["stat_lbl"], fill=PALETTE["body"])
    y += strip_h + 14

    gap = 14

    # Row 1: Lead (61%) + Hormuz (39%)
    row1_h = 244
    lead_w = 590
    draw_story_panel(draw, (x0, y, x0 + lead_w, y + row1_h), LEAD_STORY, fonts)
    draw_story_panel(draw, (x0 + lead_w + gap, y, x1, y + row1_h), HORMUZ_STORY, fonts)
    y += row1_h + gap

    # Row 2: China Tunnel + Pakistan Mine (2 equal columns)
    row2_h = 186
    half_w = (INNER_WIDTH - gap) // 2
    draw_story_panel(draw, (x0, y, x0 + half_w, y + row2_h), CHINA_STORY, fonts)
    draw_story_panel(draw, (x0 + half_w + gap, y, x1, y + row2_h), PAKISTAN_STORY, fonts)
    y += row2_h + gap

    # Row 3: Ukraine + Politics/Sarov + Markets (3 equal columns)
    row3_h = 198
    third_w = (INNER_WIDTH - 2 * gap) // 3
    c1_x1 = x0 + third_w
    c2_x0 = c1_x1 + gap
    c2_x1 = c2_x0 + third_w
    c3_x0 = c2_x1 + gap
    draw_story_panel(draw, (x0, y, c1_x1, y + row3_h), UKRAINE_STORY, fonts)
    draw_story_panel(draw, (c2_x0, y, c2_x1, y + row3_h), POLITICS_SAROV_STORY, fonts)
    draw_story_panel(draw, (c3_x0, y, x1, y + row3_h), MARKETS_STORY, fonts)
    y += row3_h + gap

    # Footer briefs
    footer_y1 = CANVAS_SIZE - 20
    draw.rectangle((x0, y, x1, footer_y1), fill=PALETTE["strip"], outline=PALETTE["rule"], width=1)
    draw.text((x0 + 12, y + 8), "WORLD, INDIA & SPORT BRIEFS", font=fonts["brief_head"], fill=PALETTE["ink"])
    src_note = "SOURCES: REUTERS, SIMPLELIFE, JABULANI, WH NEWS, MASSIVE.NEWS, DAILY JAGRAN"
    sw = draw.textlength(src_note, font=fonts["stat_lbl"])
    draw.text((x1 - 12 - sw, y + 9), src_note, font=fonts["stat_lbl"], fill=PALETTE["muted"])
    draw.line((x0 + 12, y + 27, x1 - 12, y + 27), fill=PALETTE["rule"], width=1)

    col_mid = x0 + INNER_WIDTH // 2
    for idx, line in enumerate(FOOTER_BRIEFS_LEFT):
        draw.text((x0 + 12, y + 34 + idx * 20), line, font=fonts["brief_body"], fill=PALETTE["body"])
    for idx, line in enumerate(FOOTER_BRIEFS_RIGHT):
        draw.text((col_mid + 8, y + 34 + idx * 20), line, font=fonts["brief_body"], fill=PALETTE["body"])

    img.save(output_path, format="PNG", optimize=True)


def main() -> int:
    out_file = Path(__file__).resolve().parent / "entry.png"
    render_broadsheet(out_file)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
