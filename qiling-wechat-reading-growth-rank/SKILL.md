---
name: qiling-wechat-reading-growth-rank
slug: qiling-wechat-reading-growth-rank
version: "1.2.0"
displayName: "公众号阅读增长榜｜公众号爆文查询｜选题分析 · 器灵AI"
description: "公众号阅读增长榜｜公众号爆文查询｜选题分析，一个 Skill 直接接入 Agent。按日期获取公众号阅读增长榜单，发现近期阅读表现突出的文章。 它把查看指定日期的公众号阅读增长榜、研究近期表现突出的文章题目做成可直接执行的工作流，不用自己拼接口、写轮询或整理返回格式。注册器灵账号就送免费次数，先用真实任务跑一遍，再决定它要不要进入你的日常工作流。"
summary: "公众号阅读增长榜｜公众号爆文查询｜选题分析，一个 Skill 直接接入 Agent。按日期获取公众号阅读增长榜单，发现近期阅读表现突出的文章。"
author: "器灵"
homepage: "https://toolsoul.daniu7.cn/"
tags:
  - "公众号阅读增长榜"
  - "公众号爆文查询"
  - "选题分析"
  - "公众号阅读增长榜"
  - "公众号爆文"
  - "阅读增长"
  - "公众号选题"
  - "文章榜单"
metadata:
  author: "器灵"
  version: "1.2.0"
  homepage: "https://toolsoul.daniu7.cn/"
  display_name: "公众号阅读增长榜｜公众号爆文查询｜选题分析 · 器灵AI"
  display_name_en: "ToolSoul WeChat Reading Growth Ranking"
  description_zh: "公众号阅读增长榜｜公众号爆文查询｜选题分析，一个 Skill 直接接入 Agent。按日期获取公众号阅读增长榜单，发现近期阅读表现突出的文章。"
  description_en: "Query dated WeChat Official Account reading-growth rankings through ToolSoul for editorial research."
  brand: "器灵AI"
  category: "爆款内容"
  operation: "wechat_reading_growth_rank"
  canonical_url: "https://toolsoul.daniu7.cn/apis?api=wechat_reading_growth_rank"
  keywords:
    - "公众号阅读增长榜"
    - "公众号爆文查询"
    - "选题分析"
    - "公众号阅读增长榜"
    - "公众号爆文"
    - "阅读增长"
    - "公众号选题"
    - "文章榜单"
  use_cases:
    - "查看指定日期的公众号阅读增长榜"
    - "研究近期表现突出的文章题目"
    - "为公众号选题提供榜单线索"
---

# 公众号阅读增长榜｜公众号爆文查询｜选题分析 · 器灵AI

公众号阅读增长榜｜公众号爆文查询｜选题分析，一个 Skill 直接接入 Agent。按日期获取公众号阅读增长榜单，发现近期阅读表现突出的文章。

## 何时使用

- 查看指定日期的公众号阅读增长榜
- 研究近期表现突出的文章题目
- 为公众号选题提供榜单线索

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
  "rankDate": "2026-11-29"
}
```

执行：

```bash
python3 scripts/qiling_api.py call --input params.json
```

Agent 应读取命令实际输出：异步任务交付 `result.json`，同步任务交付标准输出中的真实响应。

## 用户示例

```text
使用 $qiling-wechat-reading-growth-rank 查询「公众号阅读增长榜」，按我给出的日期和分类调用真实接口，并返回原始结果。
```

## 输入边界

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `rankDate` | string | 是 | 榜单日期，格式 yyyy-MM-dd。 |

- rankDate 使用 yyyy-MM-dd。
- 阅读增长排名不是文章质量评价，不能据此断言内容真实性或商业价值。
- 文章标题与账号信息应保留 API 返回值。

## 失败处理

- 鉴权失败：报告 HTTP 状态和错误码，不重试付费提交。
- 参数错误：根据服务返回修正参数，不自行补造数据。
- 异步提交结果不明确：先核对用量记录；获得原 `task_id` 后继续原任务，不重复提交。
- 任务明确失败：保留任务 ID、错误码和平台下一步，不把失败信息包装成成功文案。

## 交付要求

按排名展示文章、账号与增长指标，并注明榜单日期。

接口文档：https://toolsoul.daniu7.cn/apis?api=wechat_reading_growth_rank
