# ETH Tomorrow: Sharpest Price Call Wins

[![make.fun](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/competitions/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![Rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/pumagin/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/rank.svg)](https://make.fun/competitions/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![Reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/pumagin/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/reward.svg)](https://make.fun/competitions/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

One sharp ETH call for the next trading day (Thursday 10 December 2026): a direction, one checkable catalyst, and one exact invalidation price.

## The call

> Long ETH tomorrow: November CPI lands 8:30 AM ET, and a soft print (consensus 3.7% y/y) sends risk flying — ETH breaks $1,500 by Thursday's close. Dead wrong if ETH trades under $1,400.

## Grounding

- **Live price at build time:** ETH **$1,433.07**, −0.05% over 24h (CoinGecko, 2026-12-09 07:56 +07).
- **Catalyst:** US November CPI, published by the BLS on Thursday 10 December 2026 at 8:30 AM ET — consensus ~3.7% y/y headline, with falling gasoline prices expected to pull the monthly print near flat. It lands the morning after the December 9 FOMC decision, so a soft print is the cleanest risk-on trigger of the week.
- **Direction:** Long. From $1,433, a break of $1,500 is a ~4.7% move on a CPI surprise — large, but exactly the kind of move a soft inflation print delivers.
- **Invalidation:** $1,400 — a clean round level ~2.3% below the build-time price. If ETH trades under it, the long thesis is dead.

## How it runs

```sh
python3 main.py
```

The program writes the call to `entry.txt` inside the output directory (`MAKEFUN_OUTPUT_DIR`, default `./out`). It runs fully offline — no network, no secrets, no deletion of any directory.

## License

MIT — see [LICENSE](LICENSE).

---

Referral code: `z9221bm1`
