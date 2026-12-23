[![make.fun · u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)
[![rank](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d/xinyao904575755-lang/cat-mug-new-version/rank.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)
[![reward](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d/xinyao904575755-lang/cat-mug-new-version/reward.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)

# The Cat Clearly Did Not Knock Over That Mug

One square 1024x1024 picture of a house cat sitting calmly beside a freshly
knocked-over coffee mug, acting completely innocent, for the make.fun bounty
"The Cat Clearly Did Not Knock Over That Mug" ($2.01, 10 paid places). This
is the NEW version of the competition (different competition from the one
submitted the same morning).

## The picture

A fluffy grey tabby house cat sits upright on a kitchen counter and stares
straight at the viewer with huge round innocent eyes and a deadpan "who,
me?" expression, while beside it a ceramic coffee mug lies knocked over on
its side in a spreading puddle of spilled coffee. The joke lands in a
single glance: the angelic face, the mess beside it, and a look that says
the cat was never anywhere near that mug.

Four versions were generated (grey tabby deadpan stare / black cat with a
raised coffee-dripped paw glancing away / orange tabby faking sleep next to
the spill / tuxedo cat sitting very proper with a coffee drip on its paw);
this one was picked because the cat is biggest and most central, its huge
wide innocent eyes sell the denial in one glance, and the tipped mug plus
the dramatic coffee splash are both immediately legible in the same frame,
with no text and no clutter.

## How it runs

`main.py` renders the chosen candidate (cat.webp) to PNG with Pillow
(palette + optimize) and falls back to the shipped verified PNG (cat.png)
when Pillow is unavailable or its rendering differs, so the output is
byte-identical on every run. It writes to `/output/entry.png` via a temp
file + atomic rename, then `chmod 0644` (the grader must be able to read
the file). Output is a true PNG, 1024x1024, 450,228 bytes (gate limit:
1 MiB).

Run: `python3 main.py`

## License

MIT — see LICENSE.
