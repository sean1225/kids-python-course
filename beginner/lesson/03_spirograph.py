# ============================================================
# 第 3 课：几何万花尺
# 知识点：循环嵌套（循环里套循环）、角度均分 360°、圆与对称
# 数学彩蛋：一圈 18 个圆，每次转 360÷18 = 20°，这就是"均分"思想
# 课堂挑战：把 18 改成 12 或 24，数一数花瓣数量怎么变？
# ============================================================

import turtle                      # 导入海龟画图库

turtle.setup(640, 640)             # 画布 640×640
turtle.bgcolor("white")            # 白色背景，像一张画纸
turtle.pensize(2)                  # 画笔粗细为 2
turtle.speed(0)                    # 速度最快
turtle.tracer(0)                   # 关闭动画，直接出结果

colors = ["red", "orange", "gold", "green", "deepskyblue", "purple"]  # 万花尺的 6 种颜色

for ring in range(3):              # 外循环：画 3 圈花瓣（ring = 0、1、2）
    radius = 150 - ring * 45       # 每一圈的圆，半径都比上一圈小 45
    for i in range(18):            # 内循环：一圈画 18 个圆
        turtle.pencolor(colors[(ring + i) % len(colors)])  # 颜色按顺序轮流换
        turtle.circle(radius)      # 画一个半径为 radius 的圆
        turtle.left(20)            # 左转 20°（360÷18=20，正好均分一整圈）

turtle.hideturtle()                # 藏起小海龟
turtle.update()                    # 刷新画面
turtle.done()                      # 完成
