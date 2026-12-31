# My Book of Answers · 个人定制版《答案之书》Skill

<p align="center">
  <a href="#中文介绍">中文</a> · <a href="#english">English</a>
</p>

---

<a id="中文介绍"></a>

## 中文介绍

> **零打断、一键直出**：装好这个 Skill，对你的 AI 助手说一句「帮我生成我的答案之书」，它就会自动从你的日记、笔记或微信记录里捞出你**真实说过的话**，后台静默完成质量评分筛选，直接交付一个**可离线双击打开、可直接发给朋友玩的精装《答案之书》单文件 HTML**。

### ✨ 设计理念：先拿到好玩的成品，再按需微调

很多 Skill 一上来就抛出一堆问卷盘问，中途还要让用户逐行审批几十句清单——大多数人还没看到成品就关掉了。

这个 Skill 反过来设计：
- **开箱即最佳品味**：默认采用传统午夜蓝烫金硬壳封面 +「轻量去口水词顺句」+ 三层质量评分漏斗，不中途打断用户，直接交付高完成度成品；
- **玩完随时可定制**：拿到书翻几页之后，如果你想换封面颜色（暗酒红 / 温润棉麻）、改书名、改成一字不改原话，或者查看完整句库删改某几页，直接对 Agent 说一声即可。

### 🎯 核心特性

- **100% 真实原话**：严格只采本人发出的内容，自动过滤书摘、小说台词、他人发言与 AI 生成文案。
- **后台静默三层评分漏斗**：
  1. **3 条一票否决红线**：非本人发出、含隐私人名、被单一生活琐事绑死 → 直接淘汰；
  2. **四维 20 分质量评分**（去语境独立性 / 万用投射力 / 活人感与锋芒 / 停顿与回味感，≥ 15 分入选）；
  3. **四类签型均衡配比**：行动签（推一把）× 刹车签（慢下来）× 松绑签（给宽慰）× 视角签（换角度）。
- **单文件离线精装 HTML 成品**：
  - 支持自定义名字（如 `阿宁的答案之书`），留空则为纯粹的 `答案之书`；
  - 3D 精装硬壳 180° 翻开与合上动效 + 字直接“印”在翻动纸页上的双跨页物理翻页 + 纸张翻页音效；
  - 角落默认隐藏的「出处」小开关（想看这句话原本出自哪天、哪里时再点开）；
  - **「分享这页」预览弹窗**：可切换卡片是否附带出处，支持桌面端**一键复制高清书页图（直接 Ctrl+V 粘贴到微信/飞书）**、下载 900×1200 高清 PNG 或复制文字。

### 🚀 快速开始

#### 方式一：作为 AI Agent Skill 安装（推荐）
兼容 Claude Code / Cursor / Antigravity / OpenClaw 等支持 `SKILL.md` 的 Agent：

```bash
git clone https://github.com/Acksning/my-book-of-answers.git ~/.agents/skills/my-book-of-answers
```

安装后直接对你的 Agent 说：
> **「帮我生成我的答案之书」**

Agent 会自动读取你授权的笔记/日记/聊天记录，静默筛选并直接交给你一个可以双击打开的 `.html` 成品文件。

#### 方式二：直接用命令行脚本打包 HTML
仅需 Python 3，零第三方依赖：

```bash
python scripts/build_book_html.py \
  --input assets/sample-quotes.json \
  --owner "阿宁" \
  --theme navy \
  --output "阿宁的答案之书.html"
```

| 参数 | 说明 | 默认 / 可选值 |
| :--- | :--- | :--- |
| `--input` | 原话库 JSON 文件路径（必填） | 含 `page`、`text`、`source` 的 JSON 数组 |
| `--owner` | 封面定制名字（可选） | 留空为纯《答案之书》，填 `阿宁` 则为《阿宁的答案之书》 |
| `--theme` | 精装封面色调（可选） | `navy`（默认午夜蓝） / `burgundy`（暗酒红） / `linen`（温润棉麻） |
| `--output` | 输出的单文件 HTML 路径（必填） | 如 `我的答案之书.html` |

---

<a id="english"></a>

## English

> **Zero-friction, one-click personal artifact**: Install this Agent Skill and tell your AI assistant *"Make my own Book of Answers"*. It silently mines **real sentences you have actually written or said** from your local notes, diaries, or self-sent chat messages, filters them through a built-in quality scoring funnel, and delivers a **single, offline-ready, shareable HTML hardcover Book of Answers** you can open and flip immediately.

### ✨ Philosophy: Opinionated Taste First, Customize Later

Most skills interrupt users with multi-step questionnaires and long approval tables before delivering anything tangible. This skill flips the experience:

- **Great defaults out of the box**: Classic midnight-navy & gold-foil hardcover, light oral-filler cleanup (keeping your authentic voice intact), and a silent 3-layer quality funnel—delivering a polished, playable HTML book in one shot.
- **Customize only when you want**: After flipping through your book, you can ask your agent anytime to switch cover themes (`navy` / `burgundy` / `linen`), customize the owner name, inspect/edit specific pages, or switch to strictly unedited verbatim mode.

### 🎯 Highlights

- **100% Real Self-Authored Quotes**: Strictly filters for your own words—automatically rejecting book excerpts, novel quotes, other people's messages, and AI-generated text.
- **Silent 3-Layer Quality Scoring Funnel**:
  1. **3 Hard Veto Rules**: Not self-authored, contains private names/sensitive info, or locked to a hyper-specific errand → dropped immediately.
  2. **4-Dimension 20-Point Rubric** (Standalone clarity / Universal resonance / Authentic human voice / Pause & reflection; ≥ 15 passes).
  3. **4-Archetype Balance**: Action (nudge forward) × Brake (slow down) × Relief (let go) × Perspective (reframe).
- **Standalone Offline HTML Deliverable (Zero External Dependencies)**:
  - Customizable book title (e.g., `Aning's Book of Answers` / `阿宁的答案之书`) or pure `The Book of Answers`.
  - 3D 180° hardcover opening & closing animation + true printed-on-paper page-flip physics + Web Audio paper-rustle sound.
  - Discreet hidden **Source** toggle (off by default to preserve whitespace & mystery).
  - **Share Card Preview Modal**: Preview a 900×1200 vintage book-page card, toggle whether to include the source date, **one-click Copy Image** (paste directly into WeChat / Slack / Lark on desktop), download PNG, or copy text.

### 🚀 Quick Start

#### Option 1: Install as an AI Agent Skill (Recommended)
Compatible with Claude Code, Cursor, Antigravity, OpenClaw, and other `SKILL.md`-compatible agents:

```bash
git clone https://github.com/Acksning/my-book-of-answers.git ~/.agents/skills/my-book-of-answers
```

Then simply tell your agent:
> **"Generate my own Book of Answers"** (or **"帮我生成我的答案之书"**)

#### Option 2: Run the Standalone HTML Builder Directly
Requires only Python 3 (zero third-party packages):

```bash
python scripts/build_book_html.py \
  --input assets/sample-quotes.json \
  --owner "Aning" \
  --theme navy \
  --output "my-book-of-answers.html"
```

| Flag | Description | Default / Options |
| :--- | :--- | :--- |
| `--input` | Path to quotes JSON file (required) | JSON array of `{ page, text, source }` |
| `--owner` | Custom owner name on cover (optional) | Empty for pure Book of Answers |
| `--theme` | Hardcover visual theme (optional) | `navy` (default) / `burgundy` / `linen` |
| `--output` | Output single-file HTML path (required) | e.g., `my-book-of-answers.html` |

---

## 📦 Repository Structure

```text
my-book-of-answers/
├── SKILL.md                    # Agent Skill specification (zero-friction defaults + 3-layer funnel)
├── scripts/
│   └── build_book_html.py      # Zero-dependency single-file HTML generator
├── assets/
│   └── sample-quotes.json      # Example quotes schema
├── README.md
└── LICENSE
```

## 📄 License

MIT © [Acksning](https://github.com/Acksning)
