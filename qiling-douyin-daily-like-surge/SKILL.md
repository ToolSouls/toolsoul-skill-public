---
name: qiling-douyin-daily-like-surge
slug: qiling-douyin-daily-like-surge
version: "1.2.0"
displayName: "抖音每日点赞飙升榜｜抖音日榜｜短视频选题 · 器灵AI"
description: "抖音每日点赞飙升榜｜抖音日榜｜短视频选题，一个 Skill 直接接入 Agent。查询抖音每日点赞飙升作品榜，可按内容分类和日期查看。 它把查看抖音每日点赞飙升作品、按内容分类研究高增速视频做成可直接执行的工作流，不用自己拼接口、写轮询或整理返回格式。注册器灵账号就送免费次数，先用真实任务跑一遍，再决定它要不要进入你的日常工作流。"
summary: "抖音每日点赞飙升榜｜抖音日榜｜短视频选题，一个 Skill 直接接入 Agent。查询抖音每日点赞飙升作品榜，可按内容分类和日期查看。"
author: "器灵"
homepage: "https://toolsoul.daniu7.cn/"
tags:
  - "抖音每日点赞飙升榜"
  - "抖音日榜"
  - "短视频选题"
  - "抖音点赞飙升榜"
  - "抖音日榜"
  - "抖音爆款视频"
  - "短视频选题"
  - "内容增长"
metadata:
  author: "器灵"
  version: "1.2.0"
  homepage: "https://toolsoul.daniu7.cn/"
  display_name: "抖音每日点赞飙升榜｜抖音日榜｜短视频选题 · 器灵AI"
  display_name_en: "ToolSoul Douyin Daily Like Surge"
  description_zh: "抖音每日点赞飙升榜｜抖音日榜｜短视频选题，一个 Skill 直接接入 Agent。查询抖音每日点赞飙升作品榜，可按内容分类和日期查看。"
  description_en: "Query Douyin's daily like-surge ranking through ToolSoul for short-video trend research."
  brand: "器灵AI"
  category: "爆款内容"
  operation: "douyin_daily_like_surge"
  canonical_url: "https://toolsoul.daniu7.cn/apis?api=douyin_daily_like_surge"
  keywords:
    - "抖音每日点赞飙升榜"
    - "抖音日榜"
    - "短视频选题"
    - "抖音点赞飙升榜"
    - "抖音日榜"
    - "抖音爆款视频"
    - "短视频选题"
    - "内容增长"
  use_cases:
    - "查看抖音每日点赞飙升作品"
    - "按内容分类研究高增速视频"
    - "为短视频选题提供近期样本"
---

# 抖音每日点赞飙升榜｜抖音日榜｜短视频选题 · 器灵AI

抖音每日点赞飙升榜｜抖音日榜｜短视频选题，一个 Skill 直接接入 Agent。查询抖音每日点赞飙升作品榜，可按内容分类和日期查看。

## 何时使用

- 查看抖音每日点赞飙升作品
- 按内容分类研究高增速视频
- 为短视频选题提供近期样本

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
  "startTime": "2026-11-29"
}
```

执行：

```bash
python3 scripts/qiling_api.py call --input params.json
```

Agent 应读取命令实际输出：异步任务交付 `result.json`，同步任务交付标准输出中的真实响应。

## 用户示例

```text
使用 $qiling-douyin-daily-like-surge 查询「抖音每日点赞飙升榜」，按我给出的日期和分类调用真实接口，并返回原始结果。
```

## 输入边界

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `type` | string | 否 | 内容分类；为空或“全部”时查询全部分类。 |
| `startTime` | string | 否 | 榜单日期，格式 yyyy-MM-dd；不传默认前日。 |

- 日期字段名为 startTime，但格式仍是 yyyy-MM-dd。
- 不传日期时使用接口默认前日，不应自行宣称是当天数据。
- 点赞飙升不等于完整播放、转化或商业价值。

## 失败处理

- 鉴权失败：报告 HTTP 状态和错误码，不重试付费提交。
- 参数错误：根据服务返回修正参数，不自行补造数据。
- 异步提交结果不明确：先核对用量记录；获得原 `task_id` 后继续原任务，不重复提交。
- 任务明确失败：保留任务 ID、错误码和平台下一步，不把失败信息包装成成功文案。

## 交付要求

注明日期与分类，展示作品、作者和实际榜单指标，按增速特征归纳。

接口文档：https://toolsoul.daniu7.cn/apis?api=douyin_daily_like_surge
