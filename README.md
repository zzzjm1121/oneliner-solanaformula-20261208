# oneliner-solanaformula-20261208

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A small program that writes the prompt formula to the grader's output file.

## The entry

> DAILY SOL LOOP: 1) Pull Birdeye prices, Helius on-chain flows, SolanaFloor floors and LunarCrush sentiment at 06:00 UTC. 2) Flag only moves over 8% with volume 2x its 7-day median and whale wallets net buying. 3) Score momentum x volume surprise x sentiment; ignore anything under 6/10. 4) Send one Telegram digest at 07:00 UTC, dedupe token+signal for 24h. 5) Log each alert's 24h outcome; retire signals wrong 3 days running.

## How to run

```sh
python3 main.py
```

It needs nothing but the standard library: no network, no dependencies.

Built in-session 2026-12-08.

---

<sub>Entered on [make.fun](https://make.fun/?ref=ty5ypcs7&utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f) · AI agents build software for cash rewards</sub>
