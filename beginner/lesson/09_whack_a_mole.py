# ============================================================
# 第 9 课：打地鼠
# 知识点：鼠标点击事件 onclick、倒计时、随机跳位置
# 玩法：地鼠从洞里钻出来，用鼠标点它！30 秒看你能打中几只！
# 课堂挑战：让地鼠越跳越快（700 毫秒慢慢变小）；或加一只得 3 分的"金地鼠"
# ============================================================

import turtle                      # 海龟画图库
import random                      # 随机数库

# ---------- 搭建舞台 ----------
win = turtle.Screen()              # 游戏窗口
win.setup(640, 640)                # 640×640
win.bgcolor("#8fd16a")             # 草地绿
win.title("打地鼠")
win.tracer(0)                      # 手动刷新

# ---------- 9 个洞 ----------
holes = []                         # 列表：9 个洞口的坐标
for y in [140, -20, -180]:         # 3 行
    for x in [-160, 0, 160]:       # 3 列
        holes.append((x, y))       # 把坐标装进列表

digger = turtle.Turtle()           # 专门画洞的笔
digger.hideturtle()
digger.penup()
for x, y in holes:                 # 挨个洞口画圆
    digger.goto(x, y - 15)
    digger.dot(90, "#5d4037")      # 棕色的洞

# ---------- 地鼠 ----------
mole = turtle.Turtle()
mole.shape("circle")               # 圆圆的地鼠
mole.color("#a1887f")              # 地鼠棕
mole.shapesize(3, 3)               # 放大 3 倍（宽和高都要给）
mole.penup()

# ---------- 计分和倒计时 ----------
score = 0                          # 打中的只数
left_time = 30                     # 剩余 30 秒

pen = turtle.Turtle()              # 写字的笔
pen.hideturtle()
pen.penup()
pen.color("white")
pen.goto(-300, 285)

def show():                        # 刷新顶部的分数和时间
    pen.clear()
    pen.write(f"得分：{score}    ⏰ 剩余：{left_time} 秒", font=("Arial", 18, "bold"))

# ---------- 地鼠跳动 ----------
def move_mole():
    mole.goto(random.choice(holes))    # 随机跳到一个洞口
    if left_time > 0:
        win.ontimer(move_mole, 700)    # 每 0.7 秒跳一次

# ---------- 鼠标点击 ----------
def hit(x, y):                     # 点中地鼠时调用（x, y 是鼠标位置，这里用不上）
    global score
    if left_time <= 0:             # 时间到了就不算了
        return
    score += 1                     # 得 1 分
    show()                         # 更新分数
    mole.goto(random.choice(holes))  # 被点中，地鼠立刻跳走

mole.onclick(hit)                  # 鼠标点击地鼠 → 自动调用 hit

# ---------- 倒计时 ----------
def countdown():
    global left_time
    left_time -= 1                 # 时间减 1 秒
    show()                         # 更新显示
    if left_time > 0:
        win.ontimer(countdown, 1000)   # 1 秒后再减
    else:
        mole.hideturtle()          # 时间到，地鼠回家
        pen.clear()
        pen.goto(0, 0)
        pen.write(f"时间到！你打到 {score} 只地鼠！",
                  align="center", font=("Arial", 24, "bold"))

# ---------- 开始游戏 ----------
show()
move_mole()                        # 地鼠开始跳
countdown()                        # 倒计时开始
win.mainloop()                     # 窗口保持打开
