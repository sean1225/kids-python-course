# ============================================================
# 第 6 课：接球大作战（小游戏）
# 知识点：键盘事件、定时器游戏循环、碰撞判断、全局变量计分
# 玩法：按键盘 ← → 移动挡板，接住下落的小球得 1 分！
# 课堂挑战：小球每得 5 分就下落得更快；或者记录 3 条生命值
# ============================================================

import turtle                      # 导入海龟画图库
import random                      # 导入随机数库，让小球从随机位置落下

# ---------- 搭建舞台 ----------
screen = turtle.Screen()           # 创建游戏窗口（我们的舞台）
screen.setup(640, 640)             # 窗口大小 640×640
screen.bgcolor("lightcyan")        # 背景色是浅浅的青色
screen.title("接球大作战")          # 窗口标题
screen.tracer(0)                   # 关闭自动刷新，改由我们手动控制（动画更流畅）

# ---------- 创建角色 ----------
paddle = turtle.Turtle()           # 新角色：挡板
paddle.shape("square")             # 外形是小方块
paddle.shapesize(1, 5)             # 把方块横向拉长 5 倍，变成一块挡板
paddle.fillcolor("tomato")         # 番茄红色
paddle.penup()                     # 游戏角色不需要画线，抬笔
paddle.goto(0, -260)               # 站到屏幕下方

ball = turtle.Turtle()             # 新角色：小球
ball.shape("circle")               # 圆形的小球
ball.fillcolor("orange")           # 橙色
ball.penup()                       # 抬笔

pen = turtle.Turtle()              # 新角色：专门写分数的笔
pen.hideturtle()                   # 它只写字，自己不露面
pen.penup()                        # 抬笔
pen.goto(-290, 280)                # 站到左上角

score = 0                          # 分数从 0 开始（这是一个全局变量）


# ---------- 功能函数 ----------
def move_left():                   # 按下 ← 键时会调用这个函数
    paddle.setx(max(paddle.xcor() - 40, -270))  # 左移 40 步，但不许跑出左边界


def move_right():                  # 按下 → 键时会调用这个函数
    paddle.setx(min(paddle.xcor() + 40, 270))   # 右移 40 步，但不许跑出右边界


def new_ball():                    # 换一个新小球
    ball.goto(random.randint(-280, 280), 300)   # 让它从顶部的随机位置落下


def show_score():                  # 刷新分数显示
    pen.clear()                    # 先擦掉旧分数
    pen.write(f"得分：{score}", font=("Arial", 18, "bold"))  # 写上新分数


def game_loop():                   # 游戏循环：每隔一小段时间自动跑一次
    global score                   # 声明：我要修改的是外面的 score 变量
    ball.sety(ball.ycor() - 8)     # 小球向下落 8 步
    if ball.ycor() < -245 and abs(ball.xcor() - paddle.xcor()) < 55:
        # ↑ 球到了挡板的高度，并且和挡板的左右距离小于 55：接住啦！
        score = score + 1          # 得 1 分
        show_score()               # 更新分数显示
        new_ball()                 # 换一个新球继续
    elif ball.ycor() < -320:       # 否则，如果小球掉出了屏幕底部
        new_ball()                 # 没接住，也换一个新球
    screen.update()                # 手动刷新一次画面
    screen.ontimer(game_loop, 30)  # 30 毫秒后再跑一次自己，游戏就这样一直进行


# ---------- 绑定键盘，开始游戏 ----------
screen.listen()                            # 让窗口竖起耳朵，监听键盘
screen.onkeypress(move_left, "Left")       # 按 ← 键就调用 move_left
screen.onkeypress(move_right, "Right")     # 按 → 键就调用 move_right

show_score()                         # 开局先显示"得分：0"
new_ball()                           # 第一个小球就位
game_loop()                          # 启动游戏循环！
screen.mainloop()                    # 让窗口保持打开，等待你的操作
