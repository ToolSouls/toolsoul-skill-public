---
name: qiling-xiaohongshu-daily-viral-notes
slug: qiling-xiaohongshu-daily-viral-notes
version: "1.2.0"
displayName: "小红书每日爆款榜｜小红书日榜｜笔记选题 · 器灵AI"
description: "小红书每日爆款榜｜小红书日榜｜笔记选题，一个 Skill 直接接入 Agent。按日期和分类查询小红书每日爆款笔记榜单，日期仅限近 30 天。 它把查看指定日期的小红书爆款笔记、按分类做每日选题复盘做成可直接执行的工作流，不用自己拼接口、写轮询或整理返回格式。注册器灵账号就送免费次数，先用真实任务跑一遍，再决定它要不要进入你的日常工作流。"
summary: "小红书每日爆款榜｜小红书日榜｜笔记选题，一个 Skill 直接接入 Agent。按日期和分类查询小红书每日爆款笔记榜单，日期仅限近 30 天。"
author: "器灵"
homepage: "https://toolsoul.daniu7.cn/"
tags:
  - "小红书每日爆款榜"
  - "小红书日榜"
  - "笔记选题"
  - "小红书每日爆款"
  - "小红书日榜"
  - "爆款笔记榜单"
  - "小红书选题"
  - "每日复盘"
metadata:
  author: "器灵"
  version: "1.2.0"
  homepage: "https://toolsoul.daniu7.cn/"
  display_name: "小红书每日爆款榜｜小红书日榜｜笔记选题 · 器灵AI"
  display_name_en: "ToolSoul Xiaohongshu Daily Viral Notes"
  description_zh: "小红书每日爆款榜｜小红书日榜｜笔记选题，一个 Skill 直接接入 Agent。按日期和分类查询小红书每日爆款笔记榜单，日期仅限近 30 天。"
  description_en: "Query Xiaohongshu daily viral-note rankings by category and recent date through ToolSoul."
  brand: "器灵AI"
  category: "爆款内容"
  operation: "xhs_daily_viral_notes"
  canonical_url: "https://toolsoul.daniu7.cn/apis?api=xhs_daily_viral_notes"
  keywords:
    - "小红书每日爆款榜"
    - "小红书日榜"
    - "笔记选题"
    - "小红书每日爆款"
    - "小红书日榜"
    - "爆款笔记榜单"
    - "小红书选题"
    - "每日复盘"
  use_cases:
    - "查看指定日期的小红书爆款笔记"
    - "按分类做每日选题复盘"
    - "建立近期爆款内容样本"
---

# 小红书每日爆款榜｜小红书日榜｜笔记选题 · 器灵AI

小红书每日爆款榜｜小红书日榜｜笔记选题，一个 Skill 直接接入 Agent。按日期和分类查询小红书每日爆款笔记榜单，日期仅限近 30 天。

## 何时使用

- 查看指定日期的小红书爆款笔记
- 按分类做每日选题复盘
- 建立近期爆款内容样本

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
  "rankDate": "2026-11-29",
  "category": "综合全部"
}
```

执行：

```bash
python3 scripts/qiling_api.py call --input params.json
```

Agent 应读取命令实际输出：异步任务交付 `result.json`，同步任务交付标准输出中的真实响应。

## 用户示例

```text
使用 $qiling-xiaohongshu-daily-viral-notes 查询「小红书每日爆款榜」，按我给出的日期和分类调用真实接口，并返回原始结果。
```

## 输入边界

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `rankDate` | string | 是 | 榜单日期，格式 yyyy-MM-dd，只能查询近 30 天。 |
| `category` | string | 是 | 内容分类，例如综合全部。 |

- 只能查询最近 30 天。
- 日期固定使用 yyyy-MM-dd。
- 榜单结果不代表账号或内容的长期表现。

## 失败处理

- 鉴权失败：报告 HTTP 状态和错误码，不重试付费提交。
- 参数错误：根据服务返回修正参数，不自行补造数据。
- 异步提交结果不明确：先核对用量记录；获得原 `task_id` 后继续原任务，不重复提交。
- 任务明确失败：保留任务 ID、错误码和平台下一步，不把失败信息包装成成功文案。

## 交付要求

展示日期、分类、排名和实际指标，并避免把日榜热度外推为长期趋势。

接口文档：https://toolsoul.daniu7.cn/apis?api=xhs_daily_viral_notes
