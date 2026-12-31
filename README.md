# My Book of Answers · 个人定制版《答案之书》Skill

> 把你自己在日记、笔记、复盘或聊天里**真实说过的话**，经过「三票否决红线 + 四维 20 分评分系统 + 四类签型配比」筛选，装订成一本**属于你的精装《答案之书》**，并导出为**单个零依赖、可离线打开、可直接发给朋友的 HTML 文件**。

---

## ✨ 为什么做这个 Skill？

市面上的《答案之书》千篇一律，但如果每一页翻出来的，都是**过去某个瞬间你自己亲口说过的话**——那种在迷茫时被“过去的自己”轻轻接住的感觉，完全不一样。

本 Skill 把整套筛选审美与制作流程沉淀为可复用的 AI Agent Skill：

- **100% 真实原话**：只采本人发出的文字，严禁杜撰、严禁混入书摘/小说台词/AI 鸡汤；支持「原汁原味」或「极轻去口水词顺句」两档保真度。
- **内置三层质量评分漏斗**：
  1. **3 条一票否决红线**：非本人发出、含隐私人名、被单一生活琐事绑死 → 直接淘汰；
  2. **四维 20 分打分系统**（去语境独立性 / 万用投射力 / 活人感与锋芒 / 停顿与回味感，≥ 15 分入选）；
  3. **四类签型均衡配比**：行动签（推一把）× 刹车签（慢下来）× 松绑签（给宽慰）× 视角签（换角度）。
- **自定义书名与封面**：支持 `「{名字}的答案之书」`（如 `阿宁的答案之书`），或留空为纯粹的 `《答案之书》`；内置 3 套典藏封面色调（`navy` 午夜蓝烫金 / `burgundy` 复古暗酒红 / `linen` 温润棉麻）。
- **单文件离线 HTML 交付**：
  - 3D 精装硬壳 180° 翻开与合上动效
  - 字真正“印”在翻动纸页上的双跨页物理翻页 + 纸张翻页音效
  - 默认隐藏的「出处」小开关（点开可看这句话原本出自哪天、哪里）
  - **书页分享预览弹窗**：支持切换是否附带出处，**桌面端一键复制高清图片（可直接 Ctrl+V 粘贴到微信/飞书）**、下载 900×1200 高清 PNG 卡片或复制文字。

---

## 📦 目录结构

```text
my-book-of-answers/
├── SKILL.md                    # Agent Skill 主规范（含三层评分漏斗与完整 6 步工作流）
├── scripts/
│   └── build_book_html.py      # 零依赖 Python 打包脚本（JSON -> 单文件离线 HTML）
├── assets/
│   └── sample-quotes.json      # 示例原话库格式
├── README.md
└── LICENSE
```

---

## 🚀 快速使用

### 方式一：作为 AI Agent Skill 使用（推荐）
将本目录复制到你的 Agent Skills 目录（兼容 Claude Code / Cursor / Antigravity / OpenClaw 等）：

```bash
# 例如放到通用本地 Skills 目录
git clone https://github.com/Acksning/my-book-of-answers.git ~/.agents/skills/my-book-of-answers
```

然后直接对你的 AI 助手说：
> 「帮我用我的 Obsidian 日记 / 微信聊天记录，做一本属于 XX 的答案之书。」

Agent 会自动按 `SKILL.md` 的 6 步流程采集、打分筛选、先交给你过目确认，再一键导出可分享的单文件 HTML。

### 方式二：直接运行脚本生成单文件 HTML
只需 Python 3（无需安装任何第三方包）：

```bash
python scripts/build_book_html.py \
  --input assets/sample-quotes.json \
  --owner "阿宁" \
  --theme navy \
  --output "阿宁的答案之书.html"
```

| 参数 | 说明 | 可选值 |
| :--- | :--- | :--- |
| `--input` | 原话库 JSON 文件路径（必填） | 数组，每项含 `page`、`text`、`source` |
| `--owner` | 封面定制名字（可选，留空为纯《答案之书》） | 任意名字，如 `阿宁` |
| `--theme` | 精装封面风格（默认 `navy`） | `navy` / `burgundy` / `linen` |
| `--output` | 输出的独立 HTML 文件路径（必填） | 如 `我的答案之书.html` |

---

## 📄 License

MIT © [Acksning](https://github.com/Acksning)
