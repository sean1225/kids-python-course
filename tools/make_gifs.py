"""make_gifs.py —— 为入门篇案例生成"绘画过程"动图 GIF

流程：turtlish 逐帧捕获 SVG → qlmanage 转 PNG → Pillow 合成 GIF。
接球游戏则自动"AI 代打"（挡板追球）录制游戏画面。

需要带 Pillow 的 Python（如 python.org 版）：
  /usr/local/bin/python3 tools/make_gifs.py          # 生成全部 6 个
  /usr/local/bin/python3 tools/make_gifs.py 01 03    # 只生成指定案例
"""
import glob
import os
import random
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
CASES_DIR = os.path.join(ROOT, "beginner", "lesson")
OUT_DIR = os.path.join(CASES_DIR, "previews")
WORK = "/tmp/turtle_gif_frames"

CFG = {
    "01_rainbow_spiral": {"every": 6, "dur": 70},
    "02_starry_sky": {"every": 4, "dur": 80},
    "03_spirograph": {"every": 1, "dur": 60},
    "04_my_house": {"every": 1, "dur": 60},
    "05_koch_snowflake": {"every": 4, "dur": 50},
    "06_catch_ball": {"game": True, "dur": 60},
}


def render_frames(name, frames_dir):
    """在子进程中运行案例并逐帧捕获（保证 turtlish 状态干净）"""
    subprocess.run(
        [sys.executable, os.path.abspath(__file__), "--render", name, frames_dir],
        check=True, cwd=ROOT,
    )


def render_mode(name, frames_dir):
    """子进程模式：执行案例源码，逐帧输出 SVG"""
    sys.path.insert(0, HERE)
    import turtlish
    sys.modules["turtle"] = turtlish

    cfg = CFG[name]
    turtlish._frames_start(frames_dir, every=cfg.get("every", 1))

    random.seed(20260810)  # 固定随机种子，动图效果可复现
    case_path = os.path.join(CASES_DIR, name + ".py")
    src = open(case_path, encoding="utf-8").read()
    ns = {"__name__": "__main__", "__file__": case_path}
    exec(compile(src, case_path, "exec"), ns)

    if cfg.get("game"):
        # AI 代打：挡板自动追球，录制 3 次接球
        ball, paddle = ns["ball"], ns["paddle"]
        turtlish._save_frame()
        for step in range(600):
            dx = ball.xcor() - paddle.xcor()
            move = max(-7, min(7, dx))
            paddle.setx(max(-270, min(270, paddle.xcor() + move)))
            turtlish._tick(1)
            if step % 2 == 0:
                turtlish._save_frame()
            if ns.get("score", 0) >= 3:
                break
    turtlish._save_frame()  # 最终画面
    print(f"  frames: {turtlish._frames['idx']}")


def svg_to_png(frames_dir):
    svgs = sorted(glob.glob(os.path.join(frames_dir, "f*.svg")))
    for s in svgs:
        subprocess.run(["qlmanage", "-t", "-s", "480", "-o", frames_dir, s],
                       capture_output=True)
    for s in svgs:
        png = s + ".png"
        if os.path.exists(png):
            os.rename(png, s.replace(".svg", ".png"))
        os.remove(s)
    return sorted(glob.glob(os.path.join(frames_dir, "f*.png")))


def assemble_gif(pngs, out_path, dur):
    from PIL import Image
    imgs = [Image.open(p).convert("P", palette=Image.ADAPTIVE, colors=256) for p in pngs]
    durations = [dur] * (len(imgs) - 1) + [2200]  # 最后一帧停留 2.2 秒
    imgs[0].save(out_path, save_all=True, append_images=imgs[1:],
                 duration=durations, loop=0, optimize=True)


def main():
    names = list(CFG.keys())
    if len(sys.argv) > 1 and sys.argv[1] != "--render":
        wanted = sys.argv[1:]
        names = [n for n in names if any(n.startswith(w) for w in wanted)]
    for name in names:
        print(f"🎬 {name}")
        frames_dir = os.path.join(WORK, name)
        shutil.rmtree(frames_dir, ignore_errors=True)
        render_frames(name, frames_dir)
        pngs = svg_to_png(frames_dir)
        if not pngs:
            print(f"  ⚠️ 没有生成帧，跳过")
            continue
        out_path = os.path.join(OUT_DIR, name + ".gif")
        assemble_gif(pngs, out_path, CFG[name]["dur"])
        size_kb = os.path.getsize(out_path) // 1024
        print(f"  ✅ {len(pngs)} 帧 → {out_path}（{size_kb} KB）")
        shutil.rmtree(frames_dir, ignore_errors=True)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--render":
        render_mode(sys.argv[2], sys.argv[3])
    else:
        main()
