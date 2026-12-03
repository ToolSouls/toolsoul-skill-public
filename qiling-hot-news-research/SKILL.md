---
name: qiling-hot-news-research
slug: qiling-hot-news-research
version: "1.2.0"
displayName: "热点信息扩充｜选题调研｜新闻来源汇总 · 器灵AI"
description: "热点信息扩充｜选题调研｜新闻来源汇总，一个 Skill 直接接入 Agent。按主题汇总近期公开信息，获得去重、排序后的热点概览、要点和来源。 它把围绕一个主题快速收集近期公开信息、为文章或短视频寻找选题角度做成可直接执行的工作流，不用自己拼接口、写轮询或整理返回格式。注册器灵账号就送免费次数，先用真实任务跑一遍，再决定它要不要进入你的日常工作流。"
summary: "热点信息扩充｜选题调研｜新闻来源汇总，一个 Skill 直接接入 Agent。按主题汇总近期公开信息，获得去重、排序后的热点概览、要点和来源。"
author: "器灵"
homepage: "https://toolsoul.daniu7.cn/"
tags:
  - "热点信息扩充"
  - "选题调研"
  - "新闻来源汇总"
  - "热点信息"
  - "选题调研"
  - "新闻汇总"
  - "热点扩充"
  - "来源检索"
metadata:
  author: "器灵"
  version: "1.2.0"
  homepage: "https://toolsoul.daniu7.cn/"
  display_name: "热点信息扩充｜选题调研｜新闻来源汇总 · 器灵AI"
  display_name_en: "ToolSoul Hot Topic Research"
  description_zh: "热点信息扩充｜选题调研｜新闻来源汇总，一个 Skill 直接接入 Agent。按主题汇总近期公开信息，获得去重、排序后的热点概览、要点和来源。"
  description_en: "Use ToolSoul topic research to gather recent public information, deduplicated summaries, key points, and sources for content planning."
  brand: "器灵AI"
  category: "创作效率"
  operation: "hot_news"
  canonical_url: "https://toolsoul.daniu7.cn/apis?api=hot_news"
  keywords:
    - "热点信息扩充"
    - "选题调研"
    - "新闻来源汇总"
    - "热点信息"
    - "选题调研"
    - "新闻汇总"
    - "热点扩充"
    - "来源检索"
  use_cases:
    - "围绕一个主题快速收集近期公开信息"
    - "为文章或短视频寻找选题角度"
    - "整理热点概览、关键要点和可追溯来源"
---

# 热点信息扩充｜选题调研｜新闻来源汇总 · 器灵AI

热点信息扩充｜选题调研｜新闻来源汇总，一个 Skill 直接接入 Agent。按主题汇总近期公开信息，获得去重、排序后的热点概览、要点和来源。

## 何时使用

- 围绕一个主题快速收集近期公开信息
- 为文章或短视频寻找选题角度
- 整理热点概览、关键要点和可追溯来源

## 运行前检查

1. 先执行 `python3 scripts/qiling_api.py key-status --verify`。
2. 支持 `ql_` 当前 Key 与 `qk_` 兼容 Key；可放在 `QILING_API_KEY` 或
   `TOOLSOUL_API_KEY` 环境变量。无浏览器环境可用
   `configure --from-stdin` 从标准输入保存 Key。
3. 如果返回 `configured=false`，先向用户索取完整 Key 或完成授权。不要提交任务，
   不要生成空结果，也不要把“缺少 Key”写成最终交付物。

## 最短执行路径

按 `config.json` 声明的参数调用同步接口。只报告接口真实返回；不补造 `charged`、`balance`、榜单条目或来源。

把示例参数保存为当前目录下的 `params.json`：

```json
{
  "topic": "AI 工具最新热点",
  "keywords": [
    "智能体",
    "大模型"
  ],
  "count": 5
}
```

执行：

```bash
python3 scripts/qiling_api.py call --input params.json
```

Agent 应读取命令实际输出：异步任务交付 `result.json`，同步任务交付标准输出中的真实响应。

## 用户示例

```text
使用 $qiling-hot-news-research 查询「热点信息扩充」，按我给出的日期和分类调用真实接口，并返回原始结果。
```

## 输入边界

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `topic` | string | 是 | 需要扩充的热点主题，1–64 字符。 |
| `keywords` | array | 否 | 关注关键词，最多 8 个，每个 1–20 字符。 |
| `count` | integer | 否 | 返回来源条数，1–20，默认 5。 |

- 无结果或失败时按平台规则处理；注册器灵账号即送免费试用次数。
- 来源与发布时间应照实展示，不补造接口未返回的事实。
- 平台整理结果可作为调研线索，重要事实仍应打开原始来源复核。

## 失败处理

- 鉴权失败：报告 HTTP 状态和错误码，不重试付费提交。
- 参数错误：根据服务返回修正参数，不自行补造数据。
- 异步提交结果不明确：先核对用量记录；获得原 `task_id` 后继续原任务，不重复提交。
- 任务明确失败：保留任务 ID、错误码和平台下一步，不把失败信息包装成成功文案。

## 交付要求

先给出日期明确的热点概览，再列关键点和来源。区分平台返回内容与自己的分析。

接口文档：https://toolsoul.daniu7.cn/apis?api=hot_news
