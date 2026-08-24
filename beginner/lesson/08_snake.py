# ============================================================
# 第 8 课：贪吃蛇
# 知识点：列表当"身体"、方向状态、撞墙/撞自己判断、食物随机刷新
# 玩法：方向键控制小蛇，吃到红果子身体变长，撞墙或咬到自己就重来！
# 课堂挑战：把 120 改小让蛇越来越快；或在四周边框画一圈围墙
# ============================================================

import turtle                      # 海龟画图库
import random                      # 随机数库，用来刷新果子

# ---------- 搭建舞台 ----------
win = turtle.Screen()              # 游戏窗口
win.setup(640, 640)                # 640×640
win.bgcolor("#1e272e")             # 深夜色背景
win.title("贪吃蛇")
win.tracer(0)                      # 手动刷新

# ---------- 小蛇 ----------
snake = []                         # 列表：装着身体的每一节
head = turtle.Turtle()             # 蛇头
head.shape("square")               # 方块
head.color("lime")                 # 荧光绿的蛇头
head.penup()
head.speed(0)
snake.append(head)                 # 开局只有一颗头

# ---------- 果子 ----------
food = turtle.Turtle()
food.shape("circle")
food.color("red")
food.penup()

def drop_food():                   # 在随机位置放一颗果子
    x = random.randrange(-260, 261, 20)  # 对齐 20 像素格子，蛇才吃得准
    y = random.randrange(-260, 261, 20)
    food.goto(x, y)

drop_food()                        # 开局先放一颗

# ---------- 方向控制 ----------
direction = "right"                # 当前前进方向（一个状态变量）

def go_up():
    global direction
    if direction != "down":        # 不许 180° 急转弯，否则会直接咬到自己
        direction = "up"

def go_down():
    global direction
    if direction != "up":
        direction = "down"

def go_left():
    global direction
    if direction != "right":
        direction = "left"

def go_right():
    global direction
    if direction != "left":
        direction = "right"

# ---------- 分数与提示 ----------
score = 0
pen = turtle.Turtle()              # 记分笔
pen.hideturtle()
pen.penup()
pen.color("white")
pen.goto(-300, 290)

def show_score():
    pen.clear()
    pen.write(f"得分：{score}", font=("Arial", 18, "bold"))

notice = turtle.Turtle()           # 屏幕中央的提示笔
notice.hideturtle()
notice.penup()
notice.color("gold")
notice.goto(0, 0)

def game_over():                   # 撞车处理
    global score, direction
    for s in snake[1:]:            # 把身体各节藏起来
        s.hideturtle()
    snake[:] = snake[:1]           # 列表只保留蛇头
    head.goto(0, 0)                # 蛇头回中央
    direction = "right"
    score = 0
    show_score()
    notice.write("💥 撞车啦！重新开始", align="center", font=("Arial", 24, "bold"))
    win.ontimer(notice.clear, 1500)  # 1.5 秒后擦掉提示

# ---------- 游戏循环 ----------
def move():
    global score
    tail_pos = snake[-1].pos()     # 先记住尾巴的位置（待会儿长身体要用）

    # 身体跟随：从尾巴开始，每节走到前一节的位置上
    for i in range(len(snake) - 1, 0, -1):
        snake[i].goto(snake[i - 1].pos())

    # 蛇头按当前方向前进一格
    if direction == "up":
        head.sety(head.ycor() + 20)
    elif direction == "down":
        head.sety(head.ycor() - 20)
    elif direction == "left":
        head.setx(head.xcor() - 20)
    else:
        head.setx(head.xcor() + 20)

    # 吃到果子：蛇头和果子距离小于 20
    if head.distance(food) < 20:
        drop_food()                # 换一颗新果子
        seg = turtle.Turtle()      # 长出一节新身体
        seg.shape("square")
        seg.color("green")
        seg.penup()
        seg.speed(0)
        seg.goto(tail_pos)         # 新身体长在尾巴原来的位置
        snake.append(seg)          # 装进身体列表
        score += 1
        show_score()

    if abs(head.xcor()) > 280 or abs(head.ycor()) > 280:
        game_over()                # 撞墙啦
    elif any(head.distance(s) < 18 for s in snake[1:]):
        game_over()                # 咬到自己啦（any：只要有一节碰到就成立）

    win.update()                   # 刷新画面
    win.ontimer(move, 120)         # 每 120 毫秒走一步

# ---------- 绑定键盘，开始游戏 ----------
win.listen()
win.onkeypress(go_up, "Up")
win.onkeypress(go_down, "Down")
win.onkeypress(go_left, "Left")
win.onkeypress(go_right, "Right")

show_score()
move()                             # 启动！
win.mainloop()
