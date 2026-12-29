"""Generates the original SVG illustrations in assets/img/. Run: python3 tools/make_art.py"""
import pathlib, random
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "img"
W, H = 640, 300
def svg(body, bg):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{bg[0]}"/><stop offset="1" stop-color="{bg[1]}"/></linearGradient></defs><rect width="{W}" height="{H}" fill="url(#g)"/>{body}</svg>'

def grid(c, op=.12):
    s = ""
    for x in range(0, W, 32): s += f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="{c}" stroke-opacity="{op}"/>'
    for y in range(0, H, 32): s += f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{c}" stroke-opacity="{op}"/>'
    return s

def chip(cx, cy, size, c, label=""):
    s = f'<rect x="{cx-size/2}" y="{cy-size/2}" width="{size}" height="{size}" rx="10" fill="#0b1220" stroke="{c}" stroke-width="2"/>'
    n = 6; step = size / (n + 1)
    for i in range(1, n + 1):
        o = -size/2 + i*step
        for (x1,y1,x2,y2) in [(cx+o,cy-size/2,cx+o,cy-size/2-14),(cx+o,cy+size/2,cx+o,cy+size/2+14),(cx-size/2,cy+o,cx-size/2-14,cy+o),(cx+size/2,cy+o,cx+size/2+14,cy+o)]:
            s += f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="3" stroke-linecap="round"/>'
    if label: s += f'<text x="{cx}" y="{cy+6}" text-anchor="middle" font-family="monospace" font-size="16" fill="{c}">{label}</text>'
    return s

random.seed(4)
# AI: neural net feeding a chip
c = "#a78bfa"; b = grid(c)
layers = [[70+i*55 for i in range(4)], [45+i*52 for i in range(5)], [70+i*55 for i in range(4)]]
xs = [90, 190, 290]
for li in range(2):
    for y1 in layers[li]:
        for y2 in layers[li+1]:
            b += f'<line x1="{xs[li]}" y1="{y1}" x2="{xs[li+1]}" y2="{y2}" stroke="{c}" stroke-opacity="{random.uniform(.15,.7):.2f}"/>'
for li, ys in enumerate(layers):
    for y in ys: b += f'<circle cx="{xs[li]}" cy="{y}" r="9" fill="#0b1220" stroke="{c}" stroke-width="2"/>'
b += f'<path d="M300 150 H 400" stroke="{c}" stroke-width="2" stroke-dasharray="6 6"/>' + chip(480, 150, 110, c, "NPU")
(OUT/"art-ai.svg").write_text(svg(b, ("#1b1440", "#0d1022")))

# Firmware: RTOS task timeline
c = "#34d399"; b = grid(c)
tasks = ["ISR", "AUDIO", "DMA", "NPU", "CTRL"]
for i, t in enumerate(tasks):
    y = 45 + i*48
    b += f'<text x="30" y="{y+20}" font-family="monospace" font-size="15" fill="{c}" fill-opacity=".8">{t}</text>'
    x = 110
    while x < 610:
        w = random.randint(18, 70)
        if random.random() < .45:
            b += f'<rect x="{x}" y="{y}" width="{w}" height="28" rx="4" fill="{c}" fill-opacity="{random.uniform(.35,.95):.2f}"/>'
        x += w + random.randint(6, 30)
(OUT/"art-fw.svg").write_text(svg(b, ("#062a20", "#0b1220")))

# Drivers: chip with bus traces
c = "#60a5fa"; b = grid(c)
for y in (70, 110, 150, 190, 230):
    b += f'<path d="M30 {y} H 200 L 230 150" stroke="{c}" stroke-opacity=".55" stroke-width="2" fill="none"/>'
    b += f'<path d="M610 {y} H 440 L 410 150" stroke="{c}" stroke-opacity=".55" stroke-width="2" fill="none"/>'
b += chip(320, 150, 130, c, "SoC")
for i, lbl in enumerate(["SPI", "I2C", "UART", "PCIe", "GPIO"]):
    b += f'<text x="36" y="{64+i*40}" font-family="monospace" font-size="13" fill="{c}">{lbl}</text>'
(OUT/"art-drv.svg").write_text(svg(b, ("#0a1a3a", "#0b1220")))

# IoT: device with radio waves
c = "#fbbf24"; b = grid(c)
for r in (40, 75, 110, 145):
    b += f'<path d="M{320-r} {150-r*0.2} A {r} {r} 0 0 1 {320+r} {150-r*0.2}" stroke="{c}" stroke-opacity="{1.1-r/160:.2f}" stroke-width="3" fill="none"/>'
b += f'<rect x="290" y="160" width="60" height="90" rx="10" fill="#0b1220" stroke="{c}" stroke-width="2"/><circle cx="320" cy="225" r="8" fill="{c}"/>'
for x, lbl in ((110, "LOCK"), (530, "LIGHT")):
    b += f'<rect x="{x-45}" y="190" width="90" height="56" rx="10" fill="#0b1220" stroke="{c}" stroke-opacity=".7"/><text x="{x}" y="224" text-anchor="middle" font-family="monospace" font-size="14" fill="{c}">{lbl}</text>'
    b += f'<path d="M{x} 190 Q {x} 140 {320 if x<320 else 320} 170" stroke="{c}" stroke-dasharray="5 6" stroke-opacity=".6" fill="none"/>'
(OUT/"art-iot.svg").write_text(svg(b, ("#2a1a05", "#0b1220")))

# Research: gait frames (simple stick figures)
c = "#f472b6"; b = grid(c)
for i in range(6):
    x = 70 + i*100; s = 1 if i % 2 else -1
    b += f'<circle cx="{x}" cy="80" r="16" fill="none" stroke="{c}" stroke-width="3"/>'
    b += f'<line x1="{x}" y1="96" x2="{x}" y2="170" stroke="{c}" stroke-width="3"/>'
    b += f'<line x1="{x}" y1="115" x2="{x+22*s}" y2="150" stroke="{c}" stroke-width="3"/><line x1="{x}" y1="115" x2="{x-22*s}" y2="150" stroke="{c}" stroke-width="3" stroke-opacity=".5"/>'
    b += f'<line x1="{x}" y1="170" x2="{x+26*s}" y2="235" stroke="{c}" stroke-width="3"/><line x1="{x}" y1="170" x2="{x-26*s}" y2="235" stroke="{c}" stroke-width="3" stroke-opacity=".5"/>'
    b += f'<rect x="{x-42}" y="52" width="84" height="200" rx="6" fill="none" stroke="{c}" stroke-opacity=".25"/>'
(OUT/"art-res.svg").write_text(svg(b, ("#2a0a1c", "#0b1220")))

# Case-study pipeline diagram
b = grid("#60a5fa", .08)
stages = [("TEXT IN", "#9aa6bf"), ("MODEL ON NPU", "#a78bfa"), ("5 RTOS TASKS", "#34d399"), ("DOUBLE-BUFFERED DMA", "#60a5fa"), ("AUDIO OUT", "#9aa6bf")]
x = 18
for i, (lbl, col) in enumerate(stages):
    w = 96 if i in (0, 4) else 112
    b += f'<rect x="{x}" y="112" width="{w}" height="76" rx="12" fill="#0b1220" stroke="{col}" stroke-width="2"/>'
    words = lbl.split(" ")
    if len(words) > 2: lines = [" ".join(words[:2]), " ".join(words[2:])]
    else: lines = [lbl]
    for j, ln in enumerate(lines):
        b += f'<text x="{x+w/2}" y="{150+(j-(len(lines)-1)/2)*18+5}" text-anchor="middle" font-family="monospace" font-size="12.5" fill="{col}">{ln}</text>'
    if i < 4:
        b += f'<path d="M{x+w+3} 150 h 14" stroke="#9aa6bf" stroke-width="2"/><path d="M{x+w+13} 145 l 6 5 l -6 5" stroke="#9aa6bf" stroke-width="2" fill="none"/>'
    x += w + 22
(OUT/"art-pipeline.svg").write_text(svg(b, ("#0f1628", "#0b1220")))
print("ok")
