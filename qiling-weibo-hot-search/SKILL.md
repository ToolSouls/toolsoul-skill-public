---
name: qiling-weibo-hot-search
slug: qiling-weibo-hot-search
version: "1.2.0"
displayName: "微博热搜查询｜微博实时热榜｜社媒选题 · 器灵AI"
description: "微博热搜查询｜微博实时热榜｜社媒选题，一个 Skill 直接接入 Agent。获取微博实时热搜榜，快速了解当前公共讨论焦点。 它把查看微博当前热搜、追踪公共讨论焦点做成可直接执行的工作流，不用自己拼接口、写轮询或整理返回格式。注册器灵账号就送免费次数，先用真实任务跑一遍，再决定它要不要进入你的日常工作流。"
summary: "微博热搜查询｜微博实时热榜｜社媒选题，一个 Skill 直接接入 Agent。获取微博实时热搜榜，快速了解当前公共讨论焦点。"
author: "器灵"
homepage: "https://toolsoul.daniu7.cn/"
tags:
  - "微博热搜查询"
  - "微博实时热榜"
  - "社媒选题"
  - "微博热搜"
  - "实时热搜榜"
  - "微博热点"
  - "舆情观察"
  - "社媒选题"
metadata:
  author: "器灵"
  version: "1.2.0"
  homepage: "https://toolsoul.daniu7.cn/"
  display_name: "微博热搜查询｜微博实时热榜｜社媒选题 · 器灵AI"
  display_name_en: "ToolSoul Weibo Hot Search"
  description_zh: "微博热搜查询｜微博实时热榜｜社媒选题，一个 Skill 直接接入 Agent。获取微博实时热搜榜，快速了解当前公共讨论焦点。"
  description_en: "Fetch the current Weibo hot-search ranking through ToolSoul for social trend and news monitoring."
  brand: "器灵AI"
  category: "爆款内容"
  operation: "weibo_hot_search"
  canonical_url: "https://toolsoul.daniu7.cn/apis?api=weibo_hot_search"
  keywords:
    - "微博热搜查询"
    - "微博实时热榜"
    - "社媒选题"
    - "微博热搜"
    - "实时热搜榜"
    - "微博热点"
    - "舆情观察"
    - "社媒选题"
  use_cases:
    - "查看微博当前热搜"
    - "追踪公共讨论焦点"
    - "为社媒内容策划收集热点线索"
---

# 微博热搜查询｜微博实时热榜｜社媒选题 · 器灵AI

微博热搜查询｜微博实时热榜｜社媒选题，一个 Skill 直接接入 Agent。获取微博实时热搜榜，快速了解当前公共讨论焦点。

## 何时使用

- 查看微博当前热搜
- 追踪公共讨论焦点
- 为社媒内容策划收集热点线索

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
{}
```

执行：

```bash
python3 scripts/qiling_api.py call
```

Agent 应读取命令实际输出：异步任务交付 `result.json`，同步任务交付标准输出中的真实响应。

## 用户示例

```text
使用 $qiling-weibo-hot-search 查询「微博热搜查询」，按我给出的日期和分类调用真实接口，并返回原始结果。
```

## 输入边界

该接口不需要额外业务参数。

- 接口无公开业务参数，提交空 JSON 对象即可。
- 热搜具有实时性，不把历史截图当作当前榜单。
- 涉及争议话题时，应核对原始来源再作事实判断。

## 失败处理

- 鉴权失败：报告 HTTP 状态和错误码，不重试付费提交。
- 参数错误：根据服务返回修正参数，不自行补造数据。
- 异步提交结果不明确：先核对用量记录；获得原 `task_id` 后继续原任务，不重复提交。
- 任务明确失败：保留任务 ID、错误码和平台下一步，不把失败信息包装成成功文案。

## 交付要求

按接口返回顺序列出热搜与可用指标，并注明这是接口调用时的榜单快照。

接口文档：https://toolsoul.daniu7.cn/apis?api=weibo_hot_search
