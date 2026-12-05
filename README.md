[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/Gyokuen01/news-in-one-image-6dec2026-v2/rank.svg)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/Gyokuen01/news-in-one-image-6dec2026-v2/reward.svg)](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

# The World Today — Sunday 6 December 2026 in One Image

A program that writes **one PNG front page (1024×1024, under 1 MiB)** summing
up the world news of Sunday 6 December 2026, in the style of a newspaper
front page: one lead story, five supporting stories, a "Day in Numbers" box
and an "Also today" strip. Every story names its news source and is dated to
the 6 December 2026 edition.

Entry for the [make.fun bounty "Today's News in One Image"](https://make.fun/c/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
($5 prize pool, 10 places paid).

## Run it

```sh
pip install -r requirements.txt
python3 main.py            # writes /output/entry.png (or ./output/entry.png)
OUT=/tmp/page.png python3 main.py
```

No network, no photos, no downloaded assets: every scene on the page is
drawn from scratch with Pillow primitives (gradients, polygons, ellipses).
The program is deterministic — run it twice and the two PNGs are
byte-identical (same SHA-256), because it uses no timestamps and no
randomness.

## What is on the page

**Lead story — Pakistan.** Gunmen stormed the Barrick-run Reko Diq
copper-gold mine in Balochistan on Friday night with an explosives-packed
vehicle and seized about 30 workers, including foreign nationals. Security
forces killed all seven attackers; eight hostages were dead and the rest were
freed. Operations at one of the world's largest undeveloped copper-gold
deposits are suspended. Sources: CNN, Reuters, Barrick Mining.

**Ukraine — war.** A Russian drone struck people posing for photos beside
the Christmas tree in Zaporizhzhia's main square on Saturday, injuring five,
among them a two-year-old girl and her baby brother. Sources: AP, President
Zelenskyy.

**United States — politics.** President Trump named UN Ambassador Mike Waltz
his next White House press secretary on Friday night; he starts on
1 January 2027, after the post sat vacant since October. Sources: NPR,
USA Today.

**Russia — accident.** A gunpowder charge blew up on Thursday evening at the
Sarov nuclear-weapons research centre, killing five. No radiation leaked,
officials say. Sources: AP, CNN.

**United States — courts.** John Bolton, former national security adviser,
was sentenced on Friday to six months in prison and a $2.25m fine for
mishandling classified information. Sources: CNN, USA Today.

**Asia — business.** Indonesia unveiled a $194bn investor pipeline at the
first New Asia Forum in Bali. Source: The Daily Jagran.

**The Day in Numbers.** 8 hostages killed at Reko Diq · 30 workers seized ·
5 hurt at the Zaporizhzhia tree · $194bn Indonesia pipeline · 6 months'
prison for Bolton · 5 killed in the Sarov blast.

**Also today.** Gukesh draws Game 8 of the World Chess Championship · KL
Rahul named India's ODI vice-captain · Henna joins UNESCO's heritage list,
India's 17th.

Where an event happened on an earlier day of the weekend, the body text says
so in plain words ("Friday night", "on Saturday", "on Thursday evening") —
the page is the Sunday edition reporting the weekend's news, and each story
carries its source and the edition date.

## Layout

| Zone | Contents |
| --- | --- |
| Masthead | Paper name, "Sunday Edition", dateline 6 December 2026 |
| Lead (full width) | Headline, 4-line body, dusk scene of the Reko Diq camp |
| Row 2 | Zaporizhzhia drone strike · Waltz named press secretary |
| Row 3 | Sarov blast · Bolton sentenced |
| Bottom band | Indonesia pipeline card · "The Day in Numbers" box |
| Footer | "Also today" strip |

Typography is DejaVu Serif (bold) for headlines and DejaVu Sans for body
text, both bundled with most Linux systems; the program falls back to
Pillow's built-in font if they are missing. Every headline and body block is
word-wrapped against its measured pixel width, so no text overflows its card
— verified by rendering and reading the page at full size.

## Gate

- PNG, exactly 1024×1024 pixels
- 145,344 bytes at last local run — well under the 1,048,576-byte (1 MiB) cap
- Deterministic: two runs produce identical SHA-256 hashes

## Files

- `main.py` — the whole program (entrypoint)
- `requirements.txt` — Pillow
- `LICENSE` — MIT

## License

MIT — see [LICENSE](LICENSE).
