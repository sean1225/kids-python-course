# ============================================================
# 第 5 课：递归雪花（科赫雪花）
# 知识点：递归——函数调用自己；分形——小图案里藏着一模一样的自己
# 想一想：level 每加 1，边的数量会变成原来的 4 倍！
# 课堂挑战：把 level 改成 2 或 4（不要超过 4，不然要等很久哦）
# ============================================================

import turtle                      # 导入海龟画图库

turtle.setup(640, 640)             # 画布 640×640
turtle.bgcolor("white")            # 白纸一样的背景
turtle.pencolor("deepskyblue")     # 冰蓝色画笔，像雪花的颜色
turtle.pensize(2)                  # 线条粗细为 2
turtle.speed(0)                    # 速度最快
turtle.tracer(0)                   # 关闭动画


def koch(length, level):           # 定义递归函数：画一条科赫曲线
    """length 是长度，level 是"分裂"的次数"""
    if level == 0:                 # 如果不用再分裂了
        turtle.forward(length)     # 就老老实实画一条直线
        return                     # 然后结束返回（这行最重要，不然永远停不下来）
    koch(length / 3, level - 1)    # 第 1 小段：长度÷3，分裂次数-1（调用自己！）
    turtle.left(60)                # 左转 60°
    koch(length / 3, level - 1)    # 第 2 小段
    turtle.right(120)              # 右转 120°
    koch(length / 3, level - 1)    # 第 3 小段
    turtle.left(60)                # 左转 60°
    koch(length / 3, level - 1)    # 第 4 小段：一条线就这样变成了 4 条小线


turtle.penup()                     # 抬笔
turtle.goto(-150, 90)              # 飞到雪花左上角的起点
turtle.pendown()                   # 落笔
for i in range(3):                 # 雪花由 3 条边围成
    koch(300, 3)                   # 每条边是一条分裂 3 次的科赫曲线
    turtle.right(120)              # 右转 120°，准备画下一条边

turtle.hideturtle()                # 藏起小海龟
turtle.update()                    # 刷新画面
turtle.done()                      # 完成
