# 📏 E4 — The Entropy of English

> In 1951 Shannon estimated that English carries between **0.6 and 1.3 bits per character**.
> Seventy years, thousands of papers and several trillion-parameter language models later, nobody has pinned it down.
> This week, you take your own shot.

The question sounds simple: *how many bits per character does English really need?* But it hides a pile of sub-questions. Whose English? How much context? An upper bound or a lower bound? And can we even measure the limit of infinitely long text from a finite sample?

## Mission

Produce **one plot** with your best estimates of the entropy of English from at least **three independent methods**, each with an error bar, and a final claim: *"English carries X ± Y bits per character, and here is why I believe it."*

### Method A — Machines (upper bounds)

Every compressor gives an **upper bound**: if xz manages 2.85 bpc, English needs *at most* that.

- Use the full Tiny Shakespeare (1.1 MB) and any other English you can get legally. Project Gutenberg is a good source, downloaded by hand.
- Measure bpc for gzip, bzip2 and xz as a function of **text length** n, from 1 KB up to everything you have. What happens as n grows?
- Fit a curve to bpc(n) and **extrapolate to n → ∞**. Which functional form fits best, and how much does the answer depend on that choice? (That dependence *is* your error bar.)
- Optional: your own order-k model from Part 6 of the notebook, but evaluated **honestly** on held-out text.

### Method B — Humans (Shannon's bounds)

Shannon showed that the distribution of *guess counts* from the guessing game gives both an **upper** and a **lower** bound on the entropy. Find the two formulas in his 1951 paper (Section 6 onwards), implement them, and feed them real data:

- Play `play_shannon_game()` (core notebook, Part 7) with **at least 5 people** and at least 300 guessed characters in total. Every game is saved as JSON in `data/shannon/`.
- Vary the amount of context people see. Does the estimate go down with more context, the way Shannon's did?
- Pool data with other E4 explorers if you like (share JSON files, not code), and credit them.

### Method C — Your choice

Some options: Cover & King's gambling estimate (have people bet on the next letter instead of guessing); conditional entropy H(Xₙ | previous k) with a proper bias correction; or a word-level estimate converted to per-character. Or something new.

## Questions to answer in FINDINGS.md

1. Your final number with an error bar, and the plot.
2. Do your human bounds and your machine bounds overlap? If there's a gap, what does it represent?
3. How much of the remaining gap could a better *model* close? This is the question the rest of the course attacks.
4. Is "the entropy of English" even a well-defined quantity? Argue one side.

## What to hand in

- `my_work/lab.ipynb`: all three methods, end to end
- `my_work/FINDINGS.md`: the plot, the number, and your argument
- `my_work/shannon/*.json`: the raw guessing-game data you used (copy it out of `data/shannon/`, because `data/` is gitignored)

## Reading

- [Shannon (1951), *Prediction and Entropy of Printed English*](https://sites.socsci.uci.edu/~rfutrell/teaching/itl-davis/readings/shannon1951prediction.pdf): the original. Short and very readable.
- [Cover & King (1978), *A Convergent Gambling Estimate of the Entropy of English*](https://gwern.net/doc/cs/algorithm/information/1978-cover.pdf)
- [Takahira, Tanaka-Ishii & Dębowski (2016), *Entropy Rate Estimates for Natural Language: A New Extrapolation of Compressed Large-Scale Corpora*](https://www.mdpi.com/1099-4300/18/10/364): exactly Method A, done at a 7.8 GB scale. Read it *after* you've tried your own fit.
- [Teahan & Cleary (1996), *The Entropy of English Using PPM-Based Models*](https://gwern.net/doc/cs/algorithm/information/compression/1996-teahan.pdf)
