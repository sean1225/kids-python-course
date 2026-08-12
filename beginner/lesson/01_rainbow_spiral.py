# ============================================================
# 第 1 课：彩虹螺旋
# 知识点：for 循环、列表、取模运算 %、变量递增
# 课堂挑战：把 59 改成 60 / 90 / 121，看看图案会发生什么？
# ============================================================

import turtle                      # 导入海龟画图库，它是一支听话的小画笔

turtle.setup(640, 640)             # 把画布设置为 640×640 像素
turtle.bgcolor("black")            # 背景涂成黑色，彩虹颜色更醒目
turtle.pensize(3)                  # 画笔粗细设为 3
turtle.speed(0)                    # 画画速度调到最快（0 表示最快）

colors = ["red", "orange", "yellow", "green", "cyan", "blue", "purple"]  # 彩虹的 7 种颜色，装进列表

for i in range(240):               # 让 i 从 0 数到 239，每数一次画一条线
    turtle.pencolor(colors[i % 7]) # i % 7 让颜色在 0~6 之间循环，彩虹轮流出现
    turtle.forward(i)              # 向前走 i 步：i 越来越大，线就越画越长
    turtle.left(59)                # 向左转 59°，正是这个角度让线绕成螺旋

turtle.hideturtle()                # 画完了，把小海龟藏起来
turtle.done()                      # 告诉电脑：画完啦，把窗口留着让我们欣赏
