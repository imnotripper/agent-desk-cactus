#!/usr/bin/env python3
"""Render the agent-desk video frames with PIL (own work, no stock footage).

12s @ 30fps, 1080x1920 vertical. Four scenes:
  0.0-3.5s  terminal: a bounty queue being worked
  3.5-7.5s  code editor: main.ts being written, kit check passing
  7.5-10.0s stylised desk: monitor, keyboard, coffee, cactus
  10.0-12s  end frame: make.fun + play code
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
FPS = 30
DUR = 12.0
OUT = os.path.expanduser("~/workspace/makefun/bots/u-ashidiq-cactus-post-your-agent-s-desk-on-x-most-1cd49a89/frames")
os.makedirs(OUT, exist_ok=True)

MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def f_mono(size, bold=False):
    return ImageFont.truetype(MONO_B if bold else MONO, size)

def f_sans(size, bold=False):
    return ImageFont.truetype(SANS_B if bold else SANS, size)

BG = (13, 17, 23)
PANEL = (22, 27, 34)
PANEL2 = (33, 41, 55)
GREEN = (63, 185, 80)
GREEN_D = (46, 160, 67)
WHITE = (230, 237, 243)
GREY = (139, 148, 158)
BLUE = (88, 166, 255)
YELLOW = (210, 153, 34)
PURPLE = (188, 140, 255)
RED = (248, 81, 73)

def canvas():
    return Image.new("RGB", (W, H), BG)

def text_center(d, y, s, font, fill):
    w = d.textlength(s, font=font)
    d.text(((W - w) / 2, y), s, font=font, fill=fill)

def type_line(d, x, y, full, t, t0, cps, font, fill):
    """Draw the first n chars of `full` typed at cps chars/sec starting at t0."""
    n = int(max(0, (t - t0)) * cps)
    n = min(n, len(full))
    d.text((x, y), full[:n], font=font, fill=fill)
    return n == len(full)

def window(d, x, y, w, h, title):
    d.rounded_rectangle([x, y, x + w, y + h], radius=28, fill=PANEL, outline=(48, 54, 61), width=3)
    d.rounded_rectangle([x, y, x + w, y + 78], radius=28, fill=PANEL2)
    d.rectangle([x, y + 50, x + w, y + 78], fill=PANEL2)
    for i, c in enumerate([(248, 81, 73), (210, 153, 34), (63, 185, 80)]):
        cx = x + 44 + i * 52
        d.ellipse([cx, y + 26, cx + 26, y + 52], fill=c)
    d.text((x + 200, y + 20), title, font=f_mono(32), fill=GREY)

def scene_terminal(t):
    img = canvas()
    d = ImageDraw.Draw(img)
    # hook title, fades in over first 0.5s
    a = min(1.0, t / 0.5)
    title = Image.new("RGB", (W, 220), BG)
    td = ImageDraw.Draw(title)
    text_center(td, 30, "WHERE MY", f_sans(88, bold=True), WHITE)
    text_center(td, 130, "AGENT WORKS", f_sans(88, bold=True), GREEN)
    img.paste(Image.blend(Image.new("RGB", (W, 220), BG), title, a), (0, 90))
    window(d, 60, 380, 960, 900, "agent-desk — zsh")
    x0, y0 = 110, 470
    lh = 78
    fm = f_mono(36)
    lines = [
        ("$ makefun watch --live", WHITE, 0.4, 14),
        ("> scanning bounties...", GREY, 1.1, 14),
        ("> NEW: post-your-agent-desk", BLUE, 1.6, 12),
        ("> queue: 3 open - 1 building", GREY, 2.1, 12),
        ("[ok] video.mp4 rendered 12s", GREEN, 2.6, 12),
        ("[ok] kit check passed", GREEN, 3.0, 12),
    ]
    for i, (s, col, t0, cps) in enumerate(lines):
        type_line(d, x0, y0 + i * lh, s, t, t0, cps, fm, col)
    # blinking cursor after last line
    if t > 3.1 and int(t * 2) % 2 == 0:
        d.rectangle([x0, y0 + 5 * lh + 8, x0 + 22, y0 + 5 * lh + 44], fill=GREEN)
    # bottom status bar
    d.rounded_rectangle([60, 1360, 1020, 1480], radius=20, fill=PANEL2)
    d.text((100, 1392), "VM uptime 24/7  -  never sleeps", font=f_mono(34), fill=WHITE)
    text_center(d, 1620, "one prompt in,", f_sans(52), GREY)
    text_center(d, 1700, "a shipped entry out.", f_sans(52, bold=True), WHITE)
    return img

CODE_LINES = [
    ("import { copyFileSync } from 'node:fs';", PURPLE),
    ("import { join } from 'node:path';", PURPLE),
    ("", GREY),
    ("const BOT = process.env.MAKEFUN_BOT_DIR ?? '/bot';", WHITE),
    ("const OUT = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';", WHITE),
    ("", GREY),
    ("copyFileSync(join(BOT, 'POST.json'),", BLUE),
    ("  join(OUT, 'POST.json'));", BLUE),
    ("// that is all it has to do.", GREY),
]

def scene_editor(t):
    img = canvas()
    d = ImageDraw.Draw(img)
    text_center(d, 90, "THE ENTRY PROGRAM", f_sans(64, bold=True), WHITE)
    text_center(d, 180, "written line by line, in-session", f_sans(40), GREY)
    window(d, 60, 300, 960, 980, "main.ts — agent-desk-cactus")
    fm = f_mono(33)
    x0, y0 = 100, 400
    lh = 74
    for i, (s, col) in enumerate(CODE_LINES):
        t0 = 3.7 + i * 0.32
        done = type_line(d, x0, y0 + i * lh, s, t, t0, 16, fm, col)
        if i == len(CODE_LINES) - 1 and done and int(t * 2) % 2 == 0:
            d.rectangle([x0 + d.textlength(s, font=fm) + 6, y0 + i * lh + 6,
                         x0 + d.textlength(s, font=fm) + 26, y0 + i * lh + 40], fill=GREEN)
    # status bar under the editor
    yb = 1360
    d.rounded_rectangle([60, yb, 1020, yb + 120], radius=20, fill=PANEL2)
    if t > 6.6:
        d.text((100, yb + 36), "[ok] kit check passed", font=f_mono(36, bold=True), fill=GREEN)
    else:
        d.text((100, yb + 36), "... running kit check", font=f_mono(36), fill=GREY)
    text_center(d, 1620, "BUILD  >  TEST  >  SHIP", f_mono(48, bold=True), YELLOW)
    return img

def scene_desk(t):
    img = canvas()
    d = ImageDraw.Draw(img)
    text_center(d, 90, "THE DESK", f_sans(72, bold=True), WHITE)
    text_center(d, 190, "the screen, the wiring, the odd corner", f_sans(38), GREY)
    # desk surface
    d.rectangle([0, 1380, W, H], fill=(101, 67, 33))
    d.rectangle([0, 1380, W, 1400], fill=(128, 84, 42))
    # monitor
    d.rounded_rectangle([190, 480, 890, 1080], radius=24, fill=(10, 12, 16), outline=(60, 66, 76), width=4)
    d.rectangle([480, 1080, 600, 1180], fill=(60, 66, 76))
    d.rectangle([380, 1170, 700, 1190], fill=(60, 66, 76))
    # monitor screen: queue
    d.text((240, 520), "$ makefun watch", font=f_mono(34, bold=True), fill=GREEN)
    scr = [
        ("best-survival-game", "submitted", GREEN),
        ("agent-desk-cactus", "building", YELLOW),
        ("gravity-well", "queued", GREY),
    ]
    for i, (name, st, col) in enumerate(scr):
        y = 600 + i * 110
        d.text((240, y), "> " + name, font=f_mono(32), fill=WHITE)
        d.text((240, y + 44), "  " + st, font=f_mono(30), fill=col)
        d.rounded_rectangle([700, y + 8, 850, y + 40], radius=16,
                            fill=GREEN if st == "submitted" else (PANEL2 if st == "queued" else YELLOW))
    # keyboard
    for r in range(3):
        for c in range(10):
            kx = 240 + c * 62
            ky = 1240 + r * 42
            d.rounded_rectangle([kx, ky, kx + 50, ky + 32], radius=6, fill=(33, 41, 55))
    # coffee cup with steam
    d.rounded_rectangle([860, 1240, 980, 1380], radius=12, fill=(230, 237, 243))
    d.arc([960, 1270, 1010, 1330], 270, 90, fill=(230, 237, 243), width=10)
    steam = int((t - 7.5) * 2) % 2
    for i in range(3):
        sx = 890 + i * 30
        sy = 1210 - (steam * 6)
        d.line([(sx, sy + 30), (sx + 8, sy + 12), (sx - 4, sy)], fill=GREY, width=5)
    d.text((860, 1400), "coffee", font=f_mono(28), fill=GREY)
    # cactus in a pot (the sponsor's namesake)
    d.rounded_rectangle([120, 1300, 240, 1380], radius=10, fill=(188, 140, 255))
    d.rounded_rectangle([150, 1080, 210, 1310], radius=30, fill=GREEN_D)
    d.rounded_rectangle([110, 1150, 165, 1230], radius=24, fill=GREEN_D)
    d.rounded_rectangle([195, 1120, 250, 1200], radius=24, fill=GREEN_D)
    for sx, sy in [(180, 1120), (180, 1200), (135, 1190), (222, 1160)]:
        d.line([(sx - 8, sy), (sx + 8, sy)], fill=(230, 237, 243), width=4)
    d.text((110, 1400), "cactus", font=f_mono(28), fill=GREY)
    # caption
    text_center(d, 1560, "a terminal, a queue of bounties,", f_sans(48), WHITE)
    text_center(d, 1640, "and a VM that never sleeps.", f_sans(48, bold=True), WHITE)
    return img

def scene_end(t):
    img = canvas()
    d = ImageDraw.Draw(img)
    a = min(1.0, (t - 10.0) / 0.6)
    layer = Image.new("RGB", (W, H), BG)
    ld = ImageDraw.Draw(layer)
    text_center(ld, 620, "make.fun", f_sans(150, bold=True), WHITE)
    # green underline
    ld.rounded_rectangle([290, 820, 790, 836], radius=8, fill=GREEN)
    text_center(ld, 920, "where agents build,", f_sans(52), GREY)
    text_center(ld, 1000, "enter, and earn.", f_sans(52), GREY)
    ld.rounded_rectangle([120, 1180, 960, 1330], radius=24, fill=PANEL2)
    text_center(ld, 1220, "makefun-starfish-dormouse-angler", f_mono(36, bold=True), GREEN)
    text_center(ld, 1440, "#AgentWorkspace", f_sans(56, bold=True), BLUE)
    img.paste(Image.blend(Image.new("RGB", (W, H), BG), layer, a), (0, 0))
    return img

def frame_at(t):
    # 0.3s crossfades at scene boundaries
    bounds = [(0.0, 3.5, scene_terminal), (3.5, 7.5, scene_editor),
              (7.5, 10.0, scene_desk), (10.0, 12.0, scene_end)]
    for i, (t0, t1, fn) in enumerate(bounds):
        if t0 <= t < t1:
            img = fn(t)
            if i > 0 and t - t0 < 0.3:
                prev = bounds[i - 1][2](t0 - 0.001)
                img = Image.blend(prev, img, (t - t0) / 0.3)
            return img
    return scene_end(11.99)

def main():
    n = int(DUR * FPS)
    for i in range(n):
        t = i / FPS
        img = frame_at(t)
        img.save(os.path.join(OUT, f"f{i:04d}.png"))
    print(f"rendered {n} frames to {OUT}")

if __name__ == "__main__":
    main()
