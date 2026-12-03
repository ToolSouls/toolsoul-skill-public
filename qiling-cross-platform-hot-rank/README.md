# 跨平台热点榜｜全网热搜查询｜多平台选题 · 器灵AI

> 跨平台热点榜｜全网热搜查询｜多平台选题，一个 Skill 直接接入 Agent。按平台和日期查询快手、抖音、小红书、微博、百度、B站、知乎、今日头条热点榜。

**注册器灵账号就送免费次数。** 先用真实任务验证效果，再决定是否把它加入日常 Agent 工作流。

## 直接对 Agent 说

```text
使用 $qiling-cross-platform-hot-rank 查询「跨平台热点榜」，按我给出的日期和分类调用真实接口，并返回原始结果。
```

## 三步上手

1. 安装 `qiling-cross-platform-hot-rank`，进入 Skill 目录。
2. 运行 `python3 scripts/qiling_api.py key-status --verify`；需要授权时先完成 Key 配置。
3. 保存下方参数为 `params.json`，再执行 `python3 scripts/qiling_api.py call --input params.json`。

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `platform` | integer | 是 | 平台编号：1快手、2抖音、6小红书、5微博、7百度、8B站、9知乎、10今日头条。 |
| `startDate` | string | 是 | 起始日期，格式 yyyy-MM-dd。 |
| `endDate` | string | 是 | 截止日期，格式 yyyy-MM-dd。 |

示例参数：

```json
{
  "platform": 2,
  "startDate": "2026-11-01",
  "endDate": "2026-11-07"
}
```

## 结果怎么判断

保留平台、日期、标题、排名和接口提供的指标；跨平台比较时说明口径差异。

异步任务只有拿到 `result.json` 后才算完成。遇到鉴权、参数或任务错误时，按真实错误停止；
不要把状态说明、空白模板或模型猜测当成正式结果。

## 使用边界

- 不适合离线模拟或要求跳过真实接口的任务。
- 平台编号必须使用接口定义的数字，不能把名称直接传给 platform。
- 日期格式固定为 yyyy-MM-dd，并应说明查询时间范围。
- 跨平台指标口径可能不同，不建议直接按单一数值等量比较。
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
- [当前接口文档](https://toolsoul.daniu7.cn/apis?api=platform_hot_rank)
- [注册并领取免费次数](https://toolsoul.daniu7.cn/account/api-keys)
