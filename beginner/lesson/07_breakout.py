# ============================================================
# 第 7 课：打砖块
# 知识点：速度变量（dx/dy）、碰撞反弹、列表管理砖块、边界判断
# 玩法：按 ← → 移动挡板，让小球把所有砖块都打下来！
# 课堂挑战：小球每打 5 块砖就加速一点；或把砖块排成新图案
# ============================================================

import turtle                      # 导入海龟画图库

# ---------- 搭建舞台 ----------
win = turtle.Screen()              # 创建游戏窗口
win.setup(640, 640)                # 窗口大小 640×640
win.bgcolor("#1b1b3a")             # 深夜蓝背景
win.title("打砖块")                 # 窗口标题
win.tracer(0)                      # 关闭自动刷新，改由手动控制（动画更流畅）

# ---------- 挡板 ----------
paddle = turtle.Turtle()           # 新角色：挡板
paddle.shape("square")             # 外形是小方块
paddle.shapesize(1, 5)             # 横向拉长 5 倍，变成挡板
paddle.color("white")              # 白色挡板
paddle.penup()                     # 游戏角色不画线，抬笔
paddle.goto(0, -270)               # 站在屏幕底部

# ---------- 小球 ----------
ball = turtle.Turtle()             # 新角色：小球
ball.shape("circle")               # 圆形
ball.color("orange")               # 橙色
ball.penup()                       # 抬笔
ball.goto(0, -200)                 # 出生位置
ball.dx = 3                        # 小球每帧水平移动 3 像素（速度变量）
ball.dy = 3                        # 小球每帧垂直移动 3 像素

# ---------- 砖块：5 行 8 列 ----------
colors = ["red", "orange", "gold", "green", "deepskyblue"]  # 每行砖块的颜色
bricks = []                        # 列表：装着所有砖块
for row in range(5):               # 外循环：5 行
    for col in range(8):           # 内循环：8 列
        b = turtle.Turtle()        # 一块砖就是一个小海龟角色
        b.shape("square")
        b.shapesize(1, 3.5)        # 拉成长方块
        b.color(colors[row])       # 每行一种颜色
        b.penup()
        b.goto(-245 + col * 70, 120 + row * 40)  # 算好每块砖的位置
        bricks.append(b)           # 装进列表

# ---------- 分数 ----------
score = 0                          # 分数从 0 开始
pen = turtle.Turtle()              # 专门写分数的笔
pen.hideturtle()                   # 只写字不露面
pen.penup()
pen.color("white")
pen.goto(-300, 290)

def show_score():                  # 刷新分数显示
    pen.clear()                    # 擦掉旧分数
    pen.write(f"得分：{score}", font=("Arial", 18, "bold"))

# ---------- 挡板移动 ----------
def move_left():                   # 按 ← 调用
    paddle.setx(max(paddle.xcor() - 40, -270))  # 左移，不出左边界

def move_right():                  # 按 → 调用
    paddle.setx(min(paddle.xcor() + 40, 270))   # 右移，不出右边界

# ---------- 游戏循环 ----------
def game_loop():
    global score
    ball.setx(ball.xcor() + ball.dx)   # 小球按速度移动
    ball.sety(ball.ycor() + ball.dy)

    if ball.xcor() > 300 or ball.xcor() < -300:  # 撞到左右墙
        ball.dx = -ball.dx                     # 水平方向反弹
    if ball.ycor() > 300:                        # 撞到天花板
        ball.dy = -ball.dy                     # 垂直方向反弹

    # 撞到挡板：小球正在下落 + 到达挡板高度 + 左右对齐
    if ball.dy < 0 and -262 < ball.ycor() < -250 and abs(ball.xcor() - paddle.xcor()) < 55:
        ball.dy = abs(ball.dy)                 # 向上弹起

    for b in bricks[:]:            # 遍历列表的副本（因为循环中要删元素）
        if abs(ball.xcor() - b.xcor()) < 45 and abs(ball.ycor() - b.ycor()) < 15:
            b.hideturtle()         # 砖块消失
            bricks.remove(b)       # 从列表里移除
            ball.dy = -ball.dy     # 小球反弹
            score += 10            # 得 10 分
            show_score()           # 更新分数
            break                  # 一帧最多打一块砖

    if not bricks:                 # 砖块全打光了！
        pen.goto(0, 0)
        pen.write("🎉 全部打完，通关！", align="center", font=("Arial", 26, "bold"))
        win.update()
        return                     # 游戏结束，不再循环

    if ball.ycor() < -310:         # 小球掉出底部
        ball.goto(0, -200)         # 重新发球
        ball.dy = abs(ball.dy)

    win.update()                   # 手动刷新画面
    win.ontimer(game_loop, 16)     # 16 毫秒后再跑一次

# ---------- 绑定键盘，开始游戏 ----------
win.listen()                       # 竖起耳朵听键盘
win.onkeypress(move_left, "Left")
win.onkeypress(move_right, "Right")

show_score()                       # 开局显示分数
game_loop()                        # 启动游戏循环！
win.mainloop()                     # 窗口保持打开
