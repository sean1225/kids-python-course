"""render.py —— 用 turtlish 渲染器离线运行 turtle 案例，生成 SVG 预览。

用法: python3 render.py <案例.py> <输出.svg>
游戏类案例会自动"彩排"几下键盘与定时器，截取一帧游戏画面。
"""
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import turtlish

sys.modules["turtle"] = turtlish


def render(case_path, out_svg):
    random.seed(20260810)  # 固定随机种子，预览效果可复现
    src = open(case_path, encoding="utf-8").read()
    ns = {"__name__": "__main__", "__file__": case_path}
    exec(compile(src, case_path, "exec"), ns)

    # 接球游戏：模拟接住 3 个球，再让小球悬在半空，截取游戏画面
    if {"ball", "paddle", "game_loop"} <= set(ns):
        ball, paddle = ns["ball"], ns["paddle"]
        for _ in range(3):
            ball.goto(paddle.xcor() + random.randint(-15, 15), 100)
            for _ in range(300):
                turtlish._tick(1)
                if ball.ycor() > 250:  # 被接住后回到顶部
                    break
        ns["move_right"]()
        ns["move_right"]()
        ball.goto(-150, 80)

    turtlish._save_svg(out_svg)
    print(f"rendered: {out_svg}")


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2])
