---
name: qiling-wechat-10w-plus-articles
slug: qiling-wechat-10w-plus-articles
version: "1.2.0"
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
  version: "1.2.0"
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

公众号10W+文章｜十万加爆文库｜选题对标，一个 Skill 直接接入 Agent。按内容分类和日期获取公众号 10W+ 阅读文章推荐，单次跨度不超过 60 天。

## 何时使用

- 查找指定分类的公众号 10W+ 文章
- 做公众号标题和选题对标
- 整理一段时间内的高阅读样本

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
  "type": "知识百科",
  "startDate": "2026-11-01",
  "endDate": "2026-11-30"
}
```

执行：

```bash
python3 scripts/qiling_api.py call --input params.json
```

Agent 应读取命令实际输出：异步任务交付 `result.json`，同步任务交付标准输出中的真实响应。

## 用户示例

```text
使用 $qiling-wechat-10w-plus-articles 查询「公众号10W+文章」，按我给出的日期和分类调用真实接口，并返回原始结果。
```

## 输入边界

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `type` | string | 是 | 内容分类，例如知识百科、科技数码、总排名。 |
| `startDate` | string | 是 | 开始日期，格式 yyyy-MM-dd。 |
| `endDate` | string | 是 | 结束日期，格式 yyyy-MM-dd，查询跨度不超过 60 天。 |

- 单次日期跨度不超过 60 天。
- 10W+ 指平台榜单统计口径，不保证文章在其他渠道达到同一阅读量。
- 不要从标题或阅读量推断文章事实一定可靠。

## 失败处理

- 鉴权失败：报告 HTTP 状态和错误码，不重试付费提交。
- 参数错误：根据服务返回修正参数，不自行补造数据。
- 异步提交结果不明确：先核对用量记录；获得原 `task_id` 后继续原任务，不重复提交。
- 任务明确失败：保留任务 ID、错误码和平台下一步，不把失败信息包装成成功文案。

## 交付要求

展示分类、日期、文章标题和账号，必要时按主题归类，不虚构阅读数据。

接口文档：https://toolsoul.daniu7.cn/apis?api=wechat_10w_articles
