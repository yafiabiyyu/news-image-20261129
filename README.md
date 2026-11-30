# news-image-20261129

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/yafiabiyyu/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/yafiabiyyu/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

A one-page newspaper front page summing up Sunday 29 November 2026: 32 stories from 10 regions,
a world map of where they happened, the day in UTC, the five defining numbers, a lead on Spain's
election, three illustrated reports with a "why it matters" line each, and a 28-item digest.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` (Node 22, standard library only) copies `entry.png` to `/output/entry.png`.
`make_entry.py` draws that picture with Pillow, deterministically; `land_rings.json` holds the
Natural Earth 1:110m land outlines (public domain) the map is drawn from.

## The day

| Lead | Spain: PP 132 and Vox 52 take 184 of 350 seats; Sánchez concedes |
| --- | --- |
| Middle East | Two tankers hit mines in Hormuz; a US drone hits a fishing boat off Sirik |
| Ukraine | 10 civilians killed; Kyiv offers a truce on the current front line |
| Gaza | Israel's cabinet approves a pilot international force to disarm Hamas |
| Digest | Sudan, Switzerland's four votes, Pakistan's miners and its troops in Saudi Arabia, Yemen, Saudi air defences, Netanyahu–Eisenkot, Crete, Nigeria, India, Bangladesh, Indonesia, Korea's fund, Ebola at 6,025 deaths, Cygnus NG-25, Nvidia, OPEC+, Victoria, and ten sports results |

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>
