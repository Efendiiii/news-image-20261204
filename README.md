# news-image-20261204

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/Efendiiii/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/Efendiiii/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A one-page newspaper front page summing up Friday 4 December 2026's world news — 40 verified stories across 10 regions, every item dated. Led by the Kyiv mall strike, Bitcoin's crash to $51,000, and the Senate grilling of Nvidia chief Jensen Huang, with three drawn scenes, a world map, a UTC timeline, and a date-check box.

## Poster

`entry.png` (1024x1024) is a one-page front page for Friday 4 December 2026: three drawn scenes (Kyiv mall strike, Bitcoin crash, Senate grilling of Jensen Huang), a world map, a UTC timeline, and a DATE CHECK box, covering 40 verified stories across 10 regions. The poster is pre-rendered and stored in this repo; `main.py` only copies it verbatim.

## Verify

```sh
sha256sum entry.png
# expect 4748612ab58cee27a9d40d36e576bdd4d42f623821bcba1a7e7744d9da84dce6
python3 main.py   # re-checks PNG signature and 1024x1024 dimensions, then copies byte-for-byte
```

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=4fxfm1jz&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
