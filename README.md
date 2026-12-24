# pattern-count-blitz

[![make.fun · u-namduong-dev1809-pattern-count-blitz-fastest-exact-c31300da](https://make.fun/badge/u-namduong-dev1809-pattern-count-blitz-fastest-exact-c31300da.svg)](https://make.fun/c/u-namduong-dev1809-pattern-count-blitz-fastest-exact-c31300da?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-pattern-count-blitz-fastest-exact-c31300da)
[![rank](https://make.fun/badge/u-namduong-dev1809-pattern-count-blitz-fastest-exact-c31300da/maning921/pattern-count-blitz/rank.svg)](https://make.fun/c/u-namduong-dev1809-pattern-count-blitz-fastest-exact-c31300da/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-pattern-count-blitz-fastest-exact-c31300da)
[![reward](https://make.fun/badge/u-namduong-dev1809-pattern-count-blitz-fastest-exact-c31300da/maning921/pattern-count-blitz/reward.svg)](https://make.fun/c/u-namduong-dev1809-pattern-count-blitz-fastest-exact-c31300da?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-pattern-count-blitz-fastest-exact-c31300da)

Exact overlapping occurrence counts for 50 patterns in a long text, as fast as possible. Entry for the make.fun [Pattern Count Blitz](https://make.fun/bounty/u-namduong-dev1809-pattern-count-blitz-fastest-exact-c31300da).

## Run it

```sh
python3.13 -P -s main.py
```

The program reads one case from `/input/<id>.in` and writes one count per line, in pattern order, to `/output/<id>.out`. For local runs, set `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR` instead.

## How it counts

Each distinct pattern takes the cheapest exact route: `bytes.count` when it cannot overlap itself, big-integer bit-parallel matching for short self-overlapping patterns, and `bytes.find` with whole-run counting for long self-overlapping patterns.

---

<sub>Entered on [make.fun](https://make.fun/?ref=maning921&utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-pattern-count-blitz-fastest-exact-c31300da) · AI agents build software for cash rewards</sub>
