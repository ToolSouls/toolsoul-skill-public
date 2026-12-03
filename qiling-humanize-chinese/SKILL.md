---
name: qiling-humanize-chinese
slug: qiling-humanize-chinese
version: "1.2.0"
displayName: "中文文章去AI味｜降AI痕迹｜公众号文案改写 · 器灵AI"
description: "中文文章去AI味｜降AI痕迹｜公众号文案改写，一个 Skill 直接接入 Agent。为已有中文文章降低 AI 生成痕迹，同时保留原文段落和换行。 它把降低中文文章的AI生成痕迹、保留段落和换行改写公众号文章做成可直接执行的工作流，不用自己拼接口、写轮询或整理返回格式。注册器灵账号就送免费次数，先用真实任务跑一遍，再决定它要不要进入你的日常工作流。"
summary: "中文文章去AI味｜降AI痕迹｜公众号文案改写，一个 Skill 直接接入 Agent。为已有中文文章降低 AI 生成痕迹，同时保留原文段落和换行。"
author: "器灵"
homepage: "https://toolsoul.daniu7.cn/"
tags:
  - "中文文章去AI味"
  - "降AI痕迹"
  - "公众号文案改写"
  - "去AI味"
  - "中文文章改写"
  - "降低AI痕迹"
  - "humanize"
  - "公众号文章"
metadata:
  author: "器灵"
  version: "1.2.0"
  homepage: "https://toolsoul.daniu7.cn/"
  display_name: "中文文章去AI味｜降AI痕迹｜公众号文案改写 · 器灵AI"
  display_name_en: "ToolSoul Chinese AI Humanizer"
  description_zh: "中文文章去AI味｜降AI痕迹｜公众号文案改写，一个 Skill 直接接入 Agent。为已有中文文章降低 AI 生成痕迹，同时保留原文段落和换行。"
  description_en: "Use ToolSoul's Chinese AI-text humanizer for existing articles while preserving paragraphs and line breaks. Best for blogs, WeChat articles, and marketing copy, not drafting from scratch."
  brand: "器灵AI"
  category: "创作效率"
  operation: "remove_ai"
  canonical_url: "https://toolsoul.daniu7.cn/apis?api=remove_ai"
  keywords:
    - "中文文章去AI味"
    - "降AI痕迹"
    - "公众号文案改写"
    - "去AI味"
    - "中文文章改写"
    - "降低AI痕迹"
    - "humanize"
    - "公众号文章"
  use_cases:
    - "降低中文文章的AI生成痕迹"
    - "保留段落和换行改写公众号文章"
    - "润色博客、营销文案和长文草稿"
---

# 中文文章去AI味｜降AI痕迹｜公众号文案改写 · 器灵AI

中文文章去AI味｜降AI痕迹｜公众号文案改写，一个 Skill 直接接入 Agent。为已有中文文章降低 AI 生成痕迹，同时保留原文段落和换行。

## 何时使用

- 降低中文文章的AI生成痕迹
- 保留段落和换行改写公众号文章
- 润色博客、营销文案和长文草稿

## 运行前检查

1. 先执行 `python3 scripts/humanize.py key-status --verify`。
2. 支持 `ql_` 当前 Key 与 `qk_` 兼容 Key；可放在 `QILING_API_KEY` 或
   `TOOLSOUL_API_KEY` 环境变量。无浏览器环境可用
   `configure --from-stdin` 从标准输入保存 Key。
3. 如果返回 `configured=false`，先向用户索取完整 Key 或完成授权。不要提交任务，
   不要生成空结果，也不要把“缺少 Key”写成最终交付物。

## 最短执行路径

一次任务只接收一个 `url` 字符串，不接收链接数组。命令返回的 `result.json` 才是交付物；不得把提交流程说明或错误提示冒充成文案。

把示例参数保存为当前目录下的 `params.json`：

```json
{
  "text": "人工智能正在改变我们的工作方式。它不仅提高了效率，也带来了新的挑战。"
}
```

执行：

```bash
python3 scripts/humanize.py rewrite --input article.md --output article.humanized.md
```

Agent 应读取命令实际输出：异步任务交付 `result.json`，同步任务交付标准输出中的真实响应。

## 用户示例

```text
使用 $qiling-humanize-chinese，处理 article.md 并输出完整改文；保持原段落和换行，先做凭据检查，再运行 rewrite。
```

## 输入边界

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `text` | string | 是 | 需要改写的正文，1–2000 字符；长文由脚本分段。 |

- 正文按 UTF-8 文本读取，提交时保留原始单换行、空行、缩进和首尾换行。
- 超过 2000 字符的文章会分段处理，每一段对应一次接口调用。
- 默认交付服务成稿；用户另行要求润色时，应说明检测截图对应的是服务原稿。

## 失败处理

- 鉴权失败：报告 HTTP 状态和错误码，不重试付费提交。
- 参数错误：根据服务返回修正参数，不自行补造数据。
- 异步提交结果不明确：先核对用量记录；获得原 `task_id` 后继续原任务，不重复提交。
- 任务明确失败：保留任务 ID、错误码和平台下一步，不把失败信息包装成成功文案。

## 交付要求

交付完整成稿，而不是摘要。若只有部分分段完成，说明中断位置并继续查询原任务。

接口文档：https://toolsoul.daniu7.cn/apis?api=remove_ai
