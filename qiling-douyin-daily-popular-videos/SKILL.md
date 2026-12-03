---
name: qiling-douyin-daily-popular-videos
slug: qiling-douyin-daily-popular-videos
version: "1.2.0"
displayName: "抖音每日热门作品榜｜抖音热门视频｜分类榜单 · 器灵AI"
description: "抖音每日热门作品榜｜抖音热门视频｜分类榜单，一个 Skill 直接接入 Agent。按内容分类和日期范围查询抖音每日热门作品榜。 它把按分类查看抖音每日热门作品、比较日期范围内的热门视频做成可直接执行的工作流，不用自己拼接口、写轮询或整理返回格式。注册器灵账号就送免费次数，先用真实任务跑一遍，再决定它要不要进入你的日常工作流。"
summary: "抖音每日热门作品榜｜抖音热门视频｜分类榜单，一个 Skill 直接接入 Agent。按内容分类和日期范围查询抖音每日热门作品榜。"
author: "器灵"
homepage: "https://toolsoul.daniu7.cn/"
tags:
  - "抖音每日热门作品榜"
  - "抖音热门视频"
  - "分类榜单"
  - "抖音每日热门作品"
  - "抖音热门视频"
  - "抖音选题"
  - "短视频榜单"
  - "内容研究"
metadata:
  author: "器灵"
  version: "1.2.0"
  homepage: "https://toolsoul.daniu7.cn/"
  display_name: "抖音每日热门作品榜｜抖音热门视频｜分类榜单 · 器灵AI"
  display_name_en: "ToolSoul Douyin Daily Popular Videos"
  description_zh: "抖音每日热门作品榜｜抖音热门视频｜分类榜单，一个 Skill 直接接入 Agent。按内容分类和日期范围查询抖音每日热门作品榜。"
  description_en: "Query Douyin daily popular-video rankings through ToolSoul for short-video content research."
  brand: "器灵AI"
  category: "爆款内容"
  operation: "douyin_daily_popular_videos"
  canonical_url: "https://toolsoul.daniu7.cn/apis?api=douyin_daily_popular_videos"
  keywords:
    - "抖音每日热门作品榜"
    - "抖音热门视频"
    - "分类榜单"
    - "抖音每日热门作品"
    - "抖音热门视频"
    - "抖音选题"
    - "短视频榜单"
    - "内容研究"
  use_cases:
    - "按分类查看抖音每日热门作品"
    - "比较日期范围内的热门视频"
    - "研究常见题材和呈现方式"
---

# 抖音每日热门作品榜｜抖音热门视频｜分类榜单 · 器灵AI

抖音每日热门作品榜｜抖音热门视频｜分类榜单，一个 Skill 直接接入 Agent。按内容分类和日期范围查询抖音每日热门作品榜。

## 何时使用

- 按分类查看抖音每日热门作品
- 比较日期范围内的热门视频
- 研究常见题材和呈现方式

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
  "type": "科技数码",
  "startTime": "2026-11-01",
  "endTime": "2026-11-07"
}
```

执行：

```bash
python3 scripts/qiling_api.py call --input params.json
```

Agent 应读取命令实际输出：异步任务交付 `result.json`，同步任务交付标准输出中的真实响应。

## 用户示例

```text
使用 $qiling-douyin-daily-popular-videos 查询「抖音每日热门作品榜」，按我给出的日期和分类调用真实接口，并返回原始结果。
```

## 输入边界

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `type` | string | 是 | 内容分类，例如二次元、美食、科技数码。 |
| `startTime` | string | 是 | 开始日期，格式 yyyy-MM-dd。 |
| `endTime` | string | 是 | 结束日期，格式 yyyy-MM-dd。 |

- 开始和结束日期都必须使用 yyyy-MM-dd。
- 分类应来自用户明确要求或平台支持值。
- 热门榜是平台样本，不是全量视频统计。

## 失败处理

- 鉴权失败：报告 HTTP 状态和错误码，不重试付费提交。
- 参数错误：根据服务返回修正参数，不自行补造数据。
- 异步提交结果不明确：先核对用量记录；获得原 `task_id` 后继续原任务，不重复提交。
- 任务明确失败：保留任务 ID、错误码和平台下一步，不把失败信息包装成成功文案。

## 交付要求

保留日期范围与分类，按排名展示作品、作者和实际指标，再总结题材模式。

接口文档：https://toolsoul.daniu7.cn/apis?api=douyin_daily_popular_videos
