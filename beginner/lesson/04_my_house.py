# ============================================================
# 第 4 课：温馨小屋
# 知识点：函数拆解大问题（自顶向下设计）、坐标规划、参数复用
# 想一想：一栋房子 = 哪些简单图形？长方形 + 三角形 + 圆形就够了！
# 课堂挑战：给房子加烟囱和炊烟，或者画出门前的栅栏
# ============================================================

import turtle                      # 导入海龟画图库

turtle.setup(640, 640)             # 画布 640×640
turtle.bgcolor("lightcyan")        # 浅浅的天蓝色背景
turtle.speed(0)                    # 速度最快
turtle.tracer(0)                   # 关闭动画，一键画完


def draw_rect(x, y, w, h, color):  # 定义函数：画一个实心长方形
    """(x, y) 是左上角，w 是宽，h 是高，color 是填充颜色"""
    turtle.penup()                 # 抬笔
    turtle.goto(x, y)              # 飞到长方形的左上角
    turtle.pendown()               # 落笔
    turtle.fillcolor(color)        # 设置填充颜色
    turtle.begin_fill()            # 开始填充
    for i in range(2):             # 长方形是"宽、高、宽、高"，所以循环 2 次
        turtle.forward(w)          # 画一条宽
        turtle.right(90)           # 右转 90°
        turtle.forward(h)          # 画一条高
        turtle.right(90)           # 再右转 90°
    turtle.end_fill()              # 把长方形里面填满颜色


# ---------- 草地 ----------
draw_rect(-320, -80, 640, 240, "lightgreen")  # 从 y=-80 向下铺一大块绿草地

# ---------- 房子主体 ----------
draw_rect(-120, 120, 240, 200, "burlywood")   # 原木色的大墙

# ---------- 屋顶（三角形） ----------
turtle.penup()                     # 抬笔
turtle.goto(-140, 120)             # 屋顶左下角
turtle.pendown()                   # 落笔
turtle.fillcolor("brown")          # 棕色的屋顶
turtle.begin_fill()                # 开始填充
turtle.goto(0, 240)                # 画到屋顶的尖尖
turtle.goto(140, 120)              # 画到屋顶右下角
turtle.goto(-140, 120)             # 回到起点，围成一个三角形
turtle.end_fill()                  # 填满棕色

# ---------- 门和金色门把手 ----------
draw_rect(-30, 0, 60, 80, "saddlebrown")      # 棕色的小门
turtle.penup()                     # 抬笔
turtle.goto(15, -45)               # 门上偏右的位置
turtle.dot(8, "gold")              # 画一个金色小圆点当门把手

# ---------- 窗户和十字窗框 ----------
draw_rect(40, 80, 60, 60, "white")            # 白色的小窗户
turtle.pencolor("saddlebrown")     # 窗框用棕色
turtle.pensize(3)                  # 窗框线条粗 3
turtle.penup()                     # 抬笔
turtle.goto(70, 80)                # 窗户上边的中点
turtle.pendown()                   # 落笔
turtle.goto(70, 20)                # 竖着画一条线，把窗户分成左右两半
turtle.penup()                     # 抬笔
turtle.goto(40, 50)                # 窗户左边的中点
turtle.pendown()                   # 落笔
turtle.goto(100, 50)               # 横着画一条线，窗户变成"田"字

# ---------- 太阳和光芒 ----------
turtle.penup()                     # 抬笔
turtle.goto(230, 230)              # 飞到右上角的天空
turtle.dot(90, "gold")             # 金色大圆点，就是太阳
turtle.pencolor("gold")            # 光芒也用金色
turtle.pensize(4)                  # 光芒线条粗 4
for angle in range(0, 360, 45):    # 一圈 360°，每 45° 画一根光芒
    turtle.penup()                 # 抬笔（回太阳中心时不画线）
    turtle.goto(230, 230)          # 回到太阳的中心
    turtle.setheading(angle)       # 转向 angle 指定的方向
    turtle.forward(60)             # 先空走 60 步，走出太阳的身体
    turtle.pendown()               # 落笔
    turtle.forward(25)             # 再画 25 步，一根光芒完成

# ---------- 门前的大树 ----------
draw_rect(-260, -20, 30, 80, "saddlebrown")   # 棕色的树干
turtle.penup()                     # 抬笔
turtle.goto(-245, 40)              # 树干的正上方
turtle.dot(130, "forestgreen")     # 绿色大圆点，茂密的树冠

# ---------- 一朵白云 ----------
turtle.penup()                     # 抬笔
turtle.goto(-160, 255)             # 云中间的位置
turtle.dot(70, "white")            # 中间的大圆
turtle.penup()                     # 抬笔
turtle.goto(-125, 262)             # 往右移一点
turtle.dot(55, "white")            # 右边的小圆
turtle.penup()                     # 抬笔
turtle.goto(-190, 260)             # 往左移一点
turtle.dot(50, "white")            # 左边的小圆，三个圆叠成一朵云

turtle.hideturtle()                # 藏起小海龟
turtle.update()                    # 刷新画面
turtle.done()                      # 完成
