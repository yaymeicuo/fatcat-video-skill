import sys, math, subprocess
from pathlib import Path
sys.path.insert(0, r"D:\video-shape\outputs\ep03_static")
import make_ep03_static as m
from PIL import Image, ImageDraw

W, H = 1920, 1080
FPS = 30
DUR = 8.403
N = int(round(DUR * FPS))
EDGE = 286
CX = 1398
CAT_H = 262
OUT = Path(__file__).resolve().parent
OUT.mkdir(parents=True, exist_ok=True)

FF = r"D:\geshi\FormatFactory\ffmpeg.exe"
VOICE = r"D:\剪映\12月25日\12月25日.mp3"

CLICKS = [4.00, 5.25]
FLIP_D = 0.34
TAPS = [4.10, 4.30, 5.95]

def build_base():
    im = m.base_editor("video.py")
    m.code_panel(im, [
        "import random",
        "",
        "seed = random.randint(0, 9999)",
        "video = text_to_video(",
        '    prompt="a short video",',
        "    seed=seed",
        ")",
        "",
        "# every draw = a new seed",
        "# every seed = a new video",
    ], "video.py", highlight=3)
    box = (930, 286, 1870, 880)
    m.preview_header(im, box, "文生视频 · 抽卡", "seed 随机")
    d = ImageDraw.Draw(im)
    m.text(d, (1015, 820), "每次抽卡：画面全变", m.font(24, False), m.MUTED, "lm")
    d.rounded_rectangle((1000, 350, 1320, 720), 12, fill=(20, 31, 53), outline=(52, 68, 98), width=2)
    return im

def card_image(wobble, phase):
    w, h = 620, 390
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 14, fill=(25, 38, 64), outline=m.BLUE, width=3)
    f = m.font(74)
    s = "文字 变形"
    for j, ch in enumerate(s):
        x = 64 + j * 92
        y = 140 + (wobble * math.sin(phase + j * 1.5) if j >= 3 else wobble * 0.4 * math.sin(phase * 0.7 + j))
        d.text((x, y), ch, font=f, fill=(240, 230, 210), anchor="ls")
    for j in range(4):
        y = 250 + j * 24
        d.line((60, y, 560, y + 10 * math.sin(j + phase * 0.3)), fill=(86, 105, 135), width=4)
    return im

def card_state(t):
    seed = 0
    sx = 1.0
    for k, c in enumerate(CLICKS):
        if t < c:
            break
        u = (t - c) / FLIP_D
        if u < 1:
            sx = max(0.03, abs(math.cos(math.pi * u)))
            seed = k if u < 0.5 else k + 1
        else:
            seed = k + 1
    return seed, sx

def wobble_amp(t):
    a = 5.0
    if t > 6.45:
        a += 24.0 * min(1.0, (t - 6.45) / 0.35)
    return a

def draw_card(im, t):
    seed, sx = card_state(t)
    c = card_image(wobble_amp(t), t * 7.0 + seed * 1.7)
    w, h = c.size
    nw = max(2, int(round(w * sx)))
    if sx < 0.999:
        c = c.resize((nw, h), Image.Resampling.LANCZOS)
    jig = 3 if any(tt <= t < tt + 0.10 for tt in TAPS) else 0
    im.paste(c, (1430 - nw // 2, 585 - h // 2 + jig), c)

def cat_state(t):
    if t < 1.20:
        return None, 0.0
    if t < 1.70:
        u = (t - 1.20) / 0.50
        e = 1 - (1 - u) ** 3
        return "pose_peek.png", (1 - e) * 300
    dy = 0.0
    if t < 2.2:
        dt = t - 1.70
        dy = 8 * math.exp(-7 * dt) * math.cos(16 * dt)
    pose = "pose_peek.png"
    for tt in TAPS:
        if tt <= t < tt + 0.15:
            pose = "pose_peek_tap.png"
    if 6.60 <= t < 7.20:
        pose = "pose_peek_wide.png"
    if t >= 7.20:
        pose = "pose_peek_left.png"
    return pose, dy

CAT_SCALE = None

def paste_cat_above(im, t):
    global CAT_SCALE
    pose, dy = cat_state(t)
    if pose is None:
        return
    if CAT_SCALE is None:
        CAT_SCALE = CAT_H / m.cat("pose_peek.png").height
    c = m.cat(pose)
    c = c.resize((max(1, round(c.width * CAT_SCALE)), max(1, round(c.height * CAT_SCALE))), Image.Resampling.LANCZOS)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    layer.paste(c, (CX - c.width // 2, round(EDGE + dy - c.height)), c)
    layer = layer.crop((0, 0, W, EDGE))
    im.paste(layer, (0, 0), layer)

def draw_button_and_cursor(im, t):
    d = ImageDraw.Draw(im)
    pressed = any(abs(t - c) < 0.10 for c in CLICKS)
    y = 4 if pressed else 0
    m.button(d, (1400, 805 + y, 1630, 862 + y), "再抽一次",
             fill=(30, 48, 80) if pressed else (35, 57, 95), outline=m.BLUE, txt=m.WHITE)
    u = max(0.0, min(1.0, (t - 2.9) / 0.5))
    e = 1 - (1 - u) ** 3
    cx = 1580 + (1520 - 1580) * e
    cy = 790 + (830 - 790) * e
    if any(abs(t - c) < 0.08 for c in CLICKS):
        cy += 4
    d.polygon([(cx, cy), (cx + 32, cy + 10), (cx + 18, cy + 18), (cx + 30, cy + 42),
               (cx + 18, cy + 48), (cx + 5, cy + 24), (cx - 6, cy + 35)],
              fill=m.WHITE, outline=(10, 10, 10))

def yarn_offset(t):
    off = 0.0
    for tt in TAPS:
        if t >= tt:
            dt = t - tt
            off += 14 * math.exp(-3 * dt) * math.cos(9 * dt)
    return off

def draw_sub(im, t):
    chunks = [(1.81, 2.88, "你想做一条视频"),
              (3.38, 5.80, "文生视频抽一次卡，不满意再抽一次"),
              (6.66, 7.63, "文字还经常变形")]
    for a, b, s in chunks:
        if a <= t <= b:
            d = ImageDraw.Draw(im)
            f = m.font(46)
            w = round(d.textlength(s, font=f)) + 100
            x0 = (W - w) // 2
            y0 = 952
            d.rounded_rectangle((x0, y0, x0 + w, y0 + 84), 18, fill=(3, 8, 16), outline=(50, 62, 82), width=1)
            m.text(d, (W // 2, y0 + 42), s, f, m.WHITE, "mm")
            break

def render(t):
    im = BASE.copy()
    draw_card(im, t)
    paste_cat_above(im, t)
    draw_button_and_cursor(im, t)
    m.draw_yarn(im, 925 + yarn_offset(t), 840, 44)
    draw_sub(im, t)
    return im.resize((1280, 720), Image.Resampling.LANCZOS)

if __name__ == "__main__":
    BASE = build_base()
    out = OUT / "D03_s01_抽卡变形探头.mp4"
    cmd = [FF, "-y", "-hide_banner", "-loglevel", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1280x720", "-r", str(FPS), "-i", "-",
           "-ss", "0", "-t", f"{DUR:.3f}", "-i", VOICE,
           "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(N):
        t = i / FPS
        p.stdin.write(render(t).tobytes())
    p.stdin.close()
    assert p.wait() == 0
    print("frames", N, "bytes", out.stat().st_size)
    for tt in (1.95, 3.95, 4.25, 6.95, 7.60):
        render(tt).save(OUT / f"key_{tt:.2f}.png")
