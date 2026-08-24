"""build_index.py —— 生成课程门户

生成 4 个页面（全部静态、相对路径、可直接上传云端）：
  index.html                根门户：入门 / 中级 / 高级 级别选择
  beginner/index.html       入门篇门户：互动课件 + 案例索引
  intermediate/index.html   中级篇门户（筹备中占位）
  advanced/index.html       高级篇门户（筹备中占位）

新增案例时：往 CASES["beginner"] 加一条，把 .py 和预览图放进
beginner/lesson/ 与 beginner/lesson/previews/，再运行本脚本即可。

用法: python3 tools/build_index.py
"""
import html
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))

LEVELS = [
    {
        "slug": "beginner", "name": "入门篇", "emoji": "🌱", "cls": "b1",
        "tagline": "从零基础到写出自己的小游戏",
        "desc": "互动课件边玩边学，6 个 Turtle 案例逐行注释，建立编程直觉。",
        "status": "open",
    },
    {
        "slug": "intermediate", "name": "中级篇", "emoji": "🚀", "cls": "b2",
        "tagline": "数据结构与综合项目",
        "desc": "列表/字典/字符串进阶、函数进阶、文件与异常、模块与第三方库、Turtle 综合游戏项目。",
        "status": "soon",
    },
    {
        "slug": "advanced", "name": "高级篇", "emoji": "🏆", "cls": "b3",
        "tagline": "算法思维与项目实战",
        "desc": "面向对象、算法入门（排序/查找/递归进阶）、pygame 游戏开发、数据处理、综合项目实战。",
        "status": "soon",
    },
]

COURSEWARE = {
    "beginner": [
        {
            "href": "lesson/setup_guide.html", "badge": "第 0 课 · 先学这个", "cls": "b1",
            "title": "🛠️ 环境搭建小助手",
            "feats": ["Mac / Windows 双平台安装图解",
                      "Thonny 安装包：本站直链 + 官网备用",
                      "界面认识 + 写出第一个程序",
                      "小海龟运行测试 + 家长 FAQ"],
            "btn": "开始搭建 →", "btncls": "turtle",
        },
        {
            "href": "lesson/python_syntax.html", "badge": "9 个关卡", "cls": "b4",
            "title": "🐍 Python 语法魔法学院",
            "feats": ["变量：输入名字年龄，代码实时变",
                      "运算符：苹果分组演示 // 和 %",
                      "if / elif / else：自己改条件，分支实时高亮",
                      "for / while：采蘑菇动画 + 充电竞猜游戏",
                      "列表 / 函数 / 猜数字综合游戏"],
            "btn": "开始上课 →", "btncls": "",
        },
        {
            "href": "lesson/turtle_intro.html", "badge": "6 个关卡", "cls": "b5",
            "title": "🐢 海龟画图乐园",
            "feats": ["按钮遥控器：点按钮自动生成代码",
                      "坐标寻宝：读懂 (x, y) 挖宝石",
                      "for 循环：多边形 / 五角星 / 彩虹螺旋",
                      "填色魔法：begin_fill “嘭”地填满",
                      "函数印章 + 随机烟花"],
            "btn": "开始上课 →", "btncls": "turtle",
        },
        {
            "href": "lesson/turtle_adventure.html", "badge": "第二弹 · 4 个关卡", "cls": "b3",
            "title": "🧭 海龟大冒险",
            "feats": ["⌨️ 键盘画板：方向键实时驾驶海龟作画",
                      "🏁 编程迷宫：先排好程序再一次运行",
                      "🎨 调色盘：RGB 三原色调出任意颜色",
                      "⭐ 北斗七星：按坐标给星星连线"],
            "btn": "开始冒险 →", "btncls": "turtle",
        },
    ],
}

CASES = {
    "beginner": [
        {
            "file": "01_rainbow_spiral.py", "img": "01_rainbow_spiral.gif",
            "title": "01 彩虹螺旋", "level": "⭐ 入门", "cls": "b1",
            "tags": ["for 循环", "列表", "取模 %", "变量递增"],
            "desc": "10 行代码画出炫酷螺旋，改一个角度数字图案就大变样，第一节课的成就感担当。",
            "challenge": "课堂挑战：把 59 改成 60 / 90 / 121，看看图案怎么变？",
        },
        {
            "file": "02_starry_sky.py", "img": "02_starry_sky.gif",
            "title": "02 梦幻星空", "level": "⭐ 入门", "cls": "b1",
            "tags": ["函数", "参数", "random", "坐标", "填充"],
            "desc": "把画星星封装成函数，再用随机数撒满天空，每次运行都不一样。",
            "challenge": "课堂挑战：画出你的星座，或加一栋亮灯的小房子。",
        },
        {
            "file": "03_spirograph.py", "img": "03_spirograph.gif",
            "title": "03 几何万花尺", "level": "⭐⭐ 进阶", "cls": "b2",
            "tags": ["循环嵌套", "角度均分", "数学对称"],
            "desc": "编程与数学的完美结合：为什么 18 个圆正好围成一圈？360÷18！",
            "challenge": "课堂挑战：把 18 改成 12 或 24，数一数花瓣数量怎么变？",
        },
        {
            "file": "04_my_house.py", "img": "04_my_house.gif",
            "title": "04 温馨小屋", "level": "⭐⭐ 进阶", "cls": "b2",
            "tags": ["函数拆解", "坐标规划", "自顶向下设计"],
            "desc": "大画面拆成小图形：长方形+三角形+圆形就够盖一栋房子，培养工程思维。",
            "challenge": "课堂挑战：加烟囱和炊烟，或画出门前的栅栏。",
        },
        {
            "file": "05_koch_snowflake.py", "img": "05_koch_snowflake.gif",
            "title": "05 递归雪花", "level": "⭐⭐⭐ 提高", "cls": "b3",
            "tags": ["递归", "分形", "指数增长"],
            "desc": "递归不再抽象：每条边里都藏着一模一样的自己，level+1 边数翻 4 倍。",
            "challenge": "课堂挑战：把 level 改成 2 或 4（别超过 4，不然要等很久哦）。",
        },
        {
            "file": "06_catch_ball.py", "img": "06_catch_ball.gif",
            "title": "06 接球大作战", "level": "⭐⭐⭐ 提高", "cls": "b3",
            "tags": ["键盘事件", "游戏循环", "碰撞检测", "计分"],
            "desc": "从画画升级到做游戏：键盘控制、游戏循环、碰撞检测，玩自己写的游戏！",
            "challenge": "课堂挑战：每得 5 分小球加速；或加 3 条生命值。",
        },
        {
            "file": "07_breakout.py", "img": "07_breakout.gif",
            "title": "07 打砖块", "level": "⭐⭐⭐ 提高", "cls": "b3",
            "tags": ["速度变量", "碰撞反弹", "列表管理砖块", "边界判断"],
            "desc": "经典街机游戏：小球飞来飞去，5 行彩色砖块一排排消失，全部打完就通关！",
            "challenge": "课堂挑战：小球每打 5 块砖就加速一点；或把砖块排成新图案。",
        },
        {
            "file": "08_snake.py", "img": "08_snake.gif",
            "title": "08 贪吃蛇", "level": "⭐⭐⭐ 提高", "cls": "b3",
            "tags": ["列表当身体", "方向状态", "撞墙/撞自己", "随机食物"],
            "desc": "用列表装下整条蛇的身体！吃果子变长，撞墙或咬到自己就重来。",
            "challenge": "课堂挑战：把 120 改小让蛇越来越快；或给四周画上围墙。",
        },
        {
            "file": "09_whack_a_mole.py", "img": "09_whack_a_mole.gif",
            "title": "09 打地鼠", "level": "⭐⭐⭐ 提高", "cls": "b3",
            "tags": ["鼠标点击事件", "倒计时", "随机跳位置"],
            "desc": "换个交互方式：这次用鼠标！地鼠随机钻出洞口，30 秒看你能点中几只。",
            "challenge": "课堂挑战：让地鼠越跳越快；或加一只得 3 分的金地鼠。",
        },
    ],
}

CSS = """
  * { box-sizing: border-box; }
  body {
    margin: 0; font-family: "PingFang SC", "Microsoft YaHei", sans-serif;
    background: linear-gradient(135deg, #fff9e6 0%, #e8f7ff 50%, #fde8ff 100%);
    color: #333;
  }
  .hero {
    text-align: center; padding: 56px 20px 40px;
    background: linear-gradient(135deg, #6c5ce7 0%, #00a8a8 100%);
    color: #fff;
  }
  .hero h1 { font-size: 40px; margin: 0 0 12px; }
  .hero p { font-size: 17px; opacity: .92; margin: 6px 0; }
  .hero .cta { margin-top: 26px; display: flex; gap: 16px; justify-content: center; flex-wrap: wrap; }
  .cta a {
    display: inline-block; background: #fff; color: #6c5ce7; font-weight: bold;
    font-size: 17px; padding: 14px 30px; border-radius: 999px; text-decoration: none;
    box-shadow: 0 6px 18px rgba(0,0,0,.18); transition: transform .15s;
  }
  .cta a:hover { transform: translateY(-3px) scale(1.04); }
  .cta a.turtle { color: #00a8a8; }
  .back { max-width: 1100px; margin: 18px auto 0; padding: 0 20px; font-size: 14px; }
  .back a { color: #6c5ce7; text-decoration: none; font-weight: bold; }
  .wrap { max-width: 1100px; margin: 0 auto; padding: 0 20px 60px; }
  h2.sec { font-size: 26px; margin: 44px 0 6px; }
  .sec-desc { color: #777; margin: 0 0 22px; font-size: 15px; }
  .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr)); gap: 22px; }
  .card {
    background: #fff; border-radius: 18px; overflow: hidden;
    box-shadow: 0 5px 18px rgba(0,0,0,.08); display: flex; flex-direction: column;
  }
  .card img { width: 100%; display: block; }
  .card .body { padding: 16px 20px 20px; display: flex; flex-direction: column; flex: 1; }
  .card h3 { margin: 0 0 6px; font-size: 20px; }
  .badge {
    display: inline-block; color: #fff; font-size: 12px; border-radius: 999px;
    padding: 2px 12px; margin-bottom: 8px; align-self: flex-start;
  }
  .b1 { background: #2ecc71; } .b2 { background: #f39c12; } .b3 { background: #e74c3c; }
  .b4 { background: #6c5ce7; } .b5 { background: #00a8a8; } .b6 { background: #b2bec3; }
  .tags { margin: 4px 0 10px; }
  .tag {
    display: inline-block; background: #ecf0f1; color: #34495e; font-size: 12px;
    border-radius: 6px; padding: 2px 8px; margin: 2px 4px 2px 0;
  }
  .card p { font-size: 14px; color: #555; line-height: 1.7; margin: 4px 0; }
  .challenge {
    background: #fffbe6; border-left: 4px solid #f1c40f; padding: 7px 12px;
    border-radius: 6px; font-size: 13px; color: #666; margin-top: 8px;
  }
  .feat { font-size: 14px; color: #555; line-height: 2; margin: 6px 0 12px; padding-left: 0; list-style: none; }
  .feat li::before { content: "✦ "; color: #6c5ce7; }
  .bigbtn {
    margin-top: auto; display: block; text-align: center; text-decoration: none;
    background: linear-gradient(135deg, #6c5ce7, #a29bfe); color: #fff;
    font-weight: bold; font-size: 16px; padding: 12px; border-radius: 12px;
    transition: transform .15s;
  }
  .bigbtn:hover { transform: scale(1.03); }
  .bigbtn.turtle { background: linear-gradient(135deg, #00a8a8, #55d8d8); }
  .bigbtn.gray { background: linear-gradient(135deg, #b2bec3, #dfe6e9); color: #fff; }
  details { margin-top: 10px; }
  summary {
    cursor: pointer; font-size: 14px; font-weight: bold; color: #6c5ce7;
    padding: 8px 0; user-select: none;
  }
  details pre {
    background: #2d2d3a; color: #f8f8f2; border-radius: 10px; padding: 14px 16px;
    font-family: Menlo, Consolas, monospace; font-size: 12.5px; line-height: 1.7;
    overflow-x: auto; max-height: 420px; overflow-y: auto; margin: 4px 0 0;
    white-space: pre;
  }
  .dl {
    display: inline-block; margin-top: 10px; font-size: 14px; color: #00a8a8;
    font-weight: bold; text-decoration: none;
  }
  .dl:hover { text-decoration: underline; }
  footer {
    text-align: center; color: #888; font-size: 13.5px; line-height: 2;
    padding: 30px 20px 46px;
  }
  footer code { background: #2d2d3a; color: #f1fa8c; border-radius: 6px; padding: 2px 8px; }
"""

CASE_CARD = """    <div class="card">
      <img src="lesson/previews/{img}" alt="{title}">
      <div class="body">
        <span class="badge {cls}">{level}</span>
        <h3>{title}</h3>
        <div class="tags">{tags}</div>
        <p>{desc}</p>
        <div class="challenge">{challenge}</div>
        <details>
          <summary>👀 查看完整代码（逐行注释）</summary>
          <pre>{code}</pre>
        </details>
        <a class="dl" href="lesson/{file}" download>⬇️ 下载 {file}</a>
      </div>
    </div>"""

COURSEWARE_CARD = """    <div class="card">
      <div class="body">
        <span class="badge {cls}">{badge}</span>
        <h3>{title}</h3>
        <ul class="feat">{feats}</ul>
        <a class="bigbtn {btncls}" href="{href}" target="_blank">{btn}</a>
      </div>
    </div>"""


def case_cards(level_slug):
    cards = []
    for c in CASES.get(level_slug, []):
        path = os.path.join(ROOT, level_slug, "lesson", c["file"])
        with open(path, encoding="utf-8") as f:
            code = html.escape(f.read().rstrip())
        c = dict(c)
        tags = "".join('<span class="tag">%s</span>' % t for t in c.pop("tags"))
        cards.append(CASE_CARD.format(code=code, tags=tags, **c))
    return "\n".join(cards)


def courseware_cards(level_slug):
    cards = []
    for w in COURSEWARE.get(level_slug, []):
        w = dict(w)
        feats = "".join("<li>%s</li>" % f for f in w.pop("feats"))
        cards.append(COURSEWARE_CARD.format(feats=feats, **w))
    return "\n".join(cards)


def level_page(lv):
    """生成某个级别的门户页"""
    sections = []
    if COURSEWARE.get(lv["slug"]):
        sections.append("""
  <h2 class="sec">🎮 互动课件（浏览器直接玩）</h2>
  <p class="sec-desc">不用安装任何东西，点开就能上课。每个语法点都是可操作的小实验。</p>
  <div class="grid">
%s
  </div>""" % courseware_cards(lv["slug"]))
    if CASES.get(lv["slug"]):
        sections.append("""
  <h2 class="sec">🐍 Python 实战案例（难度递进）</h2>
  <p class="sec-desc">真实 Python 代码，每一行都有注释。下载后用 <b>python3 文件名</b> 即可运行（需安装 python.org 官方 Python，自带 turtle）。</p>
  <div class="grid">
%s
  </div>""" % case_cards(lv["slug"]))
    if not sections:
        sections.append("""
  <h2 class="sec">🚧 课程筹备中</h2>
  <p class="sec-desc">这一篇正在备课，先看看规划内容吧：</p>
  <div class="grid">
    <div class="card">
      <div class="body">
        <span class="badge b6">筹备中</span>
        <h3>%s %s · %s</h3>
        <p>%s</p>
        <a class="bigbtn gray" href="../beginner/index.html">先去入门篇看看 →</a>
      </div>
    </div>
  </div>""" % (lv["emoji"], lv["name"], lv["tagline"], lv["desc"]))
    first_case = CASES.get(lv["slug"], [{}])[0].get("file", "")
    footer_cmd = "python3 lesson/%s" % first_case if first_case else "python3 你的程序.py"
    return """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>少儿编程乐园 · %(name)s</title>
<style>%(css)s</style>
</head>
<body>

<div class="hero">
  <h1>%(emoji)s 少儿编程乐园 · %(name)s</h1>
  <p>%(tagline)s</p>
  <p>%(desc)s</p>
</div>

<nav class="back">🏠 <a href="../index.html">← 返回总门户（选择级别）</a></nav>

<div class="wrap">
%(sections)s
</div>

<footer>
  🐢 少儿编程乐园 · %(name)s<br>
  本地运行案例：<code>%(footer_cmd)s</code>（推荐 python.org 官方安装包，自带 tkinter）<br>
  Made with ❤️ for young coders
</footer>

</body>
</html>
""" % {"name": lv["name"], "emoji": lv["emoji"], "tagline": lv["tagline"],
       "desc": lv["desc"], "css": CSS, "sections": "\n".join(sections),
       "footer_cmd": footer_cmd}


def root_page():
    cards = []
    for lv in LEVELS:
        if lv["status"] == "open":
            badge = '<span class="badge %s">已上线</span>' % lv["cls"]
            btn = '<a class="bigbtn" href="%s/index.html">进入 %s →</a>' % (lv["slug"], lv["name"])
        else:
            badge = '<span class="badge b6">筹备中</span>'
            btn = '<a class="bigbtn gray" href="%s/index.html">看看规划 →</a>' % lv["slug"]
        cards.append("""    <div class="card">
      <div class="body">
        %s
        <h3>%s %s</h3>
        <p><b>%s</b></p>
        <p>%s</p>
        %s
      </div>
    </div>""" % (badge, lv["emoji"], lv["name"], lv["tagline"], lv["desc"], btn))
    return """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>少儿编程乐园</title>
<style>%s</style>
</head>
<body>

<div class="hero">
  <h1>🐢 少儿编程乐园</h1>
  <p>从零基础到项目实战的 Python 进阶之路</p>
  <p>互动课件 + 梯度案例 + 学生作品，边玩边学</p>
</div>

<div class="wrap">
  <h2 class="sec">📚 选择学习阶段</h2>
  <p class="sec-desc">按级别循序渐进：每一篇都有课程索引，学完再进入下一篇。</p>
  <div class="grid">
%s
  </div>
</div>

<footer>
  🐢 少儿编程乐园 · 用好奇心学编程<br>
  Made with ❤️ for young coders
</footer>

</body>
</html>
""" % (CSS, "\n".join(cards))


def main():
    targets = {os.path.join(ROOT, "index.html"): root_page()}
    for lv in LEVELS:
        targets[os.path.join(ROOT, lv["slug"], "index.html")] = level_page(lv)
    for path, content in targets.items():
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print("generated:", os.path.relpath(path, ROOT))


if __name__ == "__main__":
    main()
