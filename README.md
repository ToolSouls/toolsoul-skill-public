# 器灵AI开放平台开源 Skills

> 由 [器灵AI开放平台](https://toolsoul.daniu7.cn/?utm_source=github&utm_medium=repo_readme&utm_campaign=skills-public)（ToolSouls）维护。

面向 AI Agent 与内容创作者的开源技能库。这里既有公众号深度写作与微信排版能力，也提供中文文章去 AI 味、热点榜单查询、短视频素材解析和多平台视频文案提取等器灵 API 工作流。

本仓库提供以下可独立使用的 Skills：

- **公众号深度写作**：从素材核验、标题策划、正文写作、去 AI 味，到配图、封面、排版和草稿确认。
- **公众号自动排版**：把 Markdown、Word、PDF 或纯文本转换成可直接粘贴到微信公众号编辑器的 HTML。
- **器灵 API Skills**：为器灵 API 目录中的 21 个接口各提供一个最佳版本，直接覆盖热点查询、爆款研究、素材下载、视频转写和文章改写。

适合用于公众号文章创作、AI 写作工作流、微信排版、文章去 AI 味、知乎和微博热搜、跨平台爆款榜、公众号与小红书内容研究、抖音热门视频分析、短视频下载、B站/抖音/快手/视频号/小红书文案提取、Markdown 转公众号 HTML、Word/PDF 转公众号、封面与配图等场景。

官网：[器灵AI开放平台官网](https://toolsoul.daniu7.cn/?utm_source=github&utm_medium=repo_readme&utm_campaign=skills-public) · [API Skills 文档](https://toolsoul.daniu7.cn/apis?utm_source=github&utm_medium=repo_readme&utm_campaign=skills-public)

---

## 包含的 Skills

| Skill | 目录 | 主要能力 | 调用名 |
| --- | --- | --- | --- |
| 器灵AI开放平台公众号深度写作 | [`wechat-article-workflow`](./wechat-article-workflow/) | 选题、素材整理、标题、写作、去 AI 味、配图、封面、预览、草稿确认 | `$wechat-article-workflow` |
| 器灵AI开放平台公众号排版 | [`gzh-paiban-skill`](./gzh-paiban-skill/) | Markdown/Word/PDF/纯文本转公众号 HTML、自动排版、主题组件、自定义主题 | `$gzh-paiban-skill` |
| 器灵AI开放平台 API Skills | [21 个独立目录](./qiling-api-skills.json) | 文章去 AI 味、热点榜单、爆款研究、短视频下载、视频文案提取 | `$qiling-*` |

---

## 核心能力

### 1. 公众号文章写作

- 从热点、文章链接、TXT、Word 或已有草稿中提炼核心事实。
- 生成适配公众号读者和账号定位的标题与文章结构。
- 保留原文事实、数字、人名和事件顺序，减少无依据扩写。
- 提供去 AI 味处理规则，减少模板化排比、空泛金句和翻译腔。
- 输出配图提示词，并优先使用宿主提供的器灵AI图像能力。
- 生成公众号封面、微信兼容 HTML 和发布前预览。
- 支持推送公众号草稿箱前的内容检查和复盘。

### 2. 公众号自动排版

- 支持 Markdown、Word（`.docx`）、PDF、纯文本和网页文本。
- 自动识别文章结构并推荐主题。
- 内置 8 套公众号视觉主题，覆盖科技、数据、观点、教程、生活方式和案例复盘。
- 按教程、观点、清单、测评、案例、人物、报告、随笔等文章类型选择不同布局配方。
- 根据文章标题生成稳定的单篇布局变化，让同一主题下每篇文章也不完全相同。
- 生成纯内联样式的微信兼容 HTML。
- 自动补全 `<span leaf="">`，减少粘贴公众号后样式丢失。
- 内置 HTML 合规校验、组件反模式检查和预览复制页面。
- 支持按描述或参考图生成新的自定义主题。

---

## 器灵 API Skills

仓库根目录收录 **21 个独立 Agent Skill 目录**，一个接口对应一个最佳版本。每个目录都可单独安装、单独打包和单独更新。标题采用多关键词布局，内容按功能、场景、结果和上手教程组织，避免重复上传相似版本。

覆盖范围：

- 中文文章去 AI 味、热点信息整理
- 抖音、快手、B站、视频号、小红书视频文案提取
- 知乎、微博、多平台热点榜
- 小红书每日、七日、黑马爆款榜
- 抖音每日、七日点赞飙升榜和热门作品榜
- 公众号阅读增长、原创爆款和 10W+ 文章研究
- 短视频、图文和公开媒体链接解析

所有 Skill 都使用真实器灵 API 工作流，支持凭据保护、异步任务恢复和避免重复提交。注册器灵账号即可领取免费试用次数，具体权益以器灵账户页为准。

### 创作效率

| Skill | 介绍 | 独立目录 |
|---|---|---|
| 中文文章去AI味｜降AI痕迹｜公众号文案改写 · 器灵AI | 为已有中文文章降低机械感，保留原文段落和换行，适合公众号、博客与营销文案。 | [qiling-humanize-chinese](./qiling-humanize-chinese/) |
| 热点信息扩充｜选题调研｜新闻来源汇总 · 器灵AI | 按主题整理近期公开信息，返回去重后的热点概览、关键要点和来源。 | [qiling-hot-news-research](./qiling-hot-news-research/) |

### 视频下载

| Skill | 介绍 | 独立目录 |
|---|---|---|
| 短视频下载器｜抖音视频解析｜小红书图文下载 · 器灵AI | 解析公开短视频或图文链接，返回媒体直链、图片链接、封面和标题。 | [qiling-short-video-downloader](./qiling-short-video-downloader/) |

### 爆款内容

| Skill | 介绍 | 独立目录 |
|---|---|---|
| 知乎热搜查询｜知乎热点榜｜选题灵感 · 器灵AI | 获取知乎当前搜索热点和榜单，把热搜快速转成文章或回答选题。 | [qiling-zhihu-hot-search](./qiling-zhihu-hot-search/) |
| 微博热搜查询｜微博实时热榜｜社媒选题 · 器灵AI | 获取微博实时热搜、热度和话题线索，适合新闻观察与社媒选题。 | [qiling-weibo-hot-search](./qiling-weibo-hot-search/) |
| 跨平台热点榜｜全网热搜查询｜多平台选题 · 器灵AI | 按平台和日期查询八个平台热点，快速比较跨平台公共话题。 | [qiling-cross-platform-hot-rank](./qiling-cross-platform-hot-rank/) |
| 公众号阅读增长榜｜公众号爆文查询｜选题分析 · 器灵AI | 按日期查询公众号阅读增长榜，发现近期表现突出的文章和账号。 | [qiling-wechat-reading-growth-rank](./qiling-wechat-reading-growth-rank/) |
| 公众号原创爆款榜｜原创文章榜单｜爆款选题 · 器灵AI | 按分类和日期获取公众号原创爆款，用于选题拆解和内容研究。 | [qiling-wechat-original-viral-rank](./qiling-wechat-original-viral-rank/) |
| 公众号10W+文章｜十万加爆文库｜选题对标 · 器灵AI | 查找公众号十万加阅读文章，快速建立标题和内容对标样本。 | [qiling-wechat-10w-plus-articles](./qiling-wechat-10w-plus-articles/) |
| 小红书爆款笔记洞察｜小红书选题｜笔记互动分析 · 器灵AI | 按关键词、日期和互动数据研究爆款笔记，形成可执行选题线索。 | [qiling-xiaohongshu-viral-note-insights](./qiling-xiaohongshu-viral-note-insights/) |
| 小红书七日爆款榜｜小红书周榜｜爆款笔记 · 器灵AI | 查询近七日爆款笔记，用于周度内容复盘和下一轮选题。 | [qiling-xiaohongshu-weekly-viral-notes](./qiling-xiaohongshu-weekly-viral-notes/) |
| 小红书黑马爆文榜｜低粉爆文｜账号增长 · 器灵AI | 发现低粉账号的高表现笔记，研究冷启动和内容增长样本。 | [qiling-xiaohongshu-dark-horse-notes](./qiling-xiaohongshu-dark-horse-notes/) |
| 小红书每日爆款榜｜小红书日榜｜笔记选题 · 器灵AI | 按日期和分类查询每日爆款笔记，让选题会直接基于真实榜单。 | [qiling-xiaohongshu-daily-viral-notes](./qiling-xiaohongshu-daily-viral-notes/) |
| 抖音每日点赞飙升榜｜抖音日榜｜短视频选题 · 器灵AI | 查询每日点赞增速突出的作品，更早发现正在起量的短视频。 | [qiling-douyin-daily-like-surge](./qiling-douyin-daily-like-surge/) |
| 抖音七日点赞飙升榜｜抖音周榜｜短视频复盘 · 器灵AI | 查看七日点赞飙升作品，完成短视频周度复盘和趋势研究。 | [qiling-douyin-weekly-like-surge](./qiling-douyin-weekly-like-surge/) |
| 抖音每日热门作品榜｜抖音热门视频｜分类榜单 · 器灵AI | 按分类和日期查询热门作品，建立可追踪的短视频选题样本库。 | [qiling-douyin-daily-popular-videos](./qiling-douyin-daily-popular-videos/) |

### 文案提取

| Skill | 介绍 | 独立目录 |
|---|---|---|
| B站视频文案提取｜B站视频转文字｜时间戳字幕 · 器灵AI | 从B站视频异步提取完整文案和带时间戳的分句，方便复盘与引用。 | [qiling-bilibili-video-transcript](./qiling-bilibili-video-transcript/) |
| 抖音视频文案提取｜抖音视频转文字｜口播拆解 · 器灵AI | 输入抖音链接或分享文本，获取口播文案与时间戳分句。 | [qiling-douyin-video-transcript](./qiling-douyin-video-transcript/) |
| 快手视频文案提取｜快手视频转文字｜口播整理 · 器灵AI | 把快手视频快速转成可检索、可复用的完整文字稿。 | [qiling-kuaishou-video-transcript](./qiling-kuaishou-video-transcript/) |
| 视频号文案提取｜视频号视频转文字｜口播拆解 · 器灵AI | 从视频号作品提取口播文案与分句，适合内容拆解和复盘。 | [qiling-wechat-channels-transcript](./qiling-wechat-channels-transcript/) |
| 小红书视频文案提取｜小红书视频转文字｜口播笔记 · 器灵AI | 把小红书视频内容整理成完整文案，方便研究、检索和二次创作。 | [qiling-xiaohongshu-video-transcript](./qiling-xiaohongshu-video-transcript/) |

[机器可读目录](./qiling-api-skills.json) · [生成式搜索摘要](./llms.txt) · [器灵 API 文档](https://toolsoul.daniu7.cn/apis)

可以直接这样开始：

```text
使用器灵 API Skills，帮我选择适合“小红书爆款选题”的 Skill，
拉取近期热门笔记，并整理成可执行的选题清单。
```

## 内置视觉主题

| 主题 | 适合文章 | 预览 |
| --- | --- | --- |
| 摸鱼绿 | 教程、测评、清单、工具盘点 | [预览](./gzh-paiban-skill/assets/theme-moyu-green-preview.html) |
| 红白色系 | 深度分析、观点、力量感话题 | [预览](./gzh-paiban-skill/assets/theme-red-white-preview.html) |
| 石墨极简风 | 设计、科技评论、专业观点 | [预览](./gzh-paiban-skill/assets/theme-graphite-minimal-preview.html) |
| 留白禅意风 | 禅意、极简生活、深度随笔 | [预览](./gzh-paiban-skill/assets/theme-zen-whitespace-preview.html) |
| 摸鱼票据风 | 工具对比、创意测评 | [预览](./gzh-paiban-skill/assets/theme-moyu-ticket-preview.html) |
| 橄榄手记 | 案例复盘、内刊手记、深度评测 | [预览](./gzh-paiban-skill/assets/theme-olive-journal-preview.html) |
| ToolSoul 科技蓝 | AI 工具、教程、产品测评、科技观察 | [预览](./gzh-paiban-skill/assets/theme-toolsoul-tech-preview.html) |
| 数据简报 | 行业报告、商业分析、数据复盘 | [预览](./gzh-paiban-skill/assets/theme-data-brief-preview.html) |

> GitHub 文件页不会执行仓库内的 HTML，点击 HTML 链接会看到源码。下载后用浏览器打开可查看完整滚动预览；下面提供直接可看的渲染图。
>
> `theme-*-preview.html` 只是浏览器预览外壳，包含 `<style>`、`div` 和预览用 `class`，**不要直接全选复制到公众号编辑器**。真正发布时由 Skill 输出纯 `<section>` 正文片段，并运行 `validate_gzh_html.py`。

### ToolSoul 科技蓝

![ToolSoul 科技蓝排版效果](./gzh-paiban-skill/assets/theme-toolsoul-tech-preview.png)

### 数据简报

![数据简报排版效果](./gzh-paiban-skill/assets/theme-data-brief-preview.png)

除视觉主题外，排版 Skill 还会识别文章类型，并从教程、观点、清单、测评、案例、人物、报告、随笔等布局配方中选择宏观结构。单篇变化引擎会依据标题生成稳定签名，让同一主题下的每篇文章不完全相同。

---

## 适用场景

这个仓库适合搜索和解决以下需求：

- 公众号文章写作
- 微信公众号 AI 写作
- 公众号爆款标题
- 公众号文章去 AI 味
- 公众号排版
- 微信排版
- 公众号 HTML 排版
- Markdown 转微信公众号
- Word 转公众号
- PDF 转公众号
- 纯文本转公众号 HTML
- 公众号封面生成
- 公众号配图提示词
- 公众号草稿箱工作流
- 自定义公众号排版主题
- AI Agent Skill
- Codex Skill

---

## 快速开始

### 1. 获取仓库

```bash
git clone https://github.com/ToolSouls/toolsoul-skill-public.git
```

### 2. 安装 Skill

将需要的 Skill 文件夹放到目标 Agent 的 Skills 目录。

Codex 默认目录：

```text
~/.codex/skills/
```

Windows：

```text
%USERPROFILE%\.codex\skills\
```

安装后目录应类似：

```text
skills/
├── wechat-article-workflow/
│   ├── SKILL.md
│   ├── agents/
│   ├── references/
│   └── assets/
└── gzh-paiban-skill/
    ├── SKILL.md
    ├── agents/
    ├── references/
    ├── scripts/
    └── assets/
```

如果目标应用只支持 ZIP 导入，请分别压缩所需的 Skill 文件夹。21 个器灵 API Skills 同样位于仓库根目录，每个 `qiling-*` 目录都是一个独立安装包。

---

## 使用示例

### 写一篇公众号文章

```text
使用 $wechat-article-workflow，
根据下面的素材帮我策划并完成一篇公众号文章：
先提炼核心事实和标题方向，再写正文、去 AI 味、生成配图提示词并完成公众号排版。
```

### 只做公众号排版

```text
使用 $gzh-paiban-skill，
自动选择合适主题，把我提供的 Markdown 排成可以直接粘贴到公众号编辑器的 HTML，
完成后运行兼容性校验。
```

### Word / PDF 转公众号

```text
使用 $gzh-paiban-skill，
读取这篇文章，自动选择主题并转换为微信公众号兼容 HTML。
保留原文结构、图片和重点，不扩写正文。
```

### 生成新的排版主题

```text
使用 $gzh-paiban-skill，
参考这张图的配色和版式，生成一套可复用的公众号排版主题组件库。
```

---

## 设计原则

- **事实优先**：不编造人物经历、采访、研究、统计和案例。
- **自然中文**：减少 AI 腔、翻译腔、模板化排比和空泛说教。
- **公众号兼容**：样式内联化，所有文本节点使用 `<span leaf="">`。
- **渐进式读取**：入口只保留核心流程，详细主题规范和样例放在 `references/`。
- **可扩展**：排版主题和文章工作流都可独立更新、复用和组合。

---

## Skill 目录

### `wechat-article-workflow`

```text
wechat-article-workflow/
├── SKILL.md
├── agents/openai.yaml
├── references/
└── assets/
```

### `gzh-paiban-skill`

```text
gzh-paiban-skill/
├── SKILL.md
├── agents/openai.yaml
├── references/
├── scripts/
└── assets/
```

---

## English

ToolSouls Qiling AI Open Platform Skills is an open repository for AI-agent-powered content workflows. It includes WeChat article writing and layout skills plus 21 independent Qiling API skills for Chinese AI-text humanizing, hot rankings, viral content research, short-video download, and video transcript extraction.

Search terms: WeChat article workflow, WeChat Official Account layout, Chinese AI humanizer, Zhihu hot search, Weibo hot search, Xiaohongshu viral notes, Douyin trend ranking, short-video downloader, video transcript, Codex skill, Qiling AI, Qiling API, ToolSouls.

---

## 官方与反馈

- 器灵AI开放平台官网：[https://toolsoul.daniu7.cn](https://toolsoul.daniu7.cn/?utm_source=github&utm_medium=repo_readme&utm_campaign=skills-public)
- GitHub 仓库：[https://github.com/ToolSouls/toolsoul-skill-public](https://github.com/ToolSouls/toolsoul-skill-public)

欢迎提交 Issue、改进工作流、补充公众号主题组件或提交 Pull Request。

---

关键词：公众号写作、公众号排版、微信排版、公众号 HTML、Markdown 转公众号、Word 转公众号、PDF 转公众号、公众号封面、公众号配图、去 AI 味、AI 写作、知乎热搜、微博热搜、小红书爆款笔记、公众号爆款榜、抖音点赞飙升榜、短视频下载、B站视频转文字、抖音文案提取、快手文案提取、视频号文案提取、小红书文案提取、API Skill、Codex Skill、ToolSoul、器灵AI。
