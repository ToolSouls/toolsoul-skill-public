# 中文文章去AI味｜降AI痕迹｜公众号文案改写 · 器灵AI

> 中文文章去AI味｜降AI痕迹｜公众号文案改写，一个 Skill 直接接入 Agent。为已有中文文章降低 AI 生成痕迹，同时保留原文段落和换行。

**注册器灵账号就送免费次数。** 先用真实任务验证效果，再决定是否把它加入日常 Agent 工作流。

## 直接对 Agent 说

```text
使用 $qiling-humanize-chinese，处理 article.md 并输出完整改文；保持原段落和换行，先做凭据检查，再运行 rewrite。
```

## 三步上手

1. 安装 `qiling-humanize-chinese`，进入 Skill 目录。
2. 运行 `python3 scripts/humanize.py key-status --verify`；需要授权时先完成 Key 配置。
3. 保存下方参数为 `params.json`，再执行 `python3 scripts/humanize.py rewrite --input article.md --output article.humanized.md`。

| 参数 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `text` | string | 是 | 需要改写的正文，1–2000 字符；长文由脚本分段。 |

示例参数：

```json
{
  "text": "人工智能正在改变我们的工作方式。它不仅提高了效率，也带来了新的挑战。"
}
```

## 结果怎么判断

交付完整成稿，而不是摘要。若只有部分分段完成，说明中断位置并继续查询原任务。

异步任务只有拿到 `result.json` 后才算完成。遇到鉴权、参数或任务错误时，按真实错误停止；
不要把状态说明、空白模板或模型猜测当成正式结果。

## 使用边界

- 不适合离线模拟或要求跳过真实接口的任务。
- 正文按 UTF-8 文本读取，提交时保留原始单换行、空行、缩进和首尾换行。
- 超过 2000 字符的文章会分段处理，每一段对应一次接口调用。
- 默认交付服务成稿；用户另行要求润色时，应说明检测截图对应的是服务原稿。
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
- [当前接口文档](https://toolsoul.daniu7.cn/apis?api=remove_ai)
- [注册并领取免费次数](https://toolsoul.daniu7.cn/account/api-keys)
