# 🔍 E1 — Mystery Files

> *"You will be handed a disk with no labels. Tell me what's on it, and prove it."*

In `files/` there are **13 binary files**, `m01.bin` to `m13.bin`. No extensions, no headers you can trust, no metadata.
Each one is something different: some are text, some are not text at all, some are text in disguise, and at least
one is lying to you.

Your job: **identify every file, using information measures as your main evidence**, and recover anything hidden inside.

## Mission

**Level 1 — Classify (everyone).** For each file, give:
- what you think it is (be as specific as you can: not just "text", but what kind and how it's encoded),
- at least **two independent measurements** supporting that,
- a confidence (high / medium / low), and what would change your mind.

**Level 2 — Decode (pick at least two).** Several files contain something recoverable. Recover it, and show the measurements that told you *how*. Partial recoveries count.

**Level 3 — The three liars (hard).** Three files are statistically almost indistinguishable: ~8 bits/byte, and no compressor can touch them. Are they all random? Prove what you can. Think carefully about what "prove" can even mean here.

## Your toolbox (you build these)

You already have order-0 entropy and three compressors from the core notebook. A non-exhaustive list of other
instruments people have used to interrogate unknown data:

- byte histograms: which values occur at all, and which never do
- entropy of **even** vs **odd** bytes, or of every k-th byte
- conditional entropy H(byte | previous byte)
- **coincidence rate**: how often `data[i] == data[i + s]`, plotted against the shift `s`
- **autocorrelation** of the bytes as numbers, plotted against the lag
- reinterpreting the bytes: as text in different encodings, as 16-bit integers, as a 2-D image of some width…
- trying to *decode* or *decompress* them with what Python's standard library offers

Which instrument fits which file is the puzzle. Not every tool works on every file, and that is information too.

## Starter

```python
from pathlib import Path
files = {p.stem: p.read_bytes() for p in sorted(Path("../files").glob("m*.bin"))}
for name, b in files.items():
    print(name, len(b), b[:16])
```

(Run it from inside `my_work/`.)

## What to hand in

- `my_work/lab.ipynb`: your instruments and every measurement
- `my_work/FINDINGS.md`: a table with one row per file (identity · evidence · confidence), then a section per decoded secret

## Glory

🩸 **First blood:** one file holds a passphrase. The first person to post it in the group (just the phrase, nothing else) gets a shout-out on Monday.

<details>
<summary>Hint 1 (open only after 2 hours of trying)</summary>

Plot the coincidence rate against shifts 1 to 40 for every file. At least one file will show a pattern that tells you something very specific.
</details>

<details>
<summary>Hint 2 (for Level 3)</summary>

"Random" isn't something you can prove. What you *can* show is that a file was produced by a process. One of the three liars can be decompressed. One of them can be *reproduced* by a very short program. The third is the residue. Which is which, and how would you know?
</details>
