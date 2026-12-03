# 微博热搜查询｜微博实时热榜｜社媒选题 · 器灵AI

> 微博热搜查询｜微博实时热榜｜社媒选题，一个 Skill 直接接入 Agent。获取微博实时热搜榜，快速了解当前公共讨论焦点。

**注册器灵账号就送免费次数。** 先用真实任务验证效果，再决定是否把它加入日常 Agent 工作流。

## 直接对 Agent 说

```text
使用 $qiling-weibo-hot-search 查询「微博热搜查询」，按我给出的日期和分类调用真实接口，并返回原始结果。
```

## 三步上手

1. 安装 `qiling-weibo-hot-search`，进入 Skill 目录。
2. 运行 `python3 scripts/qiling_api.py key-status --verify`；需要授权时先完成 Key 配置。
3. 保存下方参数为 `params.json`，再执行 `python3 scripts/qiling_api.py call`。

该接口不需要额外业务参数。

示例参数：

```json
{}
```

## 结果怎么判断

按接口返回顺序列出热搜与可用指标，并注明这是接口调用时的榜单快照。

异步任务只有拿到 `result.json` 后才算完成。遇到鉴权、参数或任务错误时，按真实错误停止；
不要把状态说明、空白模板或模型猜测当成正式结果。

## 使用边界

- 不适合离线模拟或要求跳过真实接口的任务。
- 接口无公开业务参数，提交空 JSON 对象即可。
- 热搜具有实时性，不把历史截图当作当前榜单。
- 涉及争议话题时，应核对原始来源再作事实判断。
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
- [当前接口文档](https://toolsoul.daniu7.cn/apis?api=weibo_hot_search)
- [注册并领取免费次数](https://toolsoul.daniu7.cn/account/api-keys)
