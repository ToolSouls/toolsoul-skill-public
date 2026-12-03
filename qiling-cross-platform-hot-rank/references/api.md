# 跨平台热点榜｜全网热搜查询｜多平台选题接口参考

来源：[器灵 API 文档](https://toolsoul.daniu7.cn/apis?api=platform_hot_rank)，在线目录核对日期：2026-12-03。

## 请求

| 项目 | 值 |
|---|---|
| 方法 | POST |
| 地址 | `https://toolsoul.daniu7.cn/api/v1/open/call/platform_hot_rank` |
| 鉴权 | 请求头 `x-api-key: <用户 API Key>` |
| 内容类型 | `application/json` |
| 调用方式 | 同步返回 |

用户 Key 支持 `ql_` 当前格式（常见为 `ql_` 加 21 个字符，共 24 字符）和
`qk_` 兼容格式。先运行 `key-status --verify`，通过一次不会计费的任务查询确认
凭据真实可用。若用户已在当前对话提供 Key，只将其放入 `QILING_API_KEY` 或
`TOOLSOUL_API_KEY` 环境变量；无浏览器环境的 Agent 也可通过
`configure --from-stdin` 从管道保存 Key。不要输出密钥或用“缺少 Key”生成缺口说明。

## 参数

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `platform` | integer | 是 | 平台编号：1快手、2抖音、6小红书、5微博、7百度、8B站、9知乎、10今日头条。 |
| `startDate` | string | 是 | 起始日期，格式 yyyy-MM-dd。 |
| `endDate` | string | 是 | 截止日期，格式 yyyy-MM-dd。 |

示例请求体：

```json
{
  "platform": 2,
  "startDate": "2026-11-01",
  "endDate": "2026-11-07"
}
```

## 返回

同步接口的通用外层字段包括：

| 字段 | 类型 | 说明 |
|---|---|---|
| `call_id` | string | 本次调用记录编号 |
| `result` | object | 接口业务结果 |
| `charged` | string | 本次实际扣费 |
| `balance` | string | 扣费后的调用余额 |

异步接口提交后返回 `call_id`、`task_id`、`status`、`charged`、`balance`。查询地址为 `GET /api/v1/open/tasks/{task_id}`。同步接口直接返回 `call_id`、业务字段、`charged` 和 `balance`。

接口未公开完整业务结果结构时，只展示实际返回字段，不补造字段或摘要。

## 常见错误

| HTTP | 代码 | 处理 |
|---|---|---|
| 401 | `INVALID_API_KEY` | 检查完整 Key、重置或删除状态 |
| 402 | `INSUFFICIENT_BALANCE` | 检查账户余额和权益 |
| 403 | `API_KEY_DISABLED` / `ENDPOINT_NOT_ALLOWED` | 到密钥页处理启用状态或接口权限 |
| 404 | `ENDPOINT_NOT_FOUND` / `TASK_NOT_FOUND` | 核对接口状态、任务 ID 和账号归属 |
| 429 | `RATE_LIMITED` | 遵守 `Retry-After`；付费提交不自动重试 |
| 503 | `UPSTREAM_UNAVAILABLE` | 服务暂不可用，保留原任务记录 |
