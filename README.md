# 4 KB 英式跳棋引擎（v9g-texel）

[![make.fun 比赛](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![练习榜排名](https://make.fun/badge/tiny-checkers-01-run-20261201/qiuxf72-stack/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard)
[![奖金](https://make.fun/badge/tiny-checkers-01-run-20261201/qiuxf72-stack/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

适用于 `tiny-checkers-01-run-20261201`。入口 `main.py` 仅使用 Python 3.13 标准库，通过 `MAKEFUN_ENV_URL` 长连接复用与裁判通信，由可读源码经同赛工具包 `makefun compress` 打包生成（3,916 字节）。

## 搜索与评估

- 基于 `B-lmr`（晚着减深门槛 `ix > 1 and dp > 2`）：搜索访问计数与限额检查置于 `n > 39` 提前判和之前，按全部搜索访问严格限额（每步 34,000 节点，连续未吃子超过 23 步或对局后段降至 26,000），按节点数确定性截止。
- 保留唯一跳吃延伸、静止跳吃搜索、精确置换表键（含 `no_capture_plies` 与近上限步数）、根节点上层得分重排，以及内部节点 TT / 多吃与吃王 / 升王 / 双 Killer 排序与 LMR 保护。
- 静态评估采用大整数位并行（SWAR）增量双视角 SCReLU NNUE（120 有效特征 → 12 隐藏单元 → 走子方/非走子方双视角输出，4-bit 精细 QAT 量化，严格 180° 黑白镜像对称），经三代自对弈飞轮（含 8,000 节点深搜与精确 2K vs 1K 40 步逆推表校准）与历史实战棋谱共 96.5 万独立安静局面离线训练。

## 复测与校验

- 可用同赛工具包 `grade-local --driver docker` 做容器实跑与逐字节重放校验，用 `makefun check` 核验提交快照与构建记录。

沿用 MIT 许可证。
