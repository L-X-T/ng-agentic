#!/usr/bin/env python3
r"""Builds the three figures of the verification layer: "Layers", "Rule to check" and "Feedback loop".

Usage, from anywhere:

  python3 scripts/verification-layer/build.py

Writes next to this script:

  verification-layer.html               the tabbed, theme-aware page with hover tracing
  verification-layer-layers.png         the figures to share, rendered with headless Chrome at 2x
  verification-layer-rule-to-check.png
  verification-layer-feedback-loop.png

The content is an example: the verification layers of a typical TypeScript project, described without
project-specific counts. Geometry is computed, not eyeballed.
"""
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

guides = [
    ('Formatting', 'Prettier on save, LF, UTF-8'),
    ('Markdown', 'one H1, fenced code, tables'),
    ('Security', 'no unsanitized HTML sinks'),
    ('TypeScript', 'strict types, no any, naming'),
    ('HTML templates', 'semantic HTML, attribute order'),
    ('Accessibility', 'WCAG 2.2 AA, keyboard, ARIA'),
    ('CSS', 'design tokens, BEM, flat selectors'),
    ('Testing', 'e2e in a browser, Vitest for logic'),
    ('Git', 'issue id, commit types, PRs'),
    ('Dev process', 'plan, verify, review'),
    ('npm packages', 'licence, audit, necessity'),
    ('Communication', 'decisions, blockers, handoffs'),
]
GX, GW, GH, STEP, Y0 = 204, 196, 40, 62, 30
gy = lambda i: Y0 + i * STEP
BOTTOM = gy(11) + GH

tools = [  # name, meta, height, kind (nc check, na agents, nh people), lines
    ('Prettier', 'every file type', 76, 'nc', [('c', 'printWidth 120 · singleQuote'), ('c', 'trailingComma es5'), ('m', 'writes on commit, checks in CI')]),
    ('ESLint', 'TypeScript + markup', 110, 'nc', [('c', 'no-explicit-any · eqeqeq'), ('c', 'no-floating-promises'), ('c', 'no-restricted-syntax: innerHTML'), ('c', 'alt-text · aria-props'), ('m', 'own rules for project conventions')]),
    ('Build', 'type-check + bundle', 82, 'nc', [('c', 'strict · noUncheckedIndexedAccess'), ('c', 'noImplicitReturns'), ('m', 'tsc --noEmit, then the bundler')]),
    ('Stylelint', 'CSS preset + own rules', 90, 'nc', [('c', 'color-no-hex · design tokens'), ('c', 'selector-class-pattern (BEM)'), ('c', 'max-nesting-depth · no !important'), ('m', 'runs with lint on every package')]),
    ('Unit tests', 'Vitest', 78, 'nc', [('m', 'pure logic: parsers, mappers, validators'), ('m', 'empty values, boundaries, time zones'), ('m', 'no browser, no rendered UI')]),
    ('Playwright or Cypress', 'real browser', 98, 'nc', [('m', 'keyboard, focus and ARIA state'), ('m', 'theme colours by role'), ('m', 'the main user flows, end to end'), ('m', 'Chromium and Firefox per release')]),
    ('Review council', '3 models', 64, 'na', [('m', 'Fable, Neon and Sol score one diff'), ('m', 'before the first push or PR')]),
    ('Human review', 'team decision', 68, 'nh', [('m', 'assignee and approver on the PR'), ('m', 'how often, the team decides')]),
]
TX, TW = 478, 242
ty, y = [], Y0
for t in tools:
    ty.append(y)
    y += t[2] + 8
assert y - 8 == BOTTOM, (y - 8, BOTTOM)

edges = [  # guide, source offset, tool, target y inside the tool box, line ('' tool, 'a' council, 'd' person)
    (0, 0, 0, 28, ''), (1, 0, 0, 50, ''),
    (2, 0, 1, 36, ''), (3, -5, 1, 52, ''), (4, -5, 1, 68, ''), (5, -9, 1, 86, ''),
    (3, 5, 2, 28, ''), (4, 5, 2, 50, ''),
    (6, 0, 3, 46, ''),
    (7, -5, 4, 40, ''),
    (5, -3, 5, 30, ''), (7, 5, 5, 58, ''),
    (5, 3, 6, 16, 'a'), (9, -4, 6, 32, 'a'), (10, -4, 6, 48, 'a'),
    (5, 9, 7, 14, 'd'), (8, 0, 7, 24, 'd'), (9, 4, 7, 34, 'd'), (10, 4, 7, 44, 'd'), (11, 0, 7, 54, 'd'),
]
edges = [(g, off, t, ty[t] + yt, d) for g, off, t, yt, d in edges]
for g, off, t, yt, d in edges:
    assert ty[t] + 4 < yt < ty[t] + tools[t][2] - 4, (g, t, yt)
EDGE = {'': ('e', 'ah'), 'a': ('e a', 'aha'), 'd': ('e d', 'ahy')}

SB = BOTTOM + 38          # standards box bottom
AY = SB - 12              # done-checklist arrow
svg = []
a = svg.append
a(f'<svg id="map" viewBox="0 0 720 {SB + 10}" role="img" aria-label="The coding standards link to the twelve documents of the style guide. Eight are enforced by Prettier, ESLint, the build, Stylelint, unit tests or the end-to-end tests; four rely on review alone. The review council of three models checks accessibility, the dev process and npm packages; the human review on the pull request also checks Git and communication.">')
a('<defs>' + ''.join(f'<marker id="{m}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path class="{m}" d="M0 0 L8 4 L0 8 z" /></marker>' for m in ('ah', 'aha', 'ahy')) + '</defs>')
a('<text class="h" x="0" y="14">The agreement</text><text class="h" x="204" y="14">Coding style guide</text><text class="h" x="478" y="14">What enforces it</text>')
a(f'<rect class="nr" x="0" y="30" width="140" height="{SB - 30}" rx="4" />')
a('<text class="t" x="12" y="54">Coding standards</text><text class="m" x="12" y="70">one page, read first</text>')
for i, s in enumerate(['Scope and public API', 'Tooling', 'Issues', 'Git', 'Implementation', 'Accessibility', 'Testing', 'Pull requests']):
    a(f'<text class="m" x="12" y="{114 + i * 46}">{s}</text>')
VY = SB - 112
a(f'<line class="rl" x1="12" y1="{VY}" x2="128" y2="{VY}" />')
a(f'<text class="t" x="12" y="{VY + 22}">Verification</text>')
for i, s in enumerate(['a change is done when', 'lint, build, unit tests,', 'Prettier, e2e and a11y', 'checks pass']):
    a(f'<text class="m" x="12" y="{VY + 39 + i * 15}">{s}</text>')
a(f'<rect class="grp" x="194" y="22" width="216" height="{BOTTOM - 14}" rx="6" />')
MID = (Y0 + BOTTOM) // 2
a(f'<path class="e" marker-end="url(#ah)" d="M140 {MID}H193" /><text class="m" x="167" y="{MID - 8}" text-anchor="middle">details in</text>')
a(f'<path class="e" marker-end="url(#ah)" d="M140 {AY}H470" /><text class="m" x="305" y="{AY - 5}" text-anchor="middle">the done checklist requires</text><text class="m" x="478" y="{AY + 4}">every check above</text>')
for g, off, t, yt, d in edges:
    ys = gy(g) + GH // 2 + off
    a(f'<path class="{EDGE[d][0]}" data-a="g{g}" data-b="t{t}" marker-end="url(#{EDGE[d][1]})" d="M{GX + GW} {ys}C{GX + GW + 40} {ys} {TX - 42} {yt} {TX - 1} {yt}" />')
for i, (n, s) in enumerate(guides):
    y = gy(i)
    a(f'<g class="node" data-id="g{i}" tabindex="0"><rect class="nr" x="{GX}" y="{y}" width="{GW}" height="{GH}" rx="4" /><text class="t" x="{GX + 12}" y="{y + 17}">{n}</text><text class="m" x="{GX + 12}" y="{y + 31}">{s}</text></g>')
for i, (n, meta, h, kind, lines) in enumerate(tools):
    y = ty[i]
    out = f'<g class="node{ {"nh": " you", "na": " agent"}.get(kind, "")}" data-id="t{i}" tabindex="0"><rect class="{kind}" x="{TX}" y="{y}" width="{TW}" height="{h}" rx="4" /><text class="t" x="{TX + 12}" y="{y + 20}">{n}</text><text class="m" x="{TX + TW - 12}" y="{y + 20}" text-anchor="end">{meta}</text>'
    for j, (c, txt) in enumerate(lines):
        out += f'<text class="{c}" x="{TX + 12}" y="{y + 38 + j * 15}">{txt}</text>'
    a(out + '</g>')
a('</svg>')
SVG = '\n'.join(svg)

# third figure: the same layers from the agent's side, each check with its way back to the agent
LNX, LNW, LTX = 112, 196, 326
LCX = LNX + LNW // 2
AGY, AGH = 156, 80
loops = [  # y, rect class, name, time, what comes back, what happens then
    (294, 'nc', 'Prettier', 'instant', 'Reformatted files', 'Fixed in place, nothing to decide.'),
    (356, 'nc', 'ESLint + Stylelint', 'seconds', 'Rule, file and line', 'The agent fixes the line and lints again.'),
    (418, 'nc', 'Build', 'minutes', 'Compiler error with file and line', 'The agent fixes the types and builds again.'),
    (480, 'nc', 'Unit tests', 'Vitest, no browser', 'Failing assertion, expected and received', 'The agent fixes the logic and runs the test again.'),
    (542, 'nc', 'Playwright or Cypress', 'several minutes', 'Failing step with a screenshot', 'The agent reproduces it in the browser, fixes it and runs the spec again.'),
    (650, 'na', 'Review council', 'minutes', 'Scored findings, checked against the code', 'The author decides fix or decline on each finding; at most three rounds.'),
    (758, 'nh', 'Human review', 'hours to days', 'Comments on the pull request', 'The agent drafts the fix and the reply; the author decides and answers.'),
]
bands = [(246, 596, 'Inner loop – the agent alone'), (614, 704, 'Middle loop – agents review, the author decides'), (722, 812, 'Outer loop – people')]
BACK = {'nc': ('bk', 'lahc'), 'na': ('bk a', 'laha'), 'nh': ('bk d', 'lahy')}
END = 850


def box(y, h, kind, name, sub, group=''):
    return (f'<g class="{group}"><rect class="{kind}" x="{LNX}" y="{y}" width="{LNW}" height="{h}" rx="4" />'
            f'<text class="t" x="{LNX + 12}" y="{y + h // 2 - 3}">{name}</text><text class="m" x="{LNX + 12}" y="{y + h // 2 + 11}">{sub}</text></g>')


def back(y, name, sub):
    return f'<text class="t" x="{LTX}" y="{y + 17}">{name}</text><text class="m" x="{LTX}" y="{y + 31}">{sub}</text>'


def down(y1, y2):
    return f'<path class="e" marker-end="url(#lah)" d="M{LCX} {y1}V{y2 - 1}" />'


loop = []
b = loop.append
b(f'<svg id="loop" viewBox="0 0 720 {END + 50}" role="img" aria-label="A task passes the standards and reaches the agent, which writes the change. Prettier, lint, build, unit tests and the end-to-end tests each send a failed change back to the agent: the inner loop, closed by the agent alone. The review council sends back scored findings and the author decides on each. The human review on the pull request is the outer loop. A change with every signal green is merged.">')
b('<defs>' + ''.join(f'<marker id="l{m}" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path class="{m}" d="M0 0 L8 4 L0 8 z" /></marker>' for m in ('ah', 'ahc', 'aha', 'ahy')) + '</defs>')
b(f'<text class="h" x="0" y="14">Way back ↑</text><text class="h" x="{LNX}" y="14">The change moves down ↓</text><text class="h" x="{LTX}" y="14">What comes back</text>')
for top, bottom, name in bands:
    b(f'<rect class="grp" x="{LNX - 8}" y="{top}" width="{727 - LNX}" height="{bottom - top}" rx="6" /><text class="h" x="{LTX}" y="{top + 21}">{name}</text>')
b(box(30, 40, 'np', 'Task', 'an issue or a bug'))
b(down(70, 94))
b(box(94, 40, 'nr', 'Standards + style guide', 'before the code'))
b(back(94, 'No way back: it shapes the first draft', 'What good looks like, read before the first line is written.'))
b(down(134, AGY))
b(box(AGY, AGH, 'nw', 'Agent writes the change', 'and corrects it after each failure'))
b(back(AGY + 20, 'Every way back ends here', 'The longer the arc, the later the signal and the more a fix costs.'))
prev = AGY + AGH
for i, (y, kind, name, time, signal, then) in enumerate(loops):
    b(down(prev, y))
    lane, cy, ey = LNX - 16 - 13 * i, y + 20, AGY + AGH - 10 - 10 * i
    assert lane > 4 and AGY + 6 < ey, (lane, ey)
    cls, marker = BACK[kind]
    b(f'<path class="{cls}" marker-end="url(#{marker})" d="M{LNX} {cy}H{lane + 7}Q{lane} {cy} {lane} {cy - 7}V{ey + 7}Q{lane} {ey} {lane + 7} {ey}H{LNX - 1}" />')
    b(box(y, 40, kind, name, time, {'nh': 'you', 'na': 'agent'}.get(kind, '')))
    b(back(y, signal, then))
    prev = y + 40
b(down(prev, END))
b(box(END, 40, 'np', 'Merged', 'every signal is green'))
b(f'<text class="m" x="{LTX}" y="{END + 24}">ships in the next release</text>')
b('</svg>')
LOOP = '\n'.join(loop)


def pills(on, who=''):
    cls = f'on {who}'.strip()
    return '<div class="pills">' + ''.join(f'<span class="pill {cls if n in on else ""}">{n}</span>' for n in ['commit', 'author', 'PR', 'release']) + '</div>'

layers = [
    ('r', 100, 'Standards + style guide', 'before the code', 'Problems that never get written',
     'The working agreement and the guides say what good looks like: minimal diffs, strict types, design tokens, WCAG 2.2 AA, one way to fetch data.',
     'A bug fix that also tidies three unrelated files.', '<span class="always">read before every task</span>'),
    ('c', 93, 'Prettier', 'instant', 'Formatting noise',
     'Line width, quotes, trailing commas and Markdown tables in every file type, so a diff shows only what changed.',
     'A re-indented file that hides the one changed line.', pills(['commit', 'author', 'PR'])),
    ('c', 86, 'ESLint + Stylelint', 'seconds', 'Code that breaks a written rule',
     'The ESLint rules and the Stylelint set: <code>any</code>, floating promises, HTML injection sinks, missing ARIA, hex colours instead of design tokens, imports across module boundaries.',
     '<code>save()</code> called without <code>await</code>, so a failed request goes unnoticed.', pills(['commit', 'author', 'PR'])),
    ('c', 79, 'Build', 'minutes', 'Types that do not fit',
     'Strict TypeScript across the whole project. Lint does not type-check; the type-check and the build do, and they also reach code no test runs.',
     'A field renamed in a shared type while another module still reads the old name.', pills(['author', 'PR', 'release'])),
    ('c', 72, 'Unit tests', 'Vitest, no browser', 'Wrong results in pure logic',
     'The cases cover helpers, parsers, mappers, validators and services: the edge cases that are slow to reach through a browser. No rendered UI, no coverage target.',
     'A date parser that reads 29 February wrongly.', pills(['author', 'PR'])),
    ('c', 65, 'Playwright or Cypress', 'several minutes', 'Wrong behaviour in a real browser',
     'The specs drive the running app: keyboard and focus, dialogs, forms, theme colours by role. A release runs the suite in Chromium and Firefox.',
     'Escape closes a dropdown, but focus does not return to its trigger.', pills(['author', 'PR', 'release'])),
    ('a', 58, 'Review council', 'minutes', 'Defects and scope drift the tools miss',
     'Before the first push or pull request, Claude Fable 5.2, Gemini 4 Neon and GPT-6.2 Sol review and score the same diff. An orchestrator checks each finding against the code, the author decides fix or decline, and rounds repeat, at most three, until no <code>must</code> or <code>should</code> is open.',
     'A new error message with no entry in the translation files.', pills(['author'], 'agent')),
    ('h', 51, 'Human review', 'hours to days', 'What only people can judge',
     'With a preview deployment once the pipeline is green, assignee and approver judge intent, API design, contrast and breaking changes. Whether every change needs it is the team’s decision, based on the trust it has built.',
     'A cleaner export name that would break every consumer of the API.', pills(['PR'], 'human')),
]
ROWS = '\n'.join(f'''<div class="lay"><div class="bar {k}" style="--w: {w}%"><b>{n}</b><small>{t}</small></div></div>
<div class="catch"><b>{h}</b><span>{x}</span><span class="eg"><em>Stops</em>{e}</span></div>
<div class="runs">{r}</div>''' for k, w, n, t, h, x, e, r in layers)

html = (HERE / 'template.html').read_text(encoding='utf-8').replace('%%ROWS%%', ROWS).replace('%%SVG%%', SVG).replace('%%LOOP%%', LOOP)
(HERE / 'verification-layer.html').write_text(html, encoding='utf-8')
print('verification-layer.html')


def chrome(*args):
    return subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-first-run', f'--user-data-dir={tmp}/chrome', *args],
                          capture_output=True, text=True, check=True).stdout


if not Path(CHROME).exists():
    raise SystemExit('Google Chrome not found, PNGs not rendered')
with tempfile.TemporaryDirectory() as tmp:
    for name, only in (('layers', 'only-v1'), ('rule-to-check', 'only-v2'), ('feedback-loop', 'only-v3')):
        page = Path(tmp) / f'{name}.html'
        page.write_text(html.replace('<html lang="en">', f'<html lang="en" class="png {only}">'), encoding='utf-8')
        # the page writes its own height into <html data-h>, so the window fits the figure exactly
        dom = chrome('--window-size=920,2400', '--virtual-time-budget=2000', '--dump-dom', page.as_uri())
        height = dom.split('data-h="')[1].split('"')[0]
        target = HERE / f'verification-layer-{name}.png'
        chrome('--hide-scrollbars', '--force-device-scale-factor=2', f'--window-size=920,{height}', f'--screenshot={target}', page.as_uri())
        print(f'{target.name}: 1840 x {int(height) * 2}')
