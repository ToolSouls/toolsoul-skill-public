---
name: qiling-wechat-channels-transcript
slug: qiling-wechat-channels-transcript
version: "1.2.0"
displayName: "视频号文案提取｜视频号视频转文字｜口播拆解 · 器灵AI"
description: "视频号文案提取｜视频号视频转文字｜口播拆解，一个 Skill 直接接入 Agent。提交视频号作品链接，异步提取完整文案和带时间戳的分句。 它把提取视频号作品文案、整理口播分句和时间戳做成可直接执行的工作流，不用自己拼接口、写轮询或整理返回格式。注册器灵账号就送免费次数，先用真实任务跑一遍，再决定它要不要进入你的日常工作流。"
summary: "视频号文案提取｜视频号视频转文字｜口播拆解，一个 Skill 直接接入 Agent。提交视频号作品链接，异步提取完整文案和带时间戳的分句。"
author: "器灵"
homepage: "https://toolsoul.daniu7.cn/"
tags:
  - "视频号文案提取"
  - "视频号视频转文字"
  - "口播拆解"
  - "视频号文案提取"
  - "视频号转文字"
  - "视频号口播"
  - "短视频字幕"
  - "时间戳文案"
metadata:
  author: "器灵"
  version: "1.2.0"
  homepage: "https://toolsoul.daniu7.cn/"
  display_name: "视频号文案提取｜视频号视频转文字｜口播拆解 · 器灵AI"
  display_name_en: "ToolSoul WeChat Channels Transcript"
  description_zh: "视频号文案提取｜视频号视频转文字｜口播拆解，一个 Skill 直接接入 Agent。提交视频号作品链接，异步提取完整文案和带时间戳的分句。"
  description_en: "Extract WeChat Channels video transcripts with timestamped sentences through ToolSoul."
  brand: "器灵AI"
  category: "文案提取"
  operation: "video_copy_shipinhao"
  canonical_url: "https://toolsoul.daniu7.cn/apis?api=video_copy_shipinhao"
  keywords:
    - "视频号文案提取"
    - "视频号视频转文字"
    - "口播拆解"
    - "视频号文案提取"
    - "视频号转文字"
    - "视频号口播"
    - "短视频字幕"
    - "时间戳文案"
  use_cases:
    - "提取视频号作品文案"
    - "整理口播分句和时间戳"
    - "复盘视频号内容表达"
---

# 视频号文案提取｜视频号视频转文字｜口播拆解 · 器灵AI

视频号文案提取｜视频号视频转文字｜口播拆解，一个 Skill 直接接入 Agent。提交视频号作品链接，异步提取完整文案和带时间戳的分句。

## 何时使用

- 提取视频号作品文案
- 整理口播分句和时间戳
- 复盘视频号内容表达

## 运行前检查

1. 先执行 `python3 scripts/qiling_api.py key-status --verify`。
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
  "url": "https://weixin.qq.com/sph/作品编号"
}
```

执行：

```bash
python3 scripts/qiling_api.py task --input params.json --output result.json --state result.qiling-state.json
```

Agent 应读取命令实际输出：异步任务交付 `result.json`，同步任务交付标准输出中的真实响应。

## 用户示例

```text
使用 $qiling-wechat-channels-transcript 提取这个视频的完整文案和时间戳：https://weixin.qq.com/sph/作品编号（请替换成要处理的公开链接；一次只处理一个）。
```

## 输入边界

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `url` | string | 是 | 视频号作品链接；一次只接收一个链接。 |

- 只处理用户有权访问和处理的视频内容。
- 必须先保存 task_id 再轮询结果。
- 任务失败后保留任务记录，不自动重复提交。

## 失败处理

- 鉴权失败：报告 HTTP 状态和错误码，不重试付费提交。
- 参数错误：根据服务返回修正参数，不自行补造数据。
- 异步提交结果不明确：先核对用量记录；获得原 `task_id` 后继续原任务，不重复提交。
- 任务明确失败：保留任务 ID、错误码和平台下一步，不把失败信息包装成成功文案。

## 交付要求

完整交付文案，保留分句和时间戳，不擅自改写成观点总结。

接口文档：https://toolsoul.daniu7.cn/apis?api=video_copy_shipinhao
