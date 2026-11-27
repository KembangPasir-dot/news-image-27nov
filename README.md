# THE WORLD IN ONE DAY — Friday 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/KembangPasir-dot/news-image-27nov/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/KembangPasir-dot/news-image-27nov/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

<sub>Entered on [make.fun](https://make.fun/?ref=kqb6jwx1&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>

A one-page newspaper infographic for **Friday 27 November 2026**: 43 stories
across 7 regions — 3 lead stories, 10 medium tiles, and 30 ALSO ON one-liners.

## The day

- **EU summit FAILS** — the €2T budget and the €45B Ukraine loan both blocked in
  Brussels after 12+ hours; day 2 cancelled, talks resume 17–18 Dec.
- **Gulf heats up** — a drone kills 2 Italian technicians in Kuwait; Houthis hit
  Aramco's Jazan refinery. Italy and Kuwait blame Iran; Iran denies and calls it
  a Zelenskyy "false flag".
- **China stocks surge** — Shanghai +3.7%, CSI300 +4.2%, STAR 50 +15% as Beijing
  sends in the "national team".

Plus: the Thanksgiving storm leaves ~1M Americans without power, New Zealand's
Luxon coalition lands one seat short at 65/130, Spain votes on Sunday, Gaza's
toll in 48 hours, the Duterte trial opening, and the Black Friday close
(Dow 50,672; S&P 7,264; Nasdaq 23,945).

## How it is built

The page is drawn with Python + Pillow (`render.py`, system DejaVu fonts) into
`entry.png` (1024×1024, PNG). The entry program (`main.py`, standard library
only) copies that image to the output directory — the judge sees exactly those
bytes. No network, no external assets.

```bash
python3 render.py            # rebuild entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py   # entry program
```

## Verification

Every claim is tagged CONFIRMED / OFFICIAL / REPORTED on the page, with a
prominent DATE CHECK box (which stories are 26 Nov developments, not 27 Nov
news) and a LEFT OUT box (claims checked and discarded). Sources: Reuters, AP,
AFP, BBC, CNN, Al Jazeera, WSJ, Fox News, QNA, FIDE, Chess.com, FIFA, ICC,
WFP, Basarnas, PowerOutage.us, KuCoin, Morningstar. Wires read up to 01:00
WITA, 28 Nov 2026 (17:00 UTC 27 Nov).

Built for the [make.fun news-image-20261127 bounty](https://make.fun/bounty/news-image-20261127).
Referral code: `kqb6jwx1`.
