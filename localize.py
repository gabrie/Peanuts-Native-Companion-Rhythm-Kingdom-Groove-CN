#!/usr/bin/env python3
"""Rhythm Heaven Groove companion localization 1.0.1 -> 1.0.2 (Chinese).
Redraws text-bearing images in place: same size/colors/layout, Chinese text.
Official terms from ROM mesg/CN (see README); companion-only terms descriptive.
"""
import io, json, os, zipfile, hashlib
from PIL import Image, ImageDraw, ImageFont

SRC = "/opt/peanuts-work/rhythm-src/dist/0100D9F01D474000-RhythmHeavenGroove-1.0.1.dsmod.zip"
OUT = "/opt/peanuts-work/rhythm-src/dist/0100D9F01D474000-RhythmHeavenGroove-1.0.2.dsmod.zip"
BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"   # index 2 = SC
REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
BG = (20, 18, 43, 255)
PANEL = (32, 29, 66, 255)
WHITE = (230, 236, 242, 255)
YELLOW = (255, 217, 74, 255)
PURPLE = (154, 150, 192, 255)
ORANGE = (255, 159, 69, 255)
GRAY = (106, 102, 140, 255)

def font(size, bold=True):
    return ImageFont.truetype(BOLD if bold else REG, size, index=2)

def render(text, size, color, bold=True):
    """Render text cropped to its ink bbox (short glyphs stay centered)."""
    f = font(size, bold)
    tmp = Image.new("RGBA", (2000, 300), (0, 0, 0, 0))
    d = ImageDraw.Draw(tmp)
    d.text((20, 20), text, font=f, fill=color)
    bbox = tmp.getchannel("A").getbbox()
    return tmp.crop(bbox)

def paste_left(im, text, x, cy, size, color, bold=True):
    t = render(text, size, color, bold)
    im.alpha_composite(t, (x, round(cy - t.height / 2)))
    return x + t.width

def paste_center(im, text, cx, cy, size, color, bold=True):
    t = render(text, size, color, bold)
    im.alpha_composite(t, (round(cx - t.width / 2), round(cy - t.height / 2)))

def paste_right(im, text, x_right, cy, size, color, bold=True):
    t = render(text, size, color, bold)
    im.alpha_composite(t, (x_right - t.width, round(cy - t.height / 2)))

def paste_segments(im, segs, cx, cy, size, bold=True, gap=14):
    """segs: [(text,color),...] centered as a group, each ink-centered on cy."""
    parts = [render(t, size, c, bold) for t, c in segs]
    total = sum(p.width for p in parts) + gap * (len(parts) - 1)
    x = round(cx - total / 2)
    for p in parts:
        im.alpha_composite(p, (x, round(cy - p.height / 2)))
        x += p.width + gap

def erase(im, box, color):
    ImageDraw.Draw(im).rectangle(box, fill=color)

# ---------- settings.png ----------
def do_settings(im):
    erase(im, (380, 45, 860, 135), BG)
    paste_center(im, "设置", 620, 91, 50, WHITE)
    labels = ["毫秒", "判定历史", "提示", "音符", "得分", "记录", "目标"]
    centers = [238, 346, 454, 562, 670, 778, 886]
    for label, cy in zip(labels, centers):
        erase(im, (80, cy - 42, 350, cy + 42), PANEL)
        paste_left(im, label, 95, cy, 40, WHITE)
    return im

# ---------- help pages ----------
def body_lines(im, lines, x=62):
    for text, cy in lines:
        erase(im, (50, cy - 32, 1150, cy + 32), BG)
        paste_left(im, text, x, cy, 40, WHITE)

def do_help_note(im):
    erase(im, (110, 180, 760, 242), BG)  # keep note icon at left
    paste_left(im, "音符完美", 122, 210, 46, YELLOW)
    body_lines(im, [
        ("更严格的完美：没有打偏、没有不中，", 284),
        ("且得分达到或超过本关的目标分。", 348),
    ])
    for text, cy in [("金色：目前达标", 474), ("暗色：低于目标分，还能追回", 532),
                     ("划叉：已出现打偏或不中，本次无望", 587)]:
        erase(im, (110, cy - 32, 1150, cy + 32), BG)  # keep icons
        paste_left(im, text, 122, cy, 40, WHITE)
    body_lines(im, [
        ("游戏自身的音符标记，要等全部关卡", 708),
        ("都达成完美后才会显示。", 772),
    ])
    return im

def do_help_score(im):
    erase(im, (50, 182, 760, 242), BG)
    paste_left(im, "得分怎么算", 62, 211, 46, YELLOW)
    body_lines(im, [
        ("关卡中显示：当前得分 / 目标分。", 284),
        ("每次输入：约 45 ms 内得 100 分，越偏", 412),
        ("越低至 70 分。打偏 50 分，不中 10 分。", 476),
        ("得分 = 累计分数 / 满分 × 1024", 604),
        ("达到目标分且无打偏、无不中时：1024。", 668),
        ("重玩后保存为：新成绩 × 75% + 旧成绩 × 25%", 796),
    ])
    return im

def do_help_target(im):
    erase(im, (50, 182, 460, 242), BG)
    paste_left(im, "目标", 62, 211, 46, YELLOW)
    body_lines(im, [
        ("游戏为每个关卡设定不同的音符完美", 284),
        ("目标分，满分 1024。", 348),
    ])
    erase(im, (210, 455, 1030, 565), PANEL)  # box interior, keep rounded panel
    paste_segments(im, [("922 /", WHITE), ("1023", PURPLE)], 620, 486, 42)
    paste_segments(im, [("目标 =", PURPLE), ("1023", YELLOW), ("×4", ORANGE)], 620, 538, 42)
    for segs, cy in [
        ([("922 /", WHITE), ("1023", PURPLE), ("：已保存得分 / 目标分", WHITE)], 626),
        ([("目标 =", PURPLE), ("1023", YELLOW), ("×4", ORANGE), ("：需要连续 4 次达到", WHITE)], 690),
    ]:
        erase(im, (50, cy - 32, 1150, cy + 32), BG)
        x = 62
        for text, color in segs:
            x = paste_left(im, text, x, cy, 40, color) + 12
    body_lines(im, [("1023 分或以上，且无打偏、无不中。", 754)])
    return im

# ---------- small images ----------
def do_back(im):
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((7, 7, 182, 92), radius=42, fill=(28, 34, 48, 255))
    paste_center(im, "返回", 95, 50, 42, WHITE)
    return im

def fresh(size):
    return Image.new("RGBA", size, (0, 0, 0, 0))

def do_on(im):
    out = fresh(im.size); paste_right(out, "开", 144, 36, 40, YELLOW); return out

def do_off(im):
    out = fresh(im.size); paste_right(out, "关", 146, 36, 40, GRAY); return out

def do_target(im):
    out = fresh(im.size); paste_right(out, "目标 =", 313, 36, 44, PURPLE); return out

def do_times(im):
    out = fresh(im.size); paste_center(out, "×", 30, 41, 44, ORANGE); return out

HANDLERS = {
    "dualscreen/img/settings.png": do_settings,
    "dualscreen/img/help_note.png": do_help_note,
    "dualscreen/img/help_score.png": do_help_score,
    "dualscreen/img/help_target.png": do_help_target,
    "dualscreen/img/back.png": do_back,
    "dualscreen/img/on.png": do_on,
    "dualscreen/img/off.png": do_off,
    "dualscreen/img/target.png": do_target,
    "dualscreen/img/times.png": do_times,
}

def main():
    zin = zipfile.ZipFile(SRC)
    changed = {}
    for name, fn in HANDLERS.items():
        im = Image.open(io.BytesIO(zin.read(name))).convert("RGBA")
        orig_size = im.size
        out = fn(im)
        assert out.size == orig_size, name
        buf = io.BytesIO(); out.save(buf, "PNG")
        changed[name] = buf.getvalue()
        print(name, orig_size, len(changed[name]))
    manifest = json.loads(zin.read("dualscreen/manifest.json"))
    manifest["name"] = "节奏天国 奇迹之星 判定"
    changed["dualscreen/manifest.json"] = json.dumps(
        manifest, ensure_ascii=False, separators=(",", ":")).encode()
    package = json.loads(zin.read("package.json"))
    package["name"] = "节奏天国 奇迹之星 判定"
    package["version"] = "1.0.2"
    changed["package.json"] = (json.dumps(package, ensure_ascii=False, indent=1) + "\n").encode()
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as zout:
        for info in zin.infolist():
            data = changed.get(info.filename, zin.read(info.filename))
            zi = zipfile.ZipInfo(info.filename, date_time=(1980, 1, 1, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = info.external_attr
            zout.writestr(zi, data)
    print("out", OUT, os.path.getsize(OUT),
          hashlib.sha256(open(OUT, "rb").read()).hexdigest())

if __name__ == "__main__":
    main()
