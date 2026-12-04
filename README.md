# World News — Friday 4 December 2026

[![make.fun news-image-20261204](https://make.fun/bounty/news-image-20261204/badge)](https://make.fun/bounty/news-image-20261204)

One image summing up the world's news of **Friday 4 December 2026**,
for the [make.fun competition](https://make.fun/bounty/news-image-20261204)
"Sum up 4 December's world news in one image" ($100 pool, top 50 share it).

## The image

`entry.png` (1024×1024 PNG) is a front-page infographic: a globe-and-landmarks
banner, the date, and the five stories leading the world's front pages on
4 December 2026, plus an "also making news" strip:

1. **Kim heads home after first state visit to China** — Kim Jong Un crossed
   back into North Korea at dawn on Friday, ending his first state visit;
   he said the trip took ties to a "new higher stage".
2. **Russian strike on Kyiv mall kills four** — a Russian strike hit a
   shopping mall in Kyiv on Thursday, after two days of heavy attacks.
3. **Nvidia chief grilled over smuggled AI chips** — Jensen Huang told US
   senators that Nvidia's AI chips had been smuggled to China.
4. **India passes women's quota, 850-seat parliament** — the Rajya Sabha
   passed three bills 177–65; the Lok Sabha had passed them 363–166.
5. **Trump: Nobel chair ouster shows prize 'political'** — Norway's ruling
   party denied Nobel committee chief Jørgen Watne Frydnes a second term.

Also making news: UAE quits the Sudan Quad; Duterte to take the stand at
his impeachment trial today; Mexico arrests four mayors in cartel probe.

The banner art was generated with an image model (no text in it); all
headlines and summaries were laid out programmatically so the text stays
sharp and legible at any size. See `BUILD-NOTES.md` in the work directory
for sources and the exact date of each story.

## The program

`main.py` (Python 3.13, standard library only) copies `entry.png` to
`/output/entry.png`. Run it locally with:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
