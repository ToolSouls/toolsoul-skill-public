---
name: qiling-short-video-downloader
slug: qiling-short-video-downloader
version: "1.1.0"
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
  version: "1.1.0"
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

> 短视频下载器｜抖音视频解析｜小红书图文下载，一个 Skill 直接接入 Agent。解析抖音、快手、B站、视频号、小红书等平台的公开短视频或图文链接。

**注册器灵账号就送免费次数。** 先用真实任务验证效果，再决定是否把它加入日常 Agent 工作流。

## 一个 Skill，解决一类重复动作

把公开作品链接发给 Agent，先拿到媒体信息，再按标题、封面和直链整理素材。

这不是一段泛泛的提示词，而是一条已经封装好接口、参数、错误处理和结果交付的完整工作流。安装后，Agent 知道什么时候调用、该传什么参数，以及结果回来后该怎么整理。

## 你可以直接这样问

```text
使用 $qiling-short-video-downloader，帮我查询「短视频下载器」，按真实结果整理成适合视频下载的清单，并给出下一步建议。
```

还可以把你自己的真实需求直接说出来，例如：

- 解析公开短视频分享链接
- 获取公开图文的图片链接与标题
- 整理自有或已获授权的内容素材

## 为什么值得安装

- **更容易被发现**：标题自然覆盖短视频下载器、抖音视频解析、小红书图文下载等多个真实使用场景。
- **结果能接下一步**：拿到热点、榜单或文案后，可以继续让 Agent 做选题、拆解、归类和创作。
- **真实接口驱动**：返回数据来自器灵在线 API，不靠模型猜平台内容。
- **先试用再决定**：注册器灵账号就送免费次数，适合先实测再长期使用。

## 三步上手

1. 在 SkillHub 安装 `qiling-short-video-downloader`。
2. 注册或登录器灵账号，领取免费试用次数并完成 API Key 授权。先运行 `key-status --verify` 自检：
   支持 `ql_` 开头的当前 Key（常见为 24 字符）和 `qk_` 开头的兼容格式。
   如果用户已在对话中提供 Key，只将它放入本次命令的 `QILING_API_KEY` 或
   `TOOLSOUL_API_KEY` 环境变量。无浏览器环境可用
   `configure --from-stdin` 从管道读取 Key；不要输出密钥。`configured=false`
   时先索取完整 Key 或完成授权，不要提交任务，也不要把缺少 Key 当作最终交付。
3. 对 Agent 说出你的平台、日期、关键词或链接，例如：

```text
使用 $qiling-short-video-downloader，帮我查询「短视频下载器」，按真实结果整理成适合视频下载的清单，并给出下一步建议。
```

## 输入

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `url` | string | 是 | 短视频或图文作品的公开分享链接。 |

示例参数：

```json
{
  "url": "https://www.douyin.com/video/作品编号"
}
```

## 你会得到什么

展示标题、封面和可用的媒体地址。需要保存文件时，只下载响应中实际存在的 URL。

## 适合谁

- 想提升选题、追热点和内容研究效率的创作者。
- 希望把平台数据接进 Agent 工作流的自媒体运营者。
- 需要批量整理公开内容、榜单或视频文案的团队。

## 使用边界

- 只处理公开链接，并尊重平台条款、版权和访问控制。
- 接口结果结构由平台决定；不要猜测不存在的下载字段。
- 仅在用户要求保存时下载媒体，并遵循用户指定的目录。
- 数据通过器灵在线服务处理；首次使用时先确认你的材料是否适合上传。
- 平台数据具有时效性，报告中应注明调用时间和查询范围。

## 常见问题

### 这是一个提示词模板吗？

不是。它包含真实接口调用、参数说明、凭据保护和结果处理规则，安装后由 Agent 按工作流执行。

### 怎么免费试用？

注册器灵账号就送免费次数，具体权益以器灵账户页为准。可以先用免费次数跑真实任务。

### 适合持续使用吗？

适合重复做同类工作的人。第一次用于验证，后续可以固定为选题、内容复盘或素材整理的常规步骤。

### 结果能直接用于发布吗？

建议把结果当作高质量线索和素材，再做事实核验、品牌校对和人工判断。

## 官方入口

- [器灵AI官网](https://toolsoul.daniu7.cn/)
- [全部 API](https://toolsoul.daniu7.cn/apis)
- [当前接口文档](https://toolsoul.daniu7.cn/apis?api=short_video_downloader)
- [注册并领取免费次数](https://toolsoul.daniu7.cn/account/api-keys)
