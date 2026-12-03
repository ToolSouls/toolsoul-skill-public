# B站视频文案提取｜B站视频转文字｜时间戳字幕 · 器灵AI

> B站视频文案提取｜B站视频转文字｜时间戳字幕，一个 Skill 直接接入 Agent。提交 B 站视频链接，异步提取完整文案和带时间戳的分句。

**注册器灵账号就送免费次数。** 先用真实任务验证效果，再决定是否把它加入日常 Agent 工作流。

## 直接对 Agent 说

```text
使用 $qiling-bilibili-video-transcript 提取这个视频的完整文案和时间戳：https://www.bilibili.com/video/BV作品编号（请替换成要处理的公开链接；一次只处理一个）。
```

## 三步上手

1. 安装 `qiling-bilibili-video-transcript`，进入 Skill 目录。
2. 运行 `python3 scripts/qiling_api.py key-status --verify`；需要授权时先完成 Key 配置。
3. 保存下方参数为 `params.json`，再执行 `python3 scripts/qiling_api.py task --input params.json --output result.json --state result.qiling-state.json`。

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `url` | string | 是 | B 站视频作品地址；一次只接收一个链接。 |

示例参数：

```json
{
  "url": "https://www.bilibili.com/video/BV作品编号"
}
```

## 结果怎么判断

交付完整文案；若结果含 time、timestamp 或分句数组，按原时间顺序呈现。

异步任务只有拿到 `result.json` 后才算完成。遇到鉴权、参数或任务错误时，按真实错误停止；
不要把状态说明、空白模板或模型猜测当成正式结果。

## 使用边界

- 不适合一次传入多个视频链接。需要处理多条视频时，请逐条执行，每条使用独立输出文件。
- 任务查询会复用原任务，不会因等待而重复提交。
- 只处理用户有权访问和处理的公开或已授权视频。
- 默认完整保留文案和时间戳，不在未要求时删改。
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
- [当前接口文档](https://toolsoul.daniu7.cn/apis?api=video_copy_bilibili)
- [注册并领取免费次数](https://toolsoul.daniu7.cn/account/api-keys)
