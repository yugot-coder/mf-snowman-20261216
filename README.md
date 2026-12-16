# Snowman on His First Beach Job: The Melting Ice Cream Seller

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

One original square picture (1024×1024 PNG) for the make.fun picture bounty
"Snowman on His First Beach Job: The Melting Ice Cream Seller": a snowman on
day one of his beach job, bravely pretending he is not melting.

## The joke, at a glance

- A snowman ice-cream seller in a striped vendor apron and cap, sunglasses
  pushed up, bowtie on, a gold **DAY 1** badge pinned to his apron.
- He waves with one twig arm and holds up a triple-scoop cone with the other
  — the cone is melting, and so is he: sweat drops, heat waves, a drooping
  carrot nose, and a growing puddle under his base.
- His brave open grin says "totally fine" while the smug sun grins back.
- The full beach shift around him: striped-awning cart with three flavor
  tubs and an ICE CREAM sign, a crab customer holding up a coin, palm tree,
  beach umbrella, sailboat, gulls, starfish, bucket and beach ball.

## How it is made

`draw.py` draws the picture procedurally with Pillow at 2048×2048 and
downsamples to 1024×1024 (three composition variants were rendered and
dueled mock-judge style; the shipped frame won on story completeness).
`main.py` is stdlib-only and copies the shipped `entry.png` to
`/output/entry.png` byte for byte, so the graded output is exact.

## Run

```sh
python3 main.py          # writes /output/entry.png
python3 draw.py          # regenerates the candidate pictures (needs Pillow)
```

## License

MIT — see [LICENSE](LICENSE).
