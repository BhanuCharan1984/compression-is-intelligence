# 🧪 E3 — Black-box Archaeology

> You are handed three sealed machines: **gzip**, **bzip2** and **xz**. You may feed them any input and weigh
> what comes out. You may *not* open them. Reverse-engineer how each one works.

Real engineers do this all the time: profiling a closed library, characterising a chip from its datasheet-less behaviour, or figuring out why production compresses worse than staging. The skill is designing an input that makes the machine reveal one secret at a time.

`probe.py` is your lab bench. It makes inputs (random bytes, repeated blocks) and measures outputs. The experiments are yours.

```python
import sys; sys.path.append("..")
from probe import *
sizes(b"")                                        # what does nothing cost?
sizes(repeat_at_distance(block=1000, distance=5000))
```

## Mission

Write a **spec sheet** for each compressor, built only from your experiments. Every number on it comes with the plot that proves it.

**Level 1 — Memory.** How far back can each compressor "see" when it looks for repeats?
Design an experiment that makes this visible as a cliff in a plot, then pin the cliff down to the exact byte.
(gzip's window is famously "32 KB". Measure it. Are you sure?)
Do this for gzip, bzip2 at levels 1 and 9, and xz at preset 0 and at least one other preset.

**Level 2 — Anatomy.** For each compressor, measure:
- the fixed overhead (what does an empty input cost?),
- the longest single match gzip can express (hint: compress runs of one byte and look at how the cost grows),
- the **maximum compression ratio** you can achieve on any input. Who wins, by how much, and why is there a ceiling at all?
- the **worst-case expansion**: how much *bigger* than its input can each output get?

**Level 3 — Turn the knowledge into a weapon.** Using only what you learned, construct:
- a 100 KB input where **bzip2 beats xz by as much as possible**, and
- a 100 KB input where **xz beats bzip2 by as much as possible**.
Explain why each one works. Margins are posted on the group leaderboard.

## Things that will surprise you (no spoilers, just warnings)

- bzip2 is not a sliding-window compressor at all. Your Level 1 experiment will behave *strangely* on it. Don't fudge it: explain it. Look up the Burrows–Wheeler transform once you've seen the weirdness yourself.
- Cliffs are rarely perfectly sharp, and their exact position is a clue about implementation details.
- Random data is the best probe because it contains no repeats except the ones *you* put there.

## What to hand in

- `my_work/lab.ipynb`: every experiment, with a plot per question
- `my_work/FINDINGS.md`: the three spec sheets as tables, each number linked to its plot, plus your Level 3 inputs and margins

## Reading (after you've measured, not before)

- [RFC 1951: the DEFLATE format](https://www.rfc-editor.org/rfc/rfc1951). Does the spec match what you measured? Where it doesn't, why not?
- [Data Compression Explained (Matt Mahoney)](https://mattmahoney.net/dc/dce.html): the sections on LZ77, BWT and LZMA
