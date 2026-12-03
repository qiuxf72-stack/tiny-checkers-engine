# 4 KB 英式跳棋引擎（v9g-texel）

[![make.fun 比赛](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![练习榜排名](https://make.fun/badge/tiny-checkers-01-run-20261201/qiuxf72-stack/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard)
[![奖金](https://make.fun/badge/tiny-checkers-01-run-20261201/qiuxf72-stack/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

适用于 `tiny-checkers-01-run-20261201`。入口 `main.py` 仅使用 Python 3.13 标准库，通过 `MAKEFUN_ENV_URL` 长连接复用与裁判通信，由可读源码经同赛工具包 `makefun compress` 打包生成（3,992 字节）。

## 搜索与评估

- 基于 `v9g-fixed`：将搜索访问计数与限额检查置于 `n > 39` 提前判和之前，按全部搜索访问严格限额（每步最多 36,000，连续未吃子超过 23 步或对局后段降至 26,000），按节点数确定性截止。
- 保留唯一跳吃延伸、静止跳吃搜索、精确置换表键（含 `no_capture_plies` 与近上限步数）、根节点上层得分重排，以及内部节点 TT / 多吃与吃王 / 升王 / 双 Killer 排序与 LMR 保护。
- 静态评估保持 `v9g` 已有特征项，固定普通兵基础值 100，基于 21,553 训练与 5,128 独立验证无强制吃子局面完成正则化 Texel 整数权重拟合（王值 174、推进表 `(7, 5, 5, 6, 10, 19, 29, 0)`、中心四格 2、动态金桥 14 与中底线 8、自由通路兵 25/15/6、兑子缩放分母 108、残局逼杀 4/13/10）。

## 复测与校验

- 可用同赛工具包 `grade-local --driver docker` 做容器实跑与逐字节重放校验，用 `makefun check` 核验提交快照与构建记录。

沿用 MIT 许可证。
