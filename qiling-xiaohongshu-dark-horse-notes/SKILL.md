---
name: qiling-xiaohongshu-dark-horse-notes
slug: qiling-xiaohongshu-dark-horse-notes
version: "1.2.0"
displayName: "小红书黑马爆文榜｜低粉爆文｜账号增长 · 器灵AI"
description: "小红书黑马爆文榜｜低粉爆文｜账号增长，一个 Skill 直接接入 Agent。查询小红书低粉账号黑马爆文，发现小体量账号的高表现内容。 它把研究低粉账号的高表现笔记、寻找小红书冷启动内容样本做成可直接执行的工作流，不用自己拼接口、写轮询或整理返回格式。注册器灵账号就送免费次数，先用真实任务跑一遍，再决定它要不要进入你的日常工作流。"
summary: "小红书黑马爆文榜｜低粉爆文｜账号增长，一个 Skill 直接接入 Agent。查询小红书低粉账号黑马爆文，发现小体量账号的高表现内容。"
author: "器灵"
homepage: "https://toolsoul.daniu7.cn/"
tags:
  - "小红书黑马爆文榜"
  - "低粉爆文"
  - "账号增长"
  - "小红书黑马爆文"
  - "低粉爆文"
  - "小红书账号增长"
  - "爆款笔记"
  - "冷启动"
metadata:
  author: "器灵"
  version: "1.2.0"
  homepage: "https://toolsoul.daniu7.cn/"
  display_name: "小红书黑马爆文榜｜低粉爆文｜账号增长 · 器灵AI"
  display_name_en: "ToolSoul Xiaohongshu Dark-Horse Notes"
  description_zh: "小红书黑马爆文榜｜低粉爆文｜账号增长，一个 Skill 直接接入 Agent。查询小红书低粉账号黑马爆文，发现小体量账号的高表现内容。"
  description_en: "Query Xiaohongshu dark-horse notes from lower-follower accounts through ToolSoul."
  brand: "器灵AI"
  category: "爆款内容"
  operation: "xhs_dark_horse_notes"
  canonical_url: "https://toolsoul.daniu7.cn/apis?api=xhs_dark_horse_notes"
  keywords:
    - "小红书黑马爆文榜"
    - "低粉爆文"
    - "账号增长"
    - "小红书黑马爆文"
    - "低粉爆文"
    - "小红书账号增长"
    - "爆款笔记"
    - "冷启动"
  use_cases:
    - "研究低粉账号的高表现笔记"
    - "寻找小红书冷启动内容样本"
    - "按分类查看近 30 天黑马榜"
---

# 小红书黑马爆文榜｜低粉爆文｜账号增长 · 器灵AI

小红书黑马爆文榜｜低粉爆文｜账号增长，一个 Skill 直接接入 Agent。查询小红书低粉账号黑马爆文，发现小体量账号的高表现内容。

## 何时使用

- 研究低粉账号的高表现笔记
- 寻找小红书冷启动内容样本
- 按分类查看近 30 天黑马榜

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
  "category": "综合全部",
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
使用 $qiling-xiaohongshu-dark-horse-notes 查询「小红书黑马爆文榜」，按我给出的日期和分类调用真实接口，并返回原始结果。
```

## 输入边界

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `category` | string | 是 | 内容分类，例如综合全部、潮流鞋包。 |
| `rankDate` | string | 是 | 榜单日期，格式 yyyy-MM-dd，最多查询最近 30 天。 |

- rankDate 最多回溯最近 30 天。
- “黑马”依赖平台对账号粉丝量的统计口径。
- 不要把单篇爆发直接归因于某种固定运营方法。

## 失败处理

- 鉴权失败：报告 HTTP 状态和错误码，不重试付费提交。
- 参数错误：根据服务返回修正参数，不自行补造数据。
- 异步提交结果不明确：先核对用量记录；获得原 `task_id` 后继续原任务，不重复提交。
- 任务明确失败：保留任务 ID、错误码和平台下一步，不把失败信息包装成成功文案。

## 交付要求

展示账号、笔记和可用于对照的指标；结论强调样本特征而非因果关系。

接口文档：https://toolsoul.daniu7.cn/apis?api=xhs_dark_horse_notes
