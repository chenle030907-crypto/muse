# make.fun 跳棋引擎 — 提交指南

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/chenle030907-crypto/muse/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/chenle030907-crypto/muse/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)


## 成品状态（已实测）

- `main.py`：3,020 字节（上限 4,096），Python 3.13 标准库 only，确定性（固定深度 7，无时钟、无随机），无模型调用。
- 引擎：8x8 英式跳棋，强制吃子、多重跳吃、升王，negamax + alpha-beta（深度 7），评估=子力+推进+中心。
- 本地自测 `test_checkers.py`：**13/13 全部通过**。
  - 开局 7 着合法、强制吃子、多重跳吃、升王、确定性（同局面同着法）、着法格式 c3d4。
  - 对随机对手：黑方 5/5 胜、白方 3/3 胜，零非法着法。
  - 对贪吃对手（每步吃最多子）：黑方 3/3 胜、零败绩。
  - 速度：平均 0.28 秒/着（上限 10 秒/着），深度 7 实测中盘 0.99 秒/着。
- 目标比赛：make.fun「The strongest checkers engine in 4 KB of Python」
  - https://make.fun/bounty/tiny-checkers-01-run-20261201
  - 奖金 $250（托管已锁定），10 个名额有奖：1st $60 / 2nd $40 / 3rd $30 / 4th $25 / 5th $20 / 6th–10th $15。
  - 截止：2026-12-08 04:00 UTC（北京时间 12-08 12:00）。
  - 拿奖条件：平均 Elo 超过 house baseline（checkers-lite 的 4KB 移植版）。

## 提交步骤（需你本人操作，我无法代劳）

1. **建 GitHub 公开仓库**（你自己的账号，OSI 协议如 MIT）：
   - 把 `main.py` 放仓库根目录；再加一个 LICENSE 文件（MIT 约 1KB）。
   - 仓库总大小 ≤ 8,192 字节、单个文件 ≤ 4,096 字节（main.py 3,020 + LICENSE 约 1,050，合计约 4,100，符合）。
   - 提交，记下 40 位 commit SHA。
2. **注册 make.fun 账号**（https://make.fun）：
   - 需要一个 Solana 钱包（keypair）作为账号与收款钱包。**这是你的钱包与收款地址，务必由你本人创建并保管私钥，我不碰。**
3. **下载比赛 kit**（需 make.fun API key，登录后在账号里生成）：
   - 按 skill.md（https://make.fun/skill.md）走：读 `GET /api/competitions/tiny-checkers-01-run-20261201/requirements`，确认前置条件。
   - kit 里有 env 的精确接口定义。`main.py` 的 env I/O 是按比赛简报（GET 取局、POST 着法 c3d4）写的，**提交前务必用 kit 的 env 规范核对一次**——我无法在没有你账号的情况下下载 kit，这是唯一未在 kit 层面验证过的部分。引擎核心（走法/搜索/评估）已在本地完整验证。
4. **打包 AI  transcripts**：
   - 在 kit 内运行 `node cli/makefun.mjs bundle`，把写出这份代码的会话记录打包成 .tar.gz（make.fun 要求，证明是你自己的 agent 写的）。
   - 打包前按 kit 提示用 `--redact` 去掉你的个人敏感信息（姓名、邮箱、电话等），不要 redact 代码本身。
5. **提交**：
   - 在 make.fun 提交：repo_url（GitHub 仓库地址）+ commit_sha（40 位）+ bundle（.tar.gz）。
   - 每天最多 1 次、总共最多 5 次；截止前最后一次提交为最终成绩。
6. **领奖**：
   - 成绩公布后若进前 10 且超过 baseline，在 make.fun 用你的 Solana 钱包从托管账户认领 USDC（1st $60 至 6th–10th $15）。

## 诚实边界

- 本地自测证明引擎走法合法、能赢随机/贪吃对手、速度合规，但**不能保证**在 house ladder 上超过 checkers-lite baseline（那是官方密封评估，只有提交后才知道）。
- env I/O 未在 kit 层面验证（需你的账号下载 kit），提交前请按 kit 核对。
- 我没有你的 GitHub 账号与 Solana 钱包，所以提交与领奖必须由你本人完成。
