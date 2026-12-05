[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/kokorotomo51/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/kokorotomo51/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

# The World in One Day — 4 December 2026

A program that draws one newspaper-style image summing up the world news
of Friday 4 December 2026 and writes it to `/output/entry.png`
(or `$MAKEFUN_OUTPUT_DIR/entry.png` when that variable is set).

`main.py` uses only the Python 3 standard library: the PNG encoder, the
5x7 bitmap font and every shape are written by hand in that one file, so
it runs with no network and nothing installed. The drawing is fully
deterministic — two runs write byte-identical output.

Run it with:

```
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Without `MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.png`.

## Stories shown

Every story below happened or was first reported on 4 December 2026:

- **Kyiv, Ukraine** — a day of mourning for the 13 people killed in
  Russian strikes on 2–3 December; flags at half-mast, events banned.
- **India** — the central bank lifts the repo rate by 50 basis points
  to 6% to fight inflation.
- **South Korea** — an appeals court cuts former president Yoon Suk
  Yeol's prison term to 23 years in the North Korea drone case.
- **Philippines** — Vice President Sara Duterte takes the stand at her
  impeachment trial and denies unexplained wealth.
- **Saudi Arabia** — air defences intercept a cruise missile heading
  for Riyadh; flights disrupted.
- **Hong Kong** — three men found guilty of model Abby Choi's murder
  and sentenced to life in prison.
- **Markets** — Asian stocks slide: the Kospi falls 5% and the Nikkei
  closes below 60,000 after a report on OpenAI's revenue.

Earlier stories (first reported before 4 December) are deliberately not
shown.
