# 4 KB 英式跳棋引擎

[![make.fun 比赛](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![练习榜排名](https://make.fun/badge/tiny-checkers-01-run-20261201/qiuxf72-stack/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard)
[![奖金](https://make.fun/badge/tiny-checkers-01-run-20261201/qiuxf72-stack/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

适用于 `tiny-checkers-01-run-20261201`。入口 `main.py` 只用 Python 3.13 标准库，通过 `MAKEFUN_ENV_URL` 连接裁判。

位棋盘支持强制吃子、连跳及升王。对手棋子和空落点先用位移筛出起跳格，连跳逐段判定。搜索使用逐步加深、α–β 剪枝、置换表和吃子延伸。排序靠后的安静走法先浅搜，可能提高下界时以原深度复核。

每步最多 36,000 个节点。连续 24 个半回合未吃子或总步数只剩不到 308 时，预算降至 26,000。若加深搜索耗尽节点预算，保留该层已完整搜索的最佳根着法。估值考虑棋子位置、王棋机动性和和棋时钟。搜索不读取墙钟。沿用 MIT 许可证。
