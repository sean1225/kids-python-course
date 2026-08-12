# ============================================================
# 第 2 课：梦幻星空
# 知识点：自定义函数、参数、random 随机数、坐标 (x, y)、填充颜色
# 课堂挑战：给星空加上你自己的星座，或者画一栋有灯光的小房子
# ============================================================

import turtle                      # 导入海龟画图库
import random                      # 导入随机数库，让星星的位置每次都不一样

turtle.setup(640, 640)             # 画布大小 640×640
turtle.bgcolor("midnightblue")     # 深夜的蓝色天空
turtle.speed(0)                    # 画画速度最快
turtle.tracer(0)                   # 关闭动画过程，一键画完（提速魔法）


def draw_star(x, y, size, color):  # 定义函数：在 (x, y) 画一颗五角星
    """x、y 是星星的位置，size 是大小，color 是颜色"""
    turtle.penup()                 # 抬笔：移动时不留痕迹
    turtle.goto(x, y)              # 飞到星星的位置
    turtle.pendown()               # 落笔：准备开始画
    turtle.fillcolor(color)        # 设置星星里面要填的颜色
    turtle.begin_fill()            # 开始填充（先记下轮廓）
    for i in range(5):             # 五角星有 5 条边，循环 5 次
        turtle.forward(size)       # 向前画一条边
        turtle.right(144)          # 右转 144°，五角星的魔法角度
    turtle.end_fill()              # 轮廓画完，把里面填满颜色


colors = ["white", "lightyellow", "lightblue", "pink", "plum"]  # 星星的候选颜色

for i in range(25):                # 撒 25 颗星星
    x = random.randint(-300, 300)                    # 随机一个横坐标
    y = random.randint(-300, 300)                    # 随机一个纵坐标
    size = random.randint(10, 40)                    # 随机一个大小
    draw_star(x, y, size, random.choice(colors))     # 随机选一种颜色，画！

# ---------- 一轮明月 ----------
turtle.penup()                     # 抬笔
turtle.goto(210, 200)              # 飞到右上角
turtle.dot(130, "#fdf6d8")         # 画一个直径 130 的淡黄色大圆点，就是月亮

# ---------- 一颗流星划过 ----------
turtle.pencolor("white")           # 画笔换成白色
turtle.pensize(3)                  # 线条粗一点
turtle.penup()                     # 抬笔
turtle.goto(-260, 240)             # 流星的起点
turtle.pendown()                   # 落笔
turtle.goto(-140, 160)             # 划到终点，留下一道白色划痕
turtle.dot(8, "white")             # 流星的头部是一个小亮点

turtle.hideturtle()                # 藏起小海龟
turtle.update()                    # 配合 tracer(0)，一次性刷新出整幅画
turtle.done()                      # 完成，保留窗口
