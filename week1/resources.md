# Week 1 resources — Information is surprise

## 🎯 Core (about 3–4 hours, do these in order)

| # | Resource | Time | Why |
| --- | --- | --- | --- |
| 1 | [Solving Wordle using information theory — 3Blue1Brown](https://www.youtube.com/watch?v=v68zYyaEmEA) | 30 min | The best intuition for "information = surprise", built on a game you know. |
| 2 | [Visual Information Theory — Chris Olah](https://colah.github.io/posts/2015-09-Visual-Information/) | 60 min | Entropy, **cross-entropy** and **KL divergence**, drawn. Read it twice: it is the foundation for the whole month and for Part 4. |
| 3 | [Huffman Codes: An Information Theory Perspective — Reducible](https://www.youtube.com/watch?v=B3y0RsVCyrw) | 30 min | From Shannon–Fano to Huffman, and why Huffman is optimal. Watch it before Part 5. |
| 4 | [Information Theory, Inference, and Learning Algorithms — David MacKay](https://www.inference.org.uk/itila/book.html), Ch. 4–5 (free PDF) | 90 min | The source coding theorem and symbol codes. Skim the proofs, do the examples. |

## Key ideas you should be able to explain by Sunday

- Why an event with probability *p* carries −log₂ *p* bits.
- What entropy is a lower bound **for**, and what it isn't a lower bound for.
- Why coding with the wrong model costs exactly D_KL(p‖q) extra bits, and why that makes a training loss a file size.
- Why Huffman wastes up to 1 bit per symbol, and why bigger blocks are a dead end.
- Why gzip can beat order-0 entropy on English.

## 🔭 Go deeper (optional, for the ambitious)

- [Shannon (1948), *A Mathematical Theory of Communication*](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf), Sections 1–7. The paper that started it all. Surprisingly readable.
- [Shannon (1951), *Prediction and Entropy of Printed English*](https://sites.socsci.uci.edu/~rfutrell/teaching/itl-davis/readings/shannon1951prediction.pdf): where the guessing game comes from. 15 pages.
- [Delétang et al. (2023), *Language Modeling Is Compression*](https://arxiv.org/abs/2309.10668) (DeepMind, ICLR 2024): the modern version of this whole course in one paper. Read the abstract and Section 2 now; we'll come back to it in Week 4.
- [Data Compression Explained — Matt Mahoney](https://mattmahoney.net/dc/dce.html): a free book by the person who runs the main text-compression benchmarks.
- [The Hutter Prize](http://prize.hutter1.net/): €500,000 for compressing 1 GB of Wikipedia. Read *why* Marcus Hutter thinks compression *is* intelligence.

## 🧭 Expedition reading

Each expedition README lists its own papers and links. Read them **after** you've tried things yourself; that's when they click.

## 🛠️ Tools (if you need them)

- [Missing Semester: Version Control (Git)](https://missing.csail.mit.edu/2026/version-control/): the one git lecture worth watching. Notes and video.
- [Learn Git Branching](https://learngitbranching.js.org/): an interactive git playground.
- [Google Colab](https://colab.research.google.com/): if you don't want to install anything. See [`SETUP.md`](../SETUP.md).

Stuck? Post in the group with the cell, the error, and what you tried.
