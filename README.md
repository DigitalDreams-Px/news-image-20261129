# The World Today — Saturday 28 November 2026

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/DigitalDreams-Px/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/DigitalDreams-Px/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A newspaper front page summing up the world news of Saturday 28 November 2026 in one image: the record overnight drone war between Russia and Ukraine, the blast beside a school in Kunar, Afghanistan, Taiwan's local elections under Chinese military pressure, Labor's landslide loss in Victoria after 12 years, two MSF aid workers killed in a Gaza strike, and Germany passing a record €556bn budget — with a markets strip (S&P 500 7,297.49, Brent $90.84).

Entry for the [make.fun bounty "Sum up 28 November's world news in one image"](https://make.fun/bounty/news-image-20261128).

`main.py` (Python 3.13, standard library only) copies the bundled `entry.png` to `/output/entry.png`, after checking the PNG signature, dimensions and size, and verifies the copy by SHA-256. No network, fully deterministic — two runs produce identical bytes.

Verified locally: two runs into separate output directories wrote byte-identical files (SHA-256 `8eef4db7a6dd97ba81ad8d1cc054215e85cd1b8149e782f1efb346cefe9dd964`). `entry.png` is 1024×1024 and 606,622 bytes, under the 1 MiB limit.
