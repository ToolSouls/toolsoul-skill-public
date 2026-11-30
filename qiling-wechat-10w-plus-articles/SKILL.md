---
name: qiling-wechat-10w-plus-articles
slug: qiling-wechat-10w-plus-articles
version: "1.1.0"
displayName: "公众号10W+文章｜十万加爆文库｜选题对标 · 器灵AI"
description: "公众号10W+文章｜十万加爆文库｜选题对标，一个 Skill 直接接入 Agent。按内容分类和日期获取公众号 10W+ 阅读文章推荐，单次跨度不超过 60 天。 它把查找指定分类的公众号 10W+ 文章、做公众号标题和选题对标做成可直接执行的工作流，不用自己拼接口、写轮询或整理返回格式。注册器灵账号就送免费次数，先用真实任务跑一遍，再决定它要不要进入你的日常工作流。"
summary: "公众号10W+文章｜十万加爆文库｜选题对标，一个 Skill 直接接入 Agent。按内容分类和日期获取公众号 10W+ 阅读文章推荐，单次跨度不超过 60 天。"
author: "器灵"
homepage: "https://toolsoul.daniu7.cn/"
tags:
  - "公众号10W+文章"
  - "十万加爆文库"
  - "选题对标"
  - "公众号10W+"
  - "十万加文章"
  - "公众号爆文库"
  - "高阅读文章"
  - "公众号对标"
metadata:
  author: "器灵"
  version: "1.1.0"
  homepage: "https://toolsoul.daniu7.cn/"
  display_name: "公众号10W+文章｜十万加爆文库｜选题对标 · 器灵AI"
  display_name_en: "ToolSoul WeChat 100k+ Article Finder"
  description_zh: "公众号10W+文章｜十万加爆文库｜选题对标，一个 Skill 直接接入 Agent。按内容分类和日期获取公众号 10W+ 阅读文章推荐，单次跨度不超过 60 天。"
  description_en: "Find WeChat Official Account articles reported at 100k+ reads through ToolSoul for editorial benchmarking."
  brand: "器灵AI"
  category: "爆款内容"
  operation: "wechat_10w_articles"
  canonical_url: "https://toolsoul.daniu7.cn/apis?api=wechat_10w_articles"
  keywords:
    - "公众号10W+文章"
    - "十万加爆文库"
    - "选题对标"
    - "公众号10W+"
    - "十万加文章"
    - "公众号爆文库"
    - "高阅读文章"
    - "公众号对标"
  use_cases:
    - "查找指定分类的公众号 10W+ 文章"
    - "做公众号标题和选题对标"
    - "整理一段时间内的高阅读样本"
---

# 公众号10W+文章｜十万加爆文库｜选题对标 · 器灵AI

> 公众号10W+文章｜十万加爆文库｜选题对标，一个 Skill 直接接入 Agent。按内容分类和日期获取公众号 10W+ 阅读文章推荐，单次跨度不超过 60 天。

**注册器灵账号就送免费次数。** 先用真实任务验证效果，再决定是否把它加入日常 Agent 工作流。

## 一个 Skill，解决一类重复动作

选定平台、日期和分类后，让 Agent 拉取榜单，再按选题、标题和互动表现做结构化对比。

这不是一段泛泛的提示词，而是一条已经封装好接口、参数、错误处理和结果交付的完整工作流。安装后，Agent 知道什么时候调用、该传什么参数，以及结果回来后该怎么整理。

## 你可以直接这样问

```text
使用 $qiling-wechat-10w-plus-articles，帮我查询「公众号10W+文章」，按真实结果整理成适合爆款内容的清单，并给出下一步建议。
```

还可以把你自己的真实需求直接说出来，例如：

- 查找指定分类的公众号 10W+ 文章
- 做公众号标题和选题对标
- 整理一段时间内的高阅读样本

## 为什么值得安装

- **更容易被发现**：标题自然覆盖公众号10W+文章、十万加爆文库、选题对标等多个真实使用场景。
- **结果能接下一步**：拿到热点、榜单或文案后，可以继续让 Agent 做选题、拆解、归类和创作。
- **真实接口驱动**：返回数据来自器灵在线 API，不靠模型猜平台内容。
- **先试用再决定**：注册器灵账号就送免费次数，适合先实测再长期使用。

## 三步上手

1. 在 SkillHub 安装 `qiling-wechat-10w-plus-articles`。
2. 注册或登录器灵账号，领取免费试用次数并完成 API Key 授权。先运行 `key-status --verify` 自检：
   支持 `ql_` 开头的当前 Key（常见为 24 字符）和 `qk_` 开头的兼容格式。
   如果用户已在对话中提供 Key，只将它放入本次命令的 `QILING_API_KEY` 或
   `TOOLSOUL_API_KEY` 环境变量。无浏览器环境可用
   `configure --from-stdin` 从管道读取 Key；不要输出密钥。`configured=false`
   时先索取完整 Key 或完成授权，不要提交任务，也不要把缺少 Key 当作最终交付。
3. 对 Agent 说出你的平台、日期、关键词或链接，例如：

```text
使用 $qiling-wechat-10w-plus-articles，帮我查询「公众号10W+文章」，按真实结果整理成适合爆款内容的清单，并给出下一步建议。
```

## 输入

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `type` | string | 是 | 内容分类，例如知识百科、科技数码、总排名。 |
| `startDate` | string | 是 | 开始日期，格式 yyyy-MM-dd。 |
| `endDate` | string | 是 | 结束日期，格式 yyyy-MM-dd，查询跨度不超过 60 天。 |

示例参数：

```json
{
  "type": "知识百科",
  "startDate": "2026-11-01",
  "endDate": "2026-11-30"
}
```

## 你会得到什么

展示分类、日期、文章标题和账号，必要时按主题归类，不虚构阅读数据。

## 适合谁

- 想提升选题、追热点和内容研究效率的创作者。
- 希望把平台数据接进 Agent 工作流的自媒体运营者。
- 需要批量整理公开内容、榜单或视频文案的团队。

## 使用边界

- 单次日期跨度不超过 60 天。
- 10W+ 指平台榜单统计口径，不保证文章在其他渠道达到同一阅读量。
- 不要从标题或阅读量推断文章事实一定可靠。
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
- [当前接口文档](https://toolsoul.daniu7.cn/apis?api=wechat_10w_articles)
- [注册并领取免费次数](https://toolsoul.daniu7.cn/account/api-keys)
