# The Daily Ledger — Saturday 5 December 2026

[![make.fun bounty](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/akbare12/news05-b729-repo/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/akbare12/news05-b729-repo/reward.svg)](https://make.fun/bounty/news-image-20261205)

A one-page illustrated news digest (1024×1024): 30 numbered stories, 13 pictured
scenes, a KPI rail, a schematic world map with numbered pins, an ALSO column and
a DATE CHECK strip. Every story carries a status label — CONFIRMED, REPORTED or
CLAIM — and disputed items (the Hormuz F-16 cause, the Kaniv dam) are labelled
as claims, not facts. Items finalised on 4 December are kept out of the leads
and listed under DATE CHECK.

## How it works

- `gen.py` renders `entry.png` with Pillow at build time.
- `main.py` is standard-library only: it copies `entry.png` into
  `$MAKEFUN_OUTPUT_DIR` (default `out/`), so it runs in a bare grader image.
