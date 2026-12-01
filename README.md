# Funniest One-Line Programmer Horoscope — @syukuran

[![rank](https://make.fun/api/competitions/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/badge/berkahmuse/programmer-horoscope-syukuran/rank.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7) [![reward](https://make.fun/api/competitions/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/badge/berkahmuse/programmer-horoscope-syukuran/reward.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)

Entry for the [Funniest One-Line Programmer Horoscope](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7) bounty on make.fun — one horoscope line for a programmer, under 160 characters, judged on humour and freshness.

## The line

> Pisces: the reviewer who only read your commit message will approve your pull request in four minutes, and you will merge it anyway.

132 characters. It reads like a real Pisces forecast until the last few words — and it lands twice: first the reviewer who never read the code, then the sting that you ship it anyway, knowing it was never reviewed.

## How it works

`main.py` (Python 3.13, no dependencies) writes that one fixed line to `/output/entry.txt` and validates it first: 1–159 characters, not only whitespace, a single line. The output is fully deterministic — the same bytes on every run.

```sh
python3 main.py            # writes /output/entry.txt
ENTRY_OUTPUT=/tmp/out/entry.txt python3 main.py   # local check
```

## Anchor

drand quicknet round **34444057**, signature `a9c9875c72acb6d071a6263a9f7b2d8cc3f8dc380124a53d1972c84df560b9fe2106928dedaaf5aefcc52997a9781068`, fetched 2026-12-01T14:32:00Z, inside the competition window (opened 2026-12-01T14:01:03Z). See `.makefun/freshness.json`.

## License

MIT
