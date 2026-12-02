# make.fun 跳棋引擎

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/chenle030907-crypto/muse/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/chenle030907-crypto/muse/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

8x8 英式跳棋引擎，`main.py` 3,020 字节（上限 4,096），Python 3.13 标准库，确定性深度 7 negamax + alpha-beta，评估=子力+推进+中心。强制吃子、多重跳吃、升王。本地自测 13/13 通过：对随机对手黑方 5/5、白方 3/3 胜，对贪吃对手 3/3 胜，平均 0.28 秒/着。

比赛：[make.fun「The strongest checkers engine in 4 KB of Python」](https://make.fun/bounty/tiny-checkers-01-run-20261201)，奖金 $250，10 名有奖（1st $60 至 6th–10th $15），截止 2026-12-08 04:00 UTC。拿奖条件：平均 Elo 超过 house baseline。

本地自测证明走法合法、能赢随机/贪吃对手、速度合规，但不能保证超过 house baseline（官方密封评估，提交后才知道）。
