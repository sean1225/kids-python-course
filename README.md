# 🐢 少儿 Python 编程课程（长期项目）

面向零基础少儿的 Python 课程，按难度分为三个阶段，每阶段都有
**门户页（index.html）+ 教学课程（lesson/）+ 学生作品（work/）**。

## 目录结构

```
lessions/
├── index.html              # 🌐 总门户：选择学习阶段（tools/build_index.py 生成）
│
├── beginner/               # 🌱 入门篇（已上线）
│   ├── index.html          #    入门篇门户：课程与案例索引
│   ├── lesson/             #    教学课程（html 课件 + 案例 py + 预览图）
│   │   ├── python_syntax.html      # 语法魔法学院（9 个互动关卡）
│   │   ├── turtle_intro.html       # 海龟画图乐园（6 个互动关卡）
│   │   ├── 01_rainbow_spiral.py … 06_catch_ball.py   # 6 个逐行注释案例
│   │   └── previews/               # 案例效果图 + gallery.html 画廊
│   ├── work/               #    学生作品（.py）
│   └── README.md           #    入门篇教案
│
├── intermediate/           # 🚀 中级篇（筹备中：数据结构/函数进阶/文件异常/综合游戏）
│   ├── index.html
│   ├── lesson/
│   └── work/
│
├── advanced/               # 🏆 高级篇（筹备中：面向对象/算法/pygame/项目实战）
│   ├── index.html
│   ├── lesson/
│   └── work/
│
└── tools/                  # 🔧 备课工具
    ├── turtlish.py         #    迷你 turtle 渲染器（无窗口出效果图）
    ├── render.py           #    python3 tools/render.py 案例.py 输出.svg
    └── build_index.py      #    python3 tools/build_index.py 重新生成全部门户
```

## 云端发布

全部为静态文件、相对路径，把整个目录上传到任意静态托管
（Cloudflare Pages / GitHub Pages / Netlify / OSS 静态网站等），
访问 `index.html` 即可。

## 新增一节课/一个案例的流程

1. 把课件 html 放入对应级别的 `lesson/`
2. 案例：`.py` 放 `lesson/`，效果图放 `lesson/previews/`
   （效果图可用 `python3 tools/render.py 案例.py out.svg` + `qlmanage -t -s 800 out.svg` 生成）
3. 在 `tools/build_index.py` 的 `CASES` / `COURSEWARE` 里登记一条
4. 运行 `python3 tools/build_index.py` 重新生成门户
