# 小红书爆款笔记洞察｜小红书选题｜笔记互动分析 · 器灵AI

> 小红书爆款笔记洞察｜小红书选题｜笔记互动分析，一个 Skill 直接接入 Agent。按关键词或日期洞察小红书爆款笔记与互动表现。

**注册器灵账号就送免费次数。** 先用真实任务验证效果，再决定是否把它加入日常 Agent 工作流。

## 直接对 Agent 说

```text
使用 $qiling-xiaohongshu-viral-note-insights 查询「小红书爆款笔记洞察」，按我给出的日期和分类调用真实接口，并返回原始结果。
```

## 三步上手

1. 安装 `qiling-xiaohongshu-viral-note-insights`，进入 Skill 目录。
2. 运行 `python3 scripts/qiling_api.py key-status --verify`；需要授权时先完成 Key 配置。
3. 保存下方参数为 `params.json`，再执行 `python3 scripts/qiling_api.py call --input params.json`。

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `keyword` | string | 否 | 搜索关键词；不传则按互动数返回热门数据。 |
| `pageNum` | integer | 否 | 页码，默认 1。 |
| `pageSize` | integer | 否 | 每页条数，默认 10，最大 50。 |
| `startDate` | string | 否 | 开始日期，格式 yyyy-MM-dd。 |
| `endDate` | string | 否 | 结束日期，格式 yyyy-MM-dd。 |

示例参数：

```json
{
  "keyword": "通勤穿搭",
  "pageNum": 1,
  "pageSize": 10,
  "startDate": "2026-11-01",
  "endDate": "2026-11-30"
}
```

## 结果怎么判断

先给关键词和日期范围，再列标题、作者、互动指标与链接；按指标归纳模式。

异步任务只有拿到 `result.json` 后才算完成。遇到鉴权、参数或任务错误时，按真实错误停止；
不要把状态说明、空白模板或模型猜测当成正式结果。

## 使用边界

- 不适合离线模拟或要求跳过真实接口的任务。
- pageSize 最大为 50。
- 不传 keyword 时，接口按互动数返回热门数据。
- 互动指标不等于转化或内容质量，结论应与样本口径一致。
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
- [当前接口文档](https://toolsoul.daniu7.cn/apis?api=xhs_viral_notes_insight)
- [注册并领取免费次数](https://toolsoul.daniu7.cn/account/api-keys)
