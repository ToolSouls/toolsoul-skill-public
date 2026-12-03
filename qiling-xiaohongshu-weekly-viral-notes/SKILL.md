---
name: qiling-xiaohongshu-weekly-viral-notes
slug: qiling-xiaohongshu-weekly-viral-notes
version: "1.2.0"
displayName: "小红书七日爆款榜｜小红书周榜｜爆款笔记 · 器灵AI"
description: "小红书七日爆款榜｜小红书周榜｜爆款笔记，一个 Skill 直接接入 Agent。查询小红书近七日爆款笔记榜单，可按日期和分类筛选。 它把查看小红书近七日爆款笔记、按日期查看周期榜单做成可直接执行的工作流，不用自己拼接口、写轮询或整理返回格式。注册器灵账号就送免费次数，先用真实任务跑一遍，再决定它要不要进入你的日常工作流。"
summary: "小红书七日爆款榜｜小红书周榜｜爆款笔记，一个 Skill 直接接入 Agent。查询小红书近七日爆款笔记榜单，可按日期和分类筛选。"
author: "器灵"
homepage: "https://toolsoul.daniu7.cn/"
tags:
  - "小红书七日爆款榜"
  - "小红书周榜"
  - "爆款笔记"
  - "小红书七日爆款"
  - "小红书周榜"
  - "爆款笔记"
  - "小红书选题"
  - "内容复盘"
metadata:
  author: "器灵"
  version: "1.2.0"
  homepage: "https://toolsoul.daniu7.cn/"
  display_name: "小红书七日爆款榜｜小红书周榜｜爆款笔记 · 器灵AI"
  display_name_en: "ToolSoul Xiaohongshu Weekly Viral Notes"
  description_zh: "小红书七日爆款榜｜小红书周榜｜爆款笔记，一个 Skill 直接接入 Agent。查询小红书近七日爆款笔记榜单，可按日期和分类筛选。"
  description_en: "Query Xiaohongshu seven-day viral-note rankings through ToolSoul for weekly editorial reviews."
  brand: "器灵AI"
  category: "爆款内容"
  operation: "xhs_weekly_viral_notes"
  canonical_url: "https://toolsoul.daniu7.cn/apis?api=xhs_weekly_viral_notes"
  keywords:
    - "小红书七日爆款榜"
    - "小红书周榜"
    - "爆款笔记"
    - "小红书七日爆款"
    - "小红书周榜"
    - "爆款笔记"
    - "小红书选题"
    - "内容复盘"
  use_cases:
    - "查看小红书近七日爆款笔记"
    - "按日期查看周期榜单"
    - "按分类研究近期热门内容"
---

# 小红书七日爆款榜｜小红书周榜｜爆款笔记 · 器灵AI

小红书七日爆款榜｜小红书周榜｜爆款笔记，一个 Skill 直接接入 Agent。查询小红书近七日爆款笔记榜单，可按日期和分类筛选。

## 何时使用

- 查看小红书近七日爆款笔记
- 按日期查看周期榜单
- 按分类研究近期热门内容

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
使用 $qiling-xiaohongshu-weekly-viral-notes 查询「小红书七日爆款榜」，按我给出的日期和分类调用真实接口，并返回原始结果。
```

## 输入边界

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `rankDate` | string | 否 | 榜单日期，格式 yyyy-MM-dd。 |
| `category` | string | 否 | 内容分类，默认综合全部。 |

- 参数可省略，但用户指定日期时必须使用 yyyy-MM-dd。
- 排名反映接口统计周期，不代表未来热度。
- 分类应使用平台可识别值。

## 失败处理

- 鉴权失败：报告 HTTP 状态和错误码，不重试付费提交。
- 参数错误：根据服务返回修正参数，不自行补造数据。
- 异步提交结果不明确：先核对用量记录；获得原 `task_id` 后继续原任务，不重复提交。
- 任务明确失败：保留任务 ID、错误码和平台下一步，不把失败信息包装成成功文案。

## 交付要求

注明榜单日期与分类，按排名展示笔记和实际互动指标。

接口文档：https://toolsoul.daniu7.cn/apis?api=xhs_weekly_viral_notes
