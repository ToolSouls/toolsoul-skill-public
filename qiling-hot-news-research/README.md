# 热点信息扩充｜选题调研｜新闻来源汇总 · 器灵AI

> 热点信息扩充｜选题调研｜新闻来源汇总，一个 Skill 直接接入 Agent。按主题汇总近期公开信息，获得去重、排序后的热点概览、要点和来源。

**注册器灵账号就送免费次数。** 先用真实任务验证效果，再决定是否把它加入日常 Agent 工作流。

## 直接对 Agent 说

```text
使用 $qiling-hot-news-research 查询「热点信息扩充」，按我给出的日期和分类调用真实接口，并返回原始结果。
```

## 三步上手

1. 安装 `qiling-hot-news-research`，进入 Skill 目录。
2. 运行 `python3 scripts/qiling_api.py key-status --verify`；需要授权时先完成 Key 配置。
3. 保存下方参数为 `params.json`，再执行 `python3 scripts/qiling_api.py call --input params.json`。

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `topic` | string | 是 | 需要扩充的热点主题，1–64 字符。 |
| `keywords` | array | 否 | 关注关键词，最多 8 个，每个 1–20 字符。 |
| `count` | integer | 否 | 返回来源条数，1–20，默认 5。 |

示例参数：

```json
{
  "topic": "AI 工具最新热点",
  "keywords": [
    "智能体",
    "大模型"
  ],
  "count": 5
}
```

## 结果怎么判断

先给出日期明确的热点概览，再列关键点和来源。区分平台返回内容与自己的分析。

异步任务只有拿到 `result.json` 后才算完成。遇到鉴权、参数或任务错误时，按真实错误停止；
不要把状态说明、空白模板或模型猜测当成正式结果。

## 使用边界

- 不适合离线模拟或要求跳过真实接口的任务。
- 无结果或失败时按平台规则处理；注册器灵账号即送免费试用次数。
- 来源与发布时间应照实展示，不补造接口未返回的事实。
- 平台整理结果可作为调研线索，重要事实仍应打开原始来源复核。
- 数据通过器灵在线服务 `https://toolsoul.daniu7.cn` 处理。
- 平台结果具有时效性；交付时应保留实际查询时间、日期范围和分类条件。

## 常见问题

### 怎么免费试用？

注册器灵账号就送免费次数，具体权益以器灵账户页为准。先运行接口自检，再跑一个真实任务。

### 没有 API Key 会怎样？

`key-status --verify` 会返回 `configured=false`。此时应配置 `ql_` 或兼容 `qk_` Key；
不会创建业务任务，也不会生成伪造结果。

### 中断后要重新提交吗？

不要。异步 Skill 会保存原任务 ID；重新运行相同命令会继续查询原任务。

## 官方入口

- [器灵AI官网](https://toolsoul.daniu7.cn/)
- [全部 API](https://toolsoul.daniu7.cn/apis)
- [当前接口文档](https://toolsoul.daniu7.cn/apis?api=hot_news)
- [注册并领取免费次数](https://toolsoul.daniu7.cn/account/api-keys)
