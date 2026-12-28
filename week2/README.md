# Week 2: From probabilities to bits

**Sat 26 Dec 2026 → Fri 1 Jan 2027, 11:59 PM** · about 8–10 hours · no marks, just ✅ done / ⏳ not yet

Last week you saw that a message with probability p should cost −log₂ p bits, and that Huffman can't always get there.

This week you build a coder that gets within about two bytes of that for a whole file. Then you add a model that starts empty and learns as it reads. Together they beat gzip.

It's the hardest week of the four, and most of that is one class with about 30 lines in it. After that you never touch the coder again. In Week 3 you connect a neural network to it.

## Where to start

1. Watch the 3Blue1Brown video in [`resources.md`](resources.md). It covers exactly this.
2. Open `starter.ipynb`, and do **Part 0 on paper**. Don't skip it. You'll need it in Part 2.
3. Keep going from there.

| When | What | Time |
| --- | --- | --- |
| Sat–Sun | Video, Part 0 on paper, Part 1 | 2 h |
| Sun–Mon | **Part 2, the integer coder.** Start it by Sunday even if you only read it | 2.5 h |
| Tue | Parts 3 and 4: adaptive models, train vs held-out | 1.5 h |
| Wed | Part 5: mix them, beat gzip. Part 6: open the first two bottles | 1.5 h |
| Thu–Fri | zip v1, bottles or race, lab note | 2 h, or a lot more |

Still stuck on Part 2 by Tuesday? Message me. Don't lose the whole week to one bug.

## What's in this folder

| | |
| --- | --- |
| `starter.ipynb` | The week. TODOs with tests |
| `coder_lab.py` | Pictures and a debugger for *your* code: registers, waveforms, golden traces, surprise maps |
| `DEBUGGING.md` | Find your symptom, see where to look |
| `bottles/` | Six compressed messages. Two are part of the notebook, four are a puzzle |
| `zipv1_template.py`, `benchmark.py` | Your compressor, and the script that scores it |
| `assignment2.md`, `LAB_NOTE_TEMPLATE.md` | What to hand in |

## Then pick one

Once your zip v1 works, choose the bottles or the race. Both is also fine.

### The bottles

[Six messages](bottles/) that somebody else compressed. For one of them you have to find the settings, and in one of them a single bit is flipped and you have to find it. Pick this if you like puzzles more than tuning.

### The race

```bash
mkdir -p my_work
cp zipv1_template.py my_work/zipv1.py      # then fill it in
python benchmark.py my_work/zipv1.py
```

I run every zip v1 on a **hidden file**: 100,000 characters of English prose. It isn't Shakespeare, so don't fit your settings to him. This is its hash, so you can check later that I didn't change it. I'll share the file with the results:

```
sha256  309391d60bcc945c27f8aa722e490f6fe65bd1404eae25243e03234b5ca0cdb0
```

| hidden file, bpc | gzip | xz | bzip2 | you |
| --- | ---: | ---: | ---: | ---: |
| | 3.205 | 2.949 | 2.681 | ? |

The blend from the notebook, copied as it is, beats gzip and comes out very close to xz. You can also beat bzip2 with what you learn this week, but not with the default settings.

There are two boards. The **open board** counts only the compressed file. The **honest board** adds the size of your program (after xz), so you can't win by hiding a dictionary inside the program.

**Start here:** make a `surprise_map` of your best model and look at the dark letters. Do that before you start tuning. Then some questions to try:

- `d` is the same for every context. Should a context that was always followed by the same letter be trusted as much as one that was followed by 20 different ones?
- Should long and short contexts use the same `d`?
- gzip is good at long repeated phrases, and an order-4 model isn't. Can yours remember longer phrases without getting worse at everything else?
- If two models disagree, could you trust the one that has been right *lately*?
- What does your model know about words? Or about capitals after a full stop?

Change one thing at a time, and write down the number even when it gets worse.

**Rules:** the round trip has to be bit-exact on every file in `benchmark.py`. One file, standard library and `numpy` only, no zlib/bz2/lzma inside. At most 5 minutes each way for 100 KB.

### Or something else

- **Break your own coder.** Remove one thing: a `- 1`, the pending reset, case 3. *Before* running, predict which test catches it, and at what step. Get five in a row and you know this code.
- **Build the worst file.** Not random, at most 100 KB, and as bad as possible for your zip compared to bzip2. Then prove by counting that every lossless compressor has to make some files bigger.
- **Which language is easiest?** The same article in English, Hindi, Marathi. Choose a fair unit and defend it.
- **Your own question.** Message me first. I'll usually say yes.

## Rules of the road

- Use AI as much as you want for explanations. But write Part 2 yourself. Everything in Weeks 3 and 4 sits on top of it, and if you can't trace it, you can't fix it. Quick test: explain to a friend why the owed bits are the *opposite* bit.
- Share numbers, ideas and surprise maps in the group. Not code, and not what's in the bottles.
- Don't edit the tests. If you find a real bug in one, tell me and you get a shout-out.
