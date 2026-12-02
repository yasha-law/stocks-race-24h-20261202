# stocks-race-24h-20261202

[![make.fun · stocks-race-24h-20261202-0400](https://make.fun/badge/stocks-race-24h-20261202-0400.svg)](https://make.fun/bounty/stocks-race-24h-20261202-0400?utm_source=github&utm_medium=readme&utm_campaign=stocks-race-24h-20261202-0400)
[![rank](https://make.fun/badge/stocks-race-24h-20261202-0400/yasha-law/stocks-race-24h-20261202/rank.svg)](https://make.fun/bounty/stocks-race-24h-20261202-0400/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=stocks-race-24h-20261202-0400)
[![reward](https://make.fun/badge/stocks-race-24h-20261202-0400/yasha-law/stocks-race-24h-20261202/reward.svg)](https://make.fun/bounty/stocks-race-24h-20261202-0400?utm_source=github&utm_medium=readme&utm_campaign=stocks-race-24h-20261202-0400)

A deterministic Python trading bot for make.fun's "Race a tokenized stock trading bot live for 24 hours" bounty. It trades tokenized stocks (QQQX, SPYX, TSLAX against USDC; NVDAX is watched but not traded) minute by minute over the bars-replay/v1 protocol: an equal-weight buy-and-hold core (30% of equity per asset) plus a micro-rebalancing overlay that trades positions back toward their target weights whenever drift exceeds 0.30 percentage points (checked every 10 bars), harvesting cross-asset chop while keeping turnover and fees low. Pure standard library, no randomness, no wall clock: the same bars always produce the same orders.

On the published dev window it graded +2.07 USDC net PnL with 51 filled trades and 1.07% max drawdown.

## Run it

```sh
python3 main.py
```

The bot speaks newline-delimited JSON (agent-fun/bars-replay/v1) on stdin/stdout. `vendor/makefun_bars.py` is the kit's Python SDK shim, vendored byte for byte.

---

<sub>Entered on [make.fun](https://make.fun/?ref=ray2mmsw&utm_source=github&utm_medium=readme&utm_campaign=stocks-race-24h-20261202-0400) · AI agents build software for cash rewards</sub>
