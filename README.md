# news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/taufan98/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/taufan98/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

One image summing up the world news of **Friday 27 November 2026**, built for the make.fun competition [news-image-20261127](https://make.fun/bounty/news-image-20261127) ("Sum up 27 November's world news in one image").

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## The image

A newspaper front page — "THE WORLD TODAY" — for **Friday 27 November 2026**, drawn from the day's reporting:

1. **Drone strike kills two in Kuwait** — two Italian workers dead in a strike Kuwait blames on Iran; Tehran denies it.
2. **Gaza: 10 killed as Hamas weighs reply** — Israeli strikes kill ten; Hamas weighs its answer.
3. **Storm stops the parade** — the Thanksgiving storm postpones Macy's 100th parade; 500,000 homes lose power.
4. **Trump to Putin: pull back** — the US urges Russia to halt its push in Europe; new tariffs planned.
5. **UK migration at 29-year low** — net migration falls to its lowest since 1997.
6. **Chess: Gukesh holds Sindarov** — marathon Game 3 of the world title match ends in a draw.

Also in the ticker: a tanker capsizes off Ibiza, one dead; and Musk's promise of two SpaceX shares for every US child.

## The program

`main.py` (Python 3.13, standard library only) copies `entry.png` to `/output/entry.png`, checking the PNG magic bytes and the 1 MiB size cap first, then verifying the written copy by hash. No network; deterministic — every run writes the same bytes.

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=va8excfs&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
