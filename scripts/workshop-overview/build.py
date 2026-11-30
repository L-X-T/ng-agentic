#!/usr/bin/env python3
"""Builds the workshop overview sketch: the eight chapters as a stack and the loop that uses it.

Usage, from anywhere:

  python3 scripts/workshop-overview/build.py

Writes AE-workshop-overview.png into the repository root, rendered with headless Chrome.
Geometry is computed, not eyeballed.
"""
import subprocess
import tempfile
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGET = HERE.parent.parent / 'AE-workshop-overview.png'
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

W, H = 1956, 700
INK, DIM, BG, FILL = '#ececec', '#a8a8a8', '#121212', '#1c1c1c'
TOP, BOTTOM = 112, 620  # both columns share these edges

stack = [  # bottom layer first
    ('1. Model', 'one model per role: plan · implement · review'),
    ('2. Harness', 'instruction file · MCP servers · permissions'),
    ('3. Orchestrator app', 'one thread, one worktree'),
    ('4. Verification layer', 'eight layers, machines first'),
    ('5. Instructions and skills', 'the repo is the prompt'),
]

parts: list[str] = []


def text(x: float, y: float, value: str, size: int = 30, color: str = INK, anchor: str = 'middle') -> None:
    parts.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}">{escape(value)}</text>')


def box(x: float, y: float, w: float, h: float, fill: str = 'none', radius: int = 18) -> None:
    parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{INK}" stroke-width="2.5"/>')


def arrow(x1: float, y1: float, x2: float, y2: float) -> None:
    parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="2.5" marker-end="url(#head)"/>')


def card(x: float, y: float, w: float, h: float, title: str, *lines: str, size: int = 30) -> None:
    """A box with a title and dim lines below it, centred as one block."""
    box(x, y, w, h, FILL)
    block = size + len(lines) * 28
    line_y = y + (h - block) / 2 + size * 0.82
    text(x + w / 2, line_y, title, size)
    for index, line in enumerate(lines):
        text(x + w / 2, line_y + 31 + index * 28, line, 21, DIM)


# Left: the stack, chapter 1 at the bottom.
SX, SW, GAP = 44, 760, 14
LAYER = (BOTTOM - TOP - GAP * (len(stack) - 1)) / len(stack)
text(SX + SW / 2, 68, 'the stack – chapters 1 to 5', 26, DIM)
for index, (title, line) in enumerate(stack):
    card(SX, BOTTOM - LAYER - index * (LAYER + GAP), SW, LAYER, title, line)

# Right: the loop, and where it is used.
RX, RW = 1000, 912
text(RX + RW / 2, 68, 'in practice – chapters 6 to 8', 26, DIM)

LOOP_H, EIGHT_H = 312, 126
box(RX, TOP, RW, LOOP_H)
text(RX + RW / 2, TOP + 46, '6. Prompt and review', 30)
text(RX + RW / 2, TOP + 78, 'the two bookends of every agentic loop', 21, DIM)

INNER_Y, INNER_H, PAD, LINK = TOP + 108, 172, 30, 62
BOOKEND = 200
MIDDLE = RW - 2 * PAD - 2 * BOOKEND - 2 * LINK
prompt_x = RX + PAD
middle_x = prompt_x + BOOKEND + LINK
review_x = middle_x + MIDDLE + LINK
card(prompt_x, INNER_Y, BOOKEND, INNER_H, 'prompt', 'the work order', size=28)
card(middle_x, INNER_Y, MIDDLE, INNER_H, '7. Workflows', 'human in the loop', 'or autonomous')
card(review_x, INNER_Y, BOOKEND, INNER_H, 'review', 'you decide', size=28)
mid_y = INNER_Y + INNER_H / 2
arrow(prompt_x + BOOKEND + 8, mid_y, middle_x - 12, mid_y)
arrow(middle_x + MIDDLE + 8, mid_y, review_x - 12, mid_y)

EIGHT_Y = BOTTOM - EIGHT_H
arrow(RX + RW / 2, TOP + LOOP_H + 8, RX + RW / 2, EIGHT_Y - 12)
card(RX, EIGHT_Y, RW, EIGHT_H, '8. Refactoring and adoption', 'legacy Angular in seven steps · your team · your budget')

# The stack feeds the loop.
link_y = TOP + LOOP_H / 2
arrow(SX + SW + 14, link_y, RX - 16, link_y)
text((SX + SW + RX) / 2, link_y - 18, 'put it to work', 21, DIM)

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"
  font-family="'Chalkboard SE', 'Comic Sans MS', sans-serif">
<defs><marker id="head" viewBox="0 0 14 14" refX="12" refY="7" markerWidth="11" markerHeight="11" orient="auto">
<path d="M1 1 L12 7 L1 13" fill="none" stroke="{INK}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></marker></defs>
<rect width="{W}" height="{H}" fill="{BG}"/>
{chr(10).join(parts)}
</svg>'''
page_html = f'<!doctype html><meta charset="utf-8"><style>html,body{{margin:0;background:{BG}}}svg{{display:block}}</style>{svg}'

if not Path(CHROME).exists():
    raise SystemExit(f'Chrome not found at {CHROME}')
with tempfile.TemporaryDirectory() as tmp:
    page = Path(tmp) / 'overview.html'
    page.write_text(page_html, encoding='utf-8')
    subprocess.run(
        [CHROME, '--headless=new', '--disable-gpu', '--no-first-run', f'--user-data-dir={tmp}/chrome', '--hide-scrollbars',
         '--force-device-scale-factor=1', f'--window-size={W},{H}', f'--screenshot={TARGET}', page.as_uri()],
        check=True, capture_output=True,
    )
print(TARGET)
