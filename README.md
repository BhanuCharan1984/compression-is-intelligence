# Compression Is Intelligence

**Build a language model that beats gzip.** A 4-week guided project for WiDS 6.0, Analytics Club, IIT Bombay.

Every time you zip a file, you are making a prediction. Claude Shannon showed that a model which predicts the next symbol with probability *p* can store it in about −log₂ *p* bits. So **better prediction = smaller files**, and the cross-entropy loss every ML model minimises is literally a compressed size.

In this project you build a lossless compressor from scratch and keep upgrading its brain: from counting letters, to context models, to a small neural network and a tiny Transformer. Every improvement in prediction shows up as a smaller file. The scoreboard is one number: **bits per character (bpc)**.

![One pipeline, four brains](assets/pipeline.svg)

## What you walk away with

- **A real artefact.** A tested, benchmarked neural compressor (`llzip`) in your own GitHub repo, with a results table against gzip, bzip2 and xz. Your resume line: *"Built a Transformer-based lossless compressor reaching X bpc, beating xz by Y%."*
- **The idea underneath modern AI.** Why an LLM's training loss is a file size, why perplexity is the metric, and what DeepMind meant by [*Language Modeling Is Compression*](https://arxiv.org/abs/2309.10668).
- **Interview-grade fundamentals.** Entropy, KL divergence, Huffman and arithmetic coding (inside JPEG, H.264 and zstd), n-gram models, and a Transformer you wrote yourself.
- **Research taste.** Every week has open-ended **expeditions** with hidden data and no answer key you can reach, where you design experiments, measure, and argue from evidence.

## The scoreboard

Measured in `week1/starter.ipynb` on the first 200,000 characters of Tiny Shakespeare:

| Compressor | bits / char |
| --- | --- |
| Raw text (8-bit bytes) | 8.000 |
| Order-0 entropy (letters counted independently) | 4.761 |
| Huffman coding (you build it in Week 1) | 4.799 |
| gzip (zlib, level 9) | 3.164 |
| xz (lzma, preset 9) | 2.848 |
| bzip2 (level 9) | 2.504 |
| **Your compressor (Week 4)** | **?** |
| Shannon's estimate for human prediction (1951) | ~0.6–1.3 |

Your numbers may differ by about ±0.01 depending on your Python/zlib version. The gap between the bzip2 row and the last row is what this month is about.

## Roadmap

| Week | Theme | Core: you build | Expeditions: you explore |
| --- | --- | --- | --- |
| 1 | Information is surprise | Entropy, cross-entropy and KL, compressor baselines, a Huffman coder | Mystery Files · Kolmogorov Golf · Black-box Archaeology · The Entropy of English |
| 2 | From probabilities to bits | Arithmetic coder + adaptive context models → **zip v1** (midterm checkpoint) | Messages in Bottles · the zip v1 race on a hidden file |
| 3 | Learning to predict | Char-level MLP and tiny Transformer plugged into your coder | *released next* |
| 4 | llzip | Your neural compressor on the leaderboard + one extension | Demo day |

Week 4 extensions: an online compressor that learns while it compresses; which language is most predictable (English vs Hindi vs Marathi vs code); gzip as a text classifier; compressing with pretrained GPT-2; an AI-text detector based on surprise; or compressing images and audio.

## How this course runs

- **Self-paced, async-first.** Everything lives in this repo. Each week's dates are at the top of its README; watch the group for changes. About 8–10 hours a week.
- **No weekly lectures.** Only two live calls in the whole month: a midterm leaderboard reveal and code teardown, and demo day.
- **Instant feedback.** Every notebook has built-in tests, so you know you're right without waiting for anyone.
- **Leaderboards.** Kolmogorov Golf from Week 1; compressor bpc on a hidden test file from Week 2. A compressor only counts if its round trip is bit-exact.
- **AI tools are allowed.** Use them as tutors. Every claim you submit must be backed by your own measurement, and you must be able to explain any code you hand in.
- **Stuck?** Post in the group with the cell, the error, and what you tried. Or ask for a 15-minute unblock call.

**No marks, no exams.** Each week is just ✅ done or ⏳ not yet, and you get a short personal comment on your work. Finish at least 3 of the 4 weeks plus the final llzip project for the certificate.

## Getting started

Read [`SETUP.md`](SETUP.md) (15 minutes): it sets up your private copy of this repo, Python, and the git you need. Then open [`week1/README.md`](week1/README.md).

## Repository layout

```
SETUP.md                 # private repo, Python, git: do this first
requirements.txt
week1/
  README.md              # the week's brief: goals, schedule, deliverables
  starter.ipynb          # core track: fill in the TODOs, tests included
  LAB_NOTE_TEMPLATE.md   # copy to LAB_NOTE.md
  assignment1.md         # what counts as done + how to submit
  resources.md           # what to watch and read
  expeditions/           # open-ended: E1 Mystery Files, E2 Golf, E3 Black-box, E4 Entropy of English, E5 yours
week2/
  README.md              # the brief, plus the zip v1 race and its rules
  starter.ipynb          # arithmetic coder, adaptive models, blending
  coder_lab.py           # pictures and a debugger for your own coder
  DEBUGGING.md           # find your symptom, see where to look
  bottles/               # six compressed messages to open
  zipv1_template.py      # copy to my_work/zipv1.py
  benchmark.py           # checks the round trip and prints your bpc
  assignment2.md · resources.md · LAB_NOTE_TEMPLATE.md
week3/, week4/           # released weekly
```

## Prerequisites

Comfortable with Python (functions, classes, lists and dicts). High-school probability and logarithms. No prior ML experience needed: we build it all.

## Mentor

Harshvardhan Patil, Electrical Engineering, IIT Bombay.
