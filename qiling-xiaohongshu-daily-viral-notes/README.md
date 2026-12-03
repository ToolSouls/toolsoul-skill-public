# 小红书每日爆款榜｜小红书日榜｜笔记选题 · 器灵AI

> 小红书每日爆款榜｜小红书日榜｜笔记选题，一个 Skill 直接接入 Agent。按日期和分类查询小红书每日爆款笔记榜单，日期仅限近 30 天。

**注册器灵账号就送免费次数。** 先用真实任务验证效果，再决定是否把它加入日常 Agent 工作流。

## 直接对 Agent 说

```text
使用 $qiling-xiaohongshu-daily-viral-notes 查询「小红书每日爆款榜」，按我给出的日期和分类调用真实接口，并返回原始结果。
```

## 三步上手

1. 安装 `qiling-xiaohongshu-daily-viral-notes`，进入 Skill 目录。
2. 运行 `python3 scripts/qiling_api.py key-status --verify`；需要授权时先完成 Key 配置。
3. 保存下方参数为 `params.json`，再执行 `python3 scripts/qiling_api.py call --input params.json`。

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `rankDate` | string | 是 | 榜单日期，格式 yyyy-MM-dd，只能查询近 30 天。 |
| `category` | string | 是 | 内容分类，例如综合全部。 |

示例参数：

```json
{
  "rankDate": "2026-11-29",
  "category": "综合全部"
}
```

## 结果怎么判断

展示日期、分类、排名和实际指标，并避免把日榜热度外推为长期趋势。

异步任务只有拿到 `result.json` 后才算完成。遇到鉴权、参数或任务错误时，按真实错误停止；
不要把状态说明、空白模板或模型猜测当成正式结果。

## 使用边界

- 不适合离线模拟或要求跳过真实接口的任务。
- 只能查询最近 30 天。
- 日期固定使用 yyyy-MM-dd。
- 榜单结果不代表账号或内容的长期表现。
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
- [当前接口文档](https://toolsoul.daniu7.cn/apis?api=xhs_daily_viral_notes)
- [注册并领取免费次数](https://toolsoul.daniu7.cn/account/api-keys)
