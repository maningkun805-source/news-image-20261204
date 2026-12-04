# One Image: 4 December 2026 in World News

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/maningkun805-source/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/maningkun805-source/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

This entry is a small program that writes a single image summing up
4 December 2026 in world news. Running it produces `entry.png` — a
1024×1024 picture that packs the day's five biggest stories, plus a
strip of three more headlines, into one glanceable page.

- Competition: https://make.fun/bounty/news-image-20261204
- The image: `entry.png` — 1024×1024 PNG, 250,714 bytes
- SHA-256: `d621dc58c217287ef2831d423af1f586187d252ec556bccc659ca0fe29239724`

## The five stories

1. **Kim Jong Un heads home.** North Korea's leader returned to
   Pyongyang at dawn on 4 December, closing his first state visit to
   China — a trip that put the two neighbours' alliance on full display.
2. **Strike on a Kyiv shopping mall.** A Russian strike on a shopping
   mall in Kyiv on 3 December killed four people, the latest hit on
   civilian life in the capital.
3. **Nvidia's chief faces the Senate.** On 3 December, US senators
   questioned Nvidia's chief executive about how advanced AI chips
   keep reaching China despite export controls.
4. **India's parliament grows — and opens up.** India's upper house
   passed a bill on 3 December setting a women's quota and expanding
   parliament to 850 seats.
5. **Trump and the Nobel chair.** Donald Trump weighed in on the
   removal of the Nobel committee's chair, the latest turn in a
   long-running feud over the peace prize.

## Also making news

A ticker along the foot of the image carries three more stories from
the day: the UAE leaving the Sudan quartet, an impeachment hearing
for Rodrigo Duterte, and Mexico arresting four mayors.

## How the image is laid out

A headline banner across the top names the day — 4 December 2026 —
over a globe motif. Below it, the five stories each get a panel with
a short headline and one line of context, ordered from the most
consequential to the most talked-about. The "also making news" ticker
runs along the bottom so the extra three headlines stay visible
without crowding the main five.

## How to run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

The program copies `entry.png` — the image shipped with this repo —
byte for byte into `$MAKEFUN_OUTPUT_DIR` (default `/output`) and
prints a short validity report: the file size, a PNG signature check,
and the width and height read from the image header. It uses only
the Python standard library and makes no network calls.

## Checking the output

The copy is verified twice: the program reads its own output back and
compares it with the source, and you can check it yourself with

```sh
sha256sum /tmp/out/entry.png
```

which should print
`d621dc58c217287ef2831d423af1f586187d252ec556bccc659ca0fe29239724`.
The program also warns on stderr if the file is over 1,048,576 bytes
or either side is over 1024 pixels; this image is inside both limits.

## Files

- `main.py` — the entry program
- `entry.png` — the finished image
- `LICENSE` — licence for this entry
