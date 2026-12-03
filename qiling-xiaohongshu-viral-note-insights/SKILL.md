---
name: qiling-xiaohongshu-viral-note-insights
slug: qiling-xiaohongshu-viral-note-insights
version: "1.2.0"
displayName: "小红书爆款笔记洞察｜小红书选题｜笔记互动分析 · 器灵AI"
description: "小红书爆款笔记洞察｜小红书选题｜笔记互动分析，一个 Skill 直接接入 Agent。按关键词或日期洞察小红书爆款笔记与互动表现。 它把按关键词搜索小红书爆款笔记、不指定关键词时查看高互动笔记做成可直接执行的工作流，不用自己拼接口、写轮询或整理返回格式。注册器灵账号就送免费次数，先用真实任务跑一遍，再决定它要不要进入你的日常工作流。"
summary: "小红书爆款笔记洞察｜小红书选题｜笔记互动分析，一个 Skill 直接接入 Agent。按关键词或日期洞察小红书爆款笔记与互动表现。"
author: "器灵"
homepage: "https://toolsoul.daniu7.cn/"
tags:
  - "小红书爆款笔记洞察"
  - "小红书选题"
  - "笔记互动分析"
  - "小红书爆款笔记"
  - "小红书洞察"
  - "小红书选题"
  - "笔记互动"
  - "内容对标"
metadata:
  author: "器灵"
  version: "1.2.0"
  homepage: "https://toolsoul.daniu7.cn/"
  display_name: "小红书爆款笔记洞察｜小红书选题｜笔记互动分析 · 器灵AI"
  display_name_en: "ToolSoul Xiaohongshu Viral Note Insights"
  description_zh: "小红书爆款笔记洞察｜小红书选题｜笔记互动分析，一个 Skill 直接接入 Agent。按关键词或日期洞察小红书爆款笔记与互动表现。"
  description_en: "Explore Xiaohongshu viral-note samples by keyword and date through ToolSoul for content research."
  brand: "器灵AI"
  category: "爆款内容"
  operation: "xhs_viral_notes_insight"
  canonical_url: "https://toolsoul.daniu7.cn/apis?api=xhs_viral_notes_insight"
  keywords:
    - "小红书爆款笔记洞察"
    - "小红书选题"
    - "笔记互动分析"
    - "小红书爆款笔记"
    - "小红书洞察"
    - "小红书选题"
    - "笔记互动"
    - "内容对标"
  use_cases:
    - "按关键词搜索小红书爆款笔记"
    - "不指定关键词时查看高互动笔记"
    - "分析日期范围内的热门样本"
---

# 小红书爆款笔记洞察｜小红书选题｜笔记互动分析 · 器灵AI

小红书爆款笔记洞察｜小红书选题｜笔记互动分析，一个 Skill 直接接入 Agent。按关键词或日期洞察小红书爆款笔记与互动表现。

## 何时使用

- 按关键词搜索小红书爆款笔记
- 不指定关键词时查看高互动笔记
- 分析日期范围内的热门样本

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
  "keyword": "通勤穿搭",
  "pageNum": 1,
  "pageSize": 10,
  "startDate": "2026-11-01",
  "endDate": "2026-11-30"
}
```

执行：

```bash
python3 scripts/qiling_api.py call --input params.json
```

Agent 应读取命令实际输出：异步任务交付 `result.json`，同步任务交付标准输出中的真实响应。

## 用户示例

```text
使用 $qiling-xiaohongshu-viral-note-insights 查询「小红书爆款笔记洞察」，按我给出的日期和分类调用真实接口，并返回原始结果。
```

## 输入边界

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `keyword` | string | 否 | 搜索关键词；不传则按互动数返回热门数据。 |
| `pageNum` | integer | 否 | 页码，默认 1。 |
| `pageSize` | integer | 否 | 每页条数，默认 10，最大 50。 |
| `startDate` | string | 否 | 开始日期，格式 yyyy-MM-dd。 |
| `endDate` | string | 否 | 结束日期，格式 yyyy-MM-dd。 |

- pageSize 最大为 50。
- 不传 keyword 时，接口按互动数返回热门数据。
- 互动指标不等于转化或内容质量，结论应与样本口径一致。

## 失败处理

- 鉴权失败：报告 HTTP 状态和错误码，不重试付费提交。
- 参数错误：根据服务返回修正参数，不自行补造数据。
- 异步提交结果不明确：先核对用量记录；获得原 `task_id` 后继续原任务，不重复提交。
- 任务明确失败：保留任务 ID、错误码和平台下一步，不把失败信息包装成成功文案。

## 交付要求

先给关键词和日期范围，再列标题、作者、互动指标与链接；按指标归纳模式。

接口文档：https://toolsoul.daniu7.cn/apis?api=xhs_viral_notes_insight
