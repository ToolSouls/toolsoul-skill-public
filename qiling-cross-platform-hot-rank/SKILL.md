---
name: qiling-cross-platform-hot-rank
slug: qiling-cross-platform-hot-rank
version: "1.2.0"
displayName: "跨平台热点榜｜全网热搜查询｜多平台选题 · 器灵AI"
description: "跨平台热点榜｜全网热搜查询｜多平台选题，一个 Skill 直接接入 Agent。按平台和日期查询快手、抖音、小红书、微博、百度、B站、知乎、今日头条热点榜。 它把比较不同平台在一段时间内的热点、复盘某日期的平台热点做成可直接执行的工作流，不用自己拼接口、写轮询或整理返回格式。注册器灵账号就送免费次数，先用真实任务跑一遍，再决定它要不要进入你的日常工作流。"
summary: "跨平台热点榜｜全网热搜查询｜多平台选题，一个 Skill 直接接入 Agent。按平台和日期查询快手、抖音、小红书、微博、百度、B站、知乎、今日头条热点榜。"
author: "器灵"
homepage: "https://toolsoul.daniu7.cn/"
tags:
  - "跨平台热点榜"
  - "全网热搜查询"
  - "多平台选题"
  - "各平台热点榜"
  - "跨平台热搜"
  - "抖音热点"
  - "小红书热点"
  - "B站热点"
metadata:
  author: "器灵"
  version: "1.2.0"
  homepage: "https://toolsoul.daniu7.cn/"
  display_name: "跨平台热点榜｜全网热搜查询｜多平台选题 · 器灵AI"
  display_name_en: "ToolSoul Cross-Platform Hot Rankings"
  description_zh: "跨平台热点榜｜全网热搜查询｜多平台选题，一个 Skill 直接接入 Agent。按平台和日期查询快手、抖音、小红书、微博、百度、B站、知乎、今日头条热点榜。"
  description_en: "Query dated hot rankings across eight Chinese content platforms through ToolSoul for cross-platform trend analysis."
  brand: "器灵AI"
  category: "爆款内容"
  operation: "platform_hot_rank"
  canonical_url: "https://toolsoul.daniu7.cn/apis?api=platform_hot_rank"
  keywords:
    - "跨平台热点榜"
    - "全网热搜查询"
    - "多平台选题"
    - "各平台热点榜"
    - "跨平台热搜"
    - "抖音热点"
    - "小红书热点"
    - "B站热点"
  use_cases:
    - "比较不同平台在一段时间内的热点"
    - "复盘某日期的平台热点"
    - "为多平台内容矩阵寻找公共话题"
---

# 跨平台热点榜｜全网热搜查询｜多平台选题 · 器灵AI

跨平台热点榜｜全网热搜查询｜多平台选题，一个 Skill 直接接入 Agent。按平台和日期查询快手、抖音、小红书、微博、百度、B站、知乎、今日头条热点榜。

## 何时使用

- 比较不同平台在一段时间内的热点
- 复盘某日期的平台热点
- 为多平台内容矩阵寻找公共话题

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
  "platform": 2,
  "startDate": "2026-11-01",
  "endDate": "2026-11-07"
}
```

执行：

```bash
python3 scripts/qiling_api.py call --input params.json
```

Agent 应读取命令实际输出：异步任务交付 `result.json`，同步任务交付标准输出中的真实响应。

## 用户示例

```text
使用 $qiling-cross-platform-hot-rank 查询「跨平台热点榜」，按我给出的日期和分类调用真实接口，并返回原始结果。
```

## 输入边界

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `platform` | integer | 是 | 平台编号：1快手、2抖音、6小红书、5微博、7百度、8B站、9知乎、10今日头条。 |
| `startDate` | string | 是 | 起始日期，格式 yyyy-MM-dd。 |
| `endDate` | string | 是 | 截止日期，格式 yyyy-MM-dd。 |

- 平台编号必须使用接口定义的数字，不能把名称直接传给 platform。
- 日期格式固定为 yyyy-MM-dd，并应说明查询时间范围。
- 跨平台指标口径可能不同，不建议直接按单一数值等量比较。

## 失败处理

- 鉴权失败：报告 HTTP 状态和错误码，不重试付费提交。
- 参数错误：根据服务返回修正参数，不自行补造数据。
- 异步提交结果不明确：先核对用量记录；获得原 `task_id` 后继续原任务，不重复提交。
- 任务明确失败：保留任务 ID、错误码和平台下一步，不把失败信息包装成成功文案。

## 交付要求

保留平台、日期、标题、排名和接口提供的指标；跨平台比较时说明口径差异。

接口文档：https://toolsoul.daniu7.cn/apis?api=platform_hot_rank
