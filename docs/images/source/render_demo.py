"""Render the supplied illustrative demo: Python + Pillow, no live-run claims.

Run from any directory. Uses Menlo on macOS or DejaVu Sans Mono on Linux.
"""

import io
import json
import keyword
from pathlib import Path
import tokenize

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUT = HERE.parent
FONT = next(p for p in (
    Path('/System/Library/Fonts/Menlo.ttc'),
    Path('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'),
) if p.exists())
MONO = ImageFont.truetype(str(FONT), 20)
SMALL = ImageFont.truetype(str(FONT), 16)
CW = MONO.getlength('M')
BG, TEXT, MUTED = '#1e1e1e', '#d4d4d4', '#858585'
TEAL, BLUE, PURPLE = '#4ec9b0', '#569cd6', '#c586c0'
frames, durations = [], []


def chrome(editor=True):
    im = Image.new('RGB', (1200, 700), BG)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 1199, 51), fill='#252526')
    d.rectangle((0, 0, 175, 51), fill=BG)
    d.rectangle((0, 0, 175, 2), fill=TEAL)
    d.text((24, 17), 'A.py' if editor else 'TERMINAL', font=SMALL, fill=TEXT)
    d.text((151, 17), '×', font=SMALL, fill=MUTED)
    d.line((0, 52, 1200, 52), fill='#333333')
    if editor:
        d.line((72, 76, 72, 666), fill='#292929')
    return im


def append(im, duration):
    frames.append(im)
    durations.append(duration)


def editor_typed(value, popup=False):
    im = chrome()
    d = ImageDraw.Draw(im)
    d.text((39, 80), '1', font=MONO, fill=MUTED)
    d.text((96, 80), value, font=MONO, fill=TEXT)
    x = 96 + CW * len(value)
    d.line((x, 80, x, 104), fill=TEXT, width=2)
    if popup:
        d.rectangle((96, 115, 826, 162), fill='#04395e', outline='#536579')
        d.text((110, 128), 'cpq  CP Quick Starter (Codeforces Python)', font=SMALL, fill=TEXT)
    return im


def editor_expanded():
    snippets = json.loads((ROOT / 'snippets/dsa-cheatsheet-python.code-snippets').read_text())
    lines = snippets['CP Quick Starter (Codeforces Python)']['body']
    lines = [line.replace('${0:n = int(input())}', 'n = int(input())') for line in lines]
    im = chrome()
    d = ImageDraw.Draw(im)
    for n, line in enumerate(lines):
        y = 80 + n * 31
        d.text((58 - MONO.getlength(str(n + 1)), y), str(n + 1), font=MONO, fill=MUTED)
        if line.strip() == 'n = int(input())':
            x = 96 + 4 * CW
            d.rectangle((x, y - 1, x + CW * 16, y + 25), fill='#264f78')
        d.text((96, y), line, font=MONO, fill=TEXT)
    for token in tokenize.generate_tokens(io.StringIO('\n'.join(lines)).readline):
        color = None
        if token.type == tokenize.NAME:
            if keyword.iskeyword(token.string):
                color = PURPLE if token.string in {'if', 'for', 'in', 'import'} else BLUE
            elif token.string in {'int', 'range', 'input', 'solve', 'main'}:
                color = '#dcdcaa'
        elif token.type == tokenize.STRING:
            color = '#ce9178'
        if color:
            row, col = token.start
            d.text((96 + col * CW, 80 + (row - 1) * 31), token.string, font=MONO, fill=color)
    return im


COMMAND = 'dsa new round-1 A B C D --lang py'
OUTPUT = [
    'Scaffolded contest workspace in round-1/:',
    '  + round-1/A.py',
    '  + round-1/B.py',
    '  + round-1/C.py',
    '  + round-1/D.py',
    '  + round-1/input.txt',
]
RUN = 'dsa run round-1/A.py'
RESULT = ['[PASS] A.py < input.txt matched expected.txt (25.7 ms)', '3', '7']


def terminal(lines, cursor=False):
    im = chrome(False)
    d = ImageDraw.Draw(im)
    for n, line in enumerate(lines):
        y = 82 + n * 34
        d.text((24, y), line, font=MONO, fill=TEXT)
        if line.startswith('$ '):
            d.text((24, y), '$', font=MONO, fill=TEAL)
        if line.startswith('[PASS]'):
            d.text((24, y), '[PASS]', font=MONO, fill=TEAL)
    if cursor:
        x = 24 + CW * len(lines[-1])
        y = 82 + (len(lines) - 1) * 34
        d.rectangle((x + 2, y, x + 3, y + 24), fill=TEXT)
    return im


append(editor_typed(''), 400)
for i in range(1, 4):
    append(editor_typed('cpq'[:i]), 40)
append(editor_typed('cpq', True), 1500)
expanded = editor_expanded()
expanded.save(OUT / 'demo-editor.png')
append(expanded, 1500)
for i in range(len(COMMAND) + 1):
    append(terminal(['$ ' + COMMAND[:i]], True), 40)
append(terminal(['$ ' + COMMAND], True), 300)
previous = ['$ ' + COMMAND, *OUTPUT]
append(terminal(previous), 1500)
for i in range(len(RUN) + 1):
    append(terminal([*previous, '', '$ ' + RUN[:i]], True), 40)
append(terminal([*previous, '', '$ ' + RUN], True), 300)
last = terminal([*previous, '', '$ ' + RUN, *RESULT])
last.save(OUT / 'demo-terminal.png')
append(last, 3000)

# One shared 64-color palette prevents flicker; GIF stores changed rectangles.
sample = Image.new('RGB', (1200, 700 * 3))
for i, frame in enumerate([expanded, editor_typed('cpq', True), last]):
    sample.paste(frame, (0, i * 700))
palette = sample.quantize(colors=64)
indexed = [frame.quantize(palette=palette, dither=Image.Dither.NONE) for frame in frames]
indexed[0].save(OUT / 'demo.gif', save_all=True, append_images=indexed[1:],
                duration=durations, loop=0, optimize=True, disposal=1)
print(f'{OUT / "demo.gif"}: {(OUT / "demo.gif").stat().st_size:,} bytes')
