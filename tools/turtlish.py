"""turtlish —— 迷你 turtle 兼容渲染器（教师备课工具）

把海龟画图的轨迹记录成 SVG 文件，再借助 macOS 的 qlmanage 转成 PNG，
无需弹出窗口即可生成与真实 turtle 一致的案例预览图。
只覆盖课程案例用到的 API 子集，不能替代真正的 turtle 模块。
"""
import math
import os

_W, _H = 640, 640          # 画布尺寸（turtle 坐标系，中心为原点）
_bg = "white"              # 背景色
_colormode = 1.0
_pens = []                 # 所有画笔
_elems = []                # [[pen, svg片段], ...] 按绘制顺序
_timers = []               # ontimer 注册的回调
_keys = {}                 # onkey 注册的按键回调
_frames = None             # 逐帧捕获状态（生成 GIF 动图用）


def _frames_start(dirpath, every=1):
    """开启逐帧捕获：每新增 every 个绘图元素保存一帧 SVG"""
    global _frames
    os.makedirs(dirpath, exist_ok=True)
    _frames = {"dir": dirpath, "every": every, "idx": 0, "since": 0}


def _save_frame():
    if _frames is None:
        return
    _frames["idx"] += 1
    _save_svg(os.path.join(_frames["dir"], "f%04d.svg" % _frames["idx"]))


def _add_elem(pen, s):
    _elems.append([pen, s])
    if _frames:
        _frames["since"] += 1
        if _frames["since"] >= _frames["every"]:
            _frames["since"] = 0
            _save_frame()


def _rgb(c):
    if c is None:
        return "black"
    if isinstance(c, str):
        return c
    r, g, b = c
    if _colormode == 1.0 and all(0 <= v <= 1 for v in (r, g, b)):
        r, g, b = [round(v * 255) for v in (r, g, b)]
    return f"rgb({int(r)},{int(g)},{int(b)})"


def _xy(x, y):
    """turtle 坐标 -> SVG 坐标"""
    return (x + _W / 2, _H / 2 - y)


class Pen:
    def __init__(self, shape="classic"):
        self._x, self._y, self._h = 0.0, 0.0, 0.0
        self._isdown = True
        self._pc, self._fc = "black", "black"
        self._ps = 1.0
        self._filling = False
        self._fbuf = []
        self._visible = True
        self._shape = shape
        self._sw, self._sl = 1.0, 1.0
        self._touched = False
        _pens.append(self)

    # ---------- 移动 ----------
    def _go(self, nx, ny):
        self._touched = True
        if self._isdown:
            ax, ay = _xy(self._x, self._y)
            bx, by = _xy(nx, ny)
            _add_elem(self,
                f'<line x1="{ax:.1f}" y1="{ay:.1f}" x2="{bx:.1f}" y2="{by:.1f}" '
                f'stroke="{_rgb(self._pc)}" stroke-width="{self._ps}" stroke-linecap="round"/>')
        self._x, self._y = float(nx), float(ny)
        if self._filling:
            self._fbuf.append((self._x, self._y))

    def forward(self, d):
        self._go(self._x + d * math.cos(math.radians(self._h)),
                 self._y + d * math.sin(math.radians(self._h)))

    def backward(self, d):
        self.forward(-d)

    fd = forward
    back = bk = backward

    def goto(self, x, y=None):
        if y is None:
            x, y = x
        self._go(x, y)

    setpos = setposition = goto

    def setx(self, x):
        self._go(x, self._y)

    def sety(self, y):
        self._go(self._x, y)

    def home(self):
        self._go(0, 0)
        self._h = 0.0

    def left(self, a):
        self._h = (self._h + a) % 360
        self._touched = True

    lt = left

    def right(self, a):
        self._h = (self._h - a) % 360
        self._touched = True

    rt = right

    def setheading(self, h):
        self._h = h % 360
        self._touched = True

    seth = setheading

    def circle(self, radius, extent=None, steps=None):
        self._touched = True
        if extent is None:
            extent = 360.0
        if steps is None:
            steps = max(12, int(abs(extent) / 5) + 1)
        cx = self._x + radius * math.cos(math.radians(self._h + 90))
        cy = self._y + radius * math.sin(math.radians(self._h + 90))
        start = math.atan2(self._y - cy, self._x - cx)
        sweep = math.radians(extent if radius >= 0 else -extent)
        r = abs(radius)
        pts = [(cx + r * math.cos(start + sweep * i / steps),
                cy + r * math.sin(start + sweep * i / steps))
               for i in range(1, steps + 1)]
        if self._isdown:
            allpts = [(self._x, self._y)] + pts
            pp = " ".join(f"{sx:.1f},{sy:.1f}" for sx, sy in (_xy(x, y) for x, y in allpts))
            _add_elem(self,
                f'<polyline points="{pp}" fill="none" stroke="{_rgb(self._pc)}" '
                f'stroke-width="{self._ps}" stroke-linecap="round"/>')
        if self._filling:
            self._fbuf.extend(pts)
        self._x, self._y = pts[-1]
        self._h = (self._h + (extent if radius >= 0 else -extent)) % 360

    # ---------- 画笔状态 ----------
    def penup(self):
        self._isdown = False
        self._touched = True

    pu = up = penup

    def pendown(self):
        self._isdown = True
        self._touched = True

    pd = down = pendown

    def pencolor(self, *args):
        if not args:
            return self._pc
        self._pc = args[0] if len(args) == 1 else tuple(args)
        self._touched = True

    def fillcolor(self, *args):
        if not args:
            return self._fc
        self._fc = args[0] if len(args) == 1 else tuple(args)
        self._touched = True

    def color(self, *args):
        if not args:
            return (self._pc, self._fc)
        if len(args) == 1:
            self._pc = self._fc = args[0]
        else:
            self._pc, self._fc = args[0], args[1]
        self._touched = True

    def pensize(self, w=None):
        if w is None:
            return self._ps
        self._ps = float(w)

    width = pensize

    def begin_fill(self):
        self._filling = True
        self._fbuf = [(self._x, self._y)]

    def end_fill(self):
        if len(self._fbuf) > 2:
            pp = " ".join(f"{sx:.1f},{sy:.1f}" for sx, sy in (_xy(x, y) for x, y in self._fbuf))
            _add_elem(self, f'<polygon points="{pp}" fill="{_rgb(self._fc)}"/>')
        self._filling = False
        self._fbuf = []

    def dot(self, size=None, *color):
        self._touched = True
        if size is None:
            size = max(self._ps + 4, self._ps * 2)
        c = _rgb(color[0]) if color else _rgb(self._pc)
        sx, sy = _xy(self._x, self._y)
        _add_elem(self,
            f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="{size / 2:.1f}" fill="{c}"/>')

    def write(self, arg, move=False, align="left", font=("Arial", 8, "normal")):
        self._touched = True
        name, size, style = font
        sx, sy = _xy(self._x, self._y)
        anchor = {"left": "start", "center": "middle", "right": "end"}.get(align, "start")
        weight = "bold" if "bold" in str(style).lower() else "normal"
        text = str(arg).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        _add_elem(self,
            f'<text x="{sx:.1f}" y="{sy:.1f}" font-family="PingFang SC, Hiragino Sans GB, Arial" '
            f'font-size="{size * 1.35:.0f}" font-weight="{weight}" text-anchor="{anchor}" '
            f'fill="{_rgb(self._pc)}">{text}</text>')

    def clear(self):
        _elems[:] = [e for e in _elems if e[0] is not self]

    # ---------- 外观 ----------
    def hideturtle(self):
        self._visible = False

    ht = hideturtle

    def showturtle(self):
        self._visible = True

    st = showturtle

    def isvisible(self):
        return self._visible

    def shape(self, name=None):
        if name is None:
            return self._shape
        self._shape = name
        self._touched = True

    def shapesize(self, stretch_wid=None, stretch_len=None, outline=None):
        if stretch_wid is None and stretch_len is None:
            return (self._sw, self._sl, None)
        if stretch_wid is not None:
            self._sw = stretch_wid
        if stretch_len is not None:
            self._sl = stretch_len
        self._touched = True

    turtlesize = shapesize

    # ---------- 查询 ----------
    def pos(self):
        return (self._x, self._y)

    position = pos

    def xcor(self):
        return self._x

    def ycor(self):
        return self._y

    def heading(self):
        return self._h

    def distance(self, x, y=None):
        if y is None:
            if isinstance(x, Pen):
                x, y = x._x, x._y
            else:
                x, y = x
        return math.hypot(x - self._x, y - self._y)

    def towards(self, x, y=None):
        if y is None:
            if isinstance(x, Pen):
                x, y = x._x, x._y
            else:
                x, y = x
        return (math.degrees(math.atan2(y - self._y, x - self._x)) - self._h) % 360

    # ---------- 无操作（动画/交互相关，预览时忽略） ----------
    def speed(self, s=None):
        return None

    def stamp(self):
        return 1

    def undo(self):
        pass

    def onclick(self, fn, btn=1, add=None):
        pass

    def settiltangle(self, a):
        pass

    def resizemode(self, m):
        pass


class _Screen:
    def setup(self, width=None, height=None, startx=None, starty=None):
        global _W, _H
        if width:
            _W = int(width)
        if height:
            _H = int(height)

    def bgcolor(self, c):
        global _bg
        _bg = c

    def title(self, t):
        pass

    def tracer(self, n=None, delay=None):
        pass

    def delay(self, d=None):
        pass

    def update(self):
        pass

    def listen(self, xdummy=None, ydummy=None):
        pass

    def onkey(self, fn, key):
        _keys[key] = fn

    onkeyrelease = onkeypress = onkey

    def ontimer(self, fn, t=0):
        _timers.append(fn)

    def mainloop(self):
        pass

    done = mainloop

    def exitonclick(self):
        pass

    def bye(self):
        pass

    def colormode(self, m=None):
        global _colormode
        if m is None:
            return _colormode
        _colormode = m

    def window_width(self):
        return _W

    def window_height(self):
        return _H

    def screensize(self, w=None, h=None):
        return (_W, _H)

    def bgpic(self, p=None):
        pass

    def clear(self):
        _elems[:] = []


_screen = _Screen()
_default = Pen()


def Screen():
    return _screen


def getscreen():
    return _screen


Turtle = Pen
RawTurtle = Pen


# ---------- 模块级函数（代理默认画笔/屏幕） ----------
def forward(d): _default.forward(d)
def backward(d): _default.backward(d)
fd = forward
back = bk = backward
def right(a): _default.right(a)
rt = right
def left(a): _default.left(a)
lt = left
def goto(x, y=None): _default.goto(x, y)
setpos = setposition = goto
def setx(x): _default.setx(x)
def sety(y): _default.sety(y)
def setheading(h): _default.setheading(h)
seth = setheading
def home(): _default.home()
def circle(radius, extent=None, steps=None): _default.circle(radius, extent, steps)
def dot(size=None, *color): _default.dot(size, *color)
def penup(): _default.penup()
pu = up = penup
def pendown(): _default.pendown()
pd = down = pendown
def pensize(w=None): return _default.pensize(w)
width = pensize
def pencolor(*args): return _default.pencolor(*args)
def fillcolor(*args): return _default.fillcolor(*args)
def color(*args): return _default.color(*args)
def begin_fill(): _default.begin_fill()
def end_fill(): _default.end_fill()
def write(arg, move=False, align="left", font=("Arial", 8, "normal")):
    return _default.write(arg, move, align, font)
def clear(): _default.clear()
def hideturtle(): _default.hideturtle()
ht = hideturtle
def showturtle(): _default.showturtle()
st = showturtle
def isvisible(): return _default.isvisible()
def shape(name=None): return _default.shape(name)
def shapesize(a=None, b=None, c=None): return _default.shapesize(a, b, c)
turtlesize = shapesize
def pos(): return _default.pos()
position = pos
def xcor(): return _default.xcor()
def ycor(): return _default.ycor()
def heading(): return _default.heading()
def distance(x, y=None): return _default.distance(x, y)
def towards(x, y=None): return _default.towards(x, y)
def speed(s=None): return None
def stamp(): return 1
def undo(): pass


# 屏幕级
def setup(width=None, height=None, startx=None, starty=None):
    _screen.setup(width, height, startx, starty)
def bgcolor(c): _screen.bgcolor(c)
def title(t): pass
def tracer(n=None, delay=None): pass
def delay(d=None): pass
def update(): pass
def listen(x=None, y=None): pass
def onkey(fn, key): _screen.onkey(fn, key)
onkeypress = onkeyrelease = onkey
def ontimer(fn, t=0): _screen.ontimer(fn, t)
def mainloop(): pass
done = mainloop
def exitonclick(): pass
def bye(): pass
def colormode(m=None): return _screen.colormode(m)


# ---------- 预览驱动接口 ----------
def _tick(n=1):
    global _timers
    for _ in range(n):
        pending, _timers = _timers, []
        for fn in pending:
            fn()


def _press(key):
    if key in _keys:
        _keys[key]()


def _marker(p):
    fill = _rgb(p._fc)
    sx, sy = _xy(p._x, p._y)
    if p._shape == "circle":
        return (f'<ellipse cx="{sx:.1f}" cy="{sy:.1f}" rx="{10 * p._sl:.1f}" ry="{10 * p._sw:.1f}" '
                f'fill="{fill}" stroke="gray"/>')
    if p._shape == "square":
        w, h = 20 * p._sl, 20 * p._sw
        return (f'<rect x="{sx - w / 2:.1f}" y="{sy - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" '
                f'fill="{fill}" transform="rotate({-p._h:.1f} {sx:.1f} {sy:.1f})"/>')
    pts = [(14, 0), (-8, 8), (-4, 0), (-8, -8)]
    rot = math.radians(p._h)
    pp = []
    for px, py in pts:
        rx = px * math.cos(rot) - py * math.sin(rot)
        ry = px * math.sin(rot) + py * math.cos(rot)
        X, Y = _xy(p._x + rx, p._y + ry)
        pp.append(f"{X:.1f},{Y:.1f}")
    joined = " ".join(pp)
    return f'<polygon points="{joined}" fill="{fill}"/>'


def _save_svg(path):
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{_W}" height="{_H}" '
             f'viewBox="0 0 {_W} {_H}">',
             f'<rect width="{_W}" height="{_H}" fill="{_rgb(_bg)}"/>']
    parts += [s for _, s in _elems]
    for p in _pens:
        if p._visible and p._touched:
            parts.append(_marker(p))
    parts.append("</svg>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(parts))
