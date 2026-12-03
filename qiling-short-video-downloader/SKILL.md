---
name: qiling-short-video-downloader
slug: qiling-short-video-downloader
version: "1.2.0"
displayName: "短视频下载器｜抖音视频解析｜小红书图文下载 · 器灵AI"
description: "短视频下载器｜抖音视频解析｜小红书图文下载，一个 Skill 直接接入 Agent。解析抖音、快手、B站、视频号、小红书等平台的公开短视频或图文链接。 它把解析公开短视频分享链接、获取公开图文的图片链接与标题做成可直接执行的工作流，不用自己拼接口、写轮询或整理返回格式。注册器灵账号就送免费次数，先用真实任务跑一遍，再决定它要不要进入你的日常工作流。"
summary: "短视频下载器｜抖音视频解析｜小红书图文下载，一个 Skill 直接接入 Agent。解析抖音、快手、B站、视频号、小红书等平台的公开短视频或图文链接。"
author: "器灵"
homepage: "https://toolsoul.daniu7.cn/"
tags:
  - "短视频下载器"
  - "抖音视频解析"
  - "小红书图文下载"
  - "短视频下载"
  - "抖音下载"
  - "小红书图文下载"
  - "视频直链"
  - "素材解析"
metadata:
  author: "器灵"
  version: "1.2.0"
  homepage: "https://toolsoul.daniu7.cn/"
  display_name: "短视频下载器｜抖音视频解析｜小红书图文下载 · 器灵AI"
  display_name_en: "ToolSoul Short Video Downloader"
  description_zh: "短视频下载器｜抖音视频解析｜小红书图文下载，一个 Skill 直接接入 Agent。解析抖音、快手、B站、视频号、小红书等平台的公开短视频或图文链接。"
  description_en: "Use ToolSoul to resolve public social-video and image-post links into media URLs, covers, and titles for legitimate asset organization."
  brand: "器灵AI"
  category: "视频下载"
  operation: "short_video_downloader"
  canonical_url: "https://toolsoul.daniu7.cn/apis?api=short_video_downloader"
  keywords:
    - "短视频下载器"
    - "抖音视频解析"
    - "小红书图文下载"
    - "短视频下载"
    - "抖音下载"
    - "小红书图文下载"
    - "视频直链"
    - "素材解析"
  use_cases:
    - "解析公开短视频分享链接"
    - "获取公开图文的图片链接与标题"
    - "整理自有或已获授权的内容素材"
---

# 短视频下载器｜抖音视频解析｜小红书图文下载 · 器灵AI

短视频下载器｜抖音视频解析｜小红书图文下载，一个 Skill 直接接入 Agent。解析抖音、快手、B站、视频号、小红书等平台的公开短视频或图文链接。

## 何时使用

- 解析公开短视频分享链接
- 获取公开图文的图片链接与标题
- 整理自有或已获授权的内容素材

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
  "url": "https://www.douyin.com/video/作品编号"
}
```

执行：

```bash
python3 scripts/qiling_api.py call --input params.json
```

Agent 应读取命令实际输出：异步任务交付 `result.json`，同步任务交付标准输出中的真实响应。

## 用户示例

```text
使用 $qiling-short-video-downloader 查询「短视频下载器」，按我给出的日期和分类调用真实接口，并返回原始结果。
```

## 输入边界

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `url` | string | 是 | 短视频或图文作品的公开分享链接。 |

- 只处理公开链接，并尊重平台条款、版权和访问控制。
- 接口结果结构由平台决定；不要猜测不存在的下载字段。
- 仅在用户要求保存时下载媒体，并遵循用户指定的目录。

## 失败处理

- 鉴权失败：报告 HTTP 状态和错误码，不重试付费提交。
- 参数错误：根据服务返回修正参数，不自行补造数据。
- 异步提交结果不明确：先核对用量记录；获得原 `task_id` 后继续原任务，不重复提交。
- 任务明确失败：保留任务 ID、错误码和平台下一步，不把失败信息包装成成功文案。

## 交付要求

展示标题、封面和可用的媒体地址。需要保存文件时，只下载响应中实际存在的 URL。

接口文档：https://toolsoul.daniu7.cn/apis?api=short_video_downloader
