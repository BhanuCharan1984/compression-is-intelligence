# 🧭 Week 1 Expeditions

The core notebook teaches you the instruments. Expeditions are where you *use* them on problems that don't come with an answer key you can reach.

Pick **at least one**. Aim for about 3–4 hours of real work. If one grabs you, go as deep as you like; the best expedition work from this cohort gets showcased at demo day.

| | Expedition | You will need | Difficulty | Best if you like… |
| --- | --- | --- | --- | --- |
| E1 | [🔍 Mystery Files](E1_mystery_files/) | entropy, compressors, a bit of signal processing | ★★★☆ | puzzles, CTFs, forensics |
| E2 | [⛳ Kolmogorov Golf](E2_kolmogorov_golf/) | Python tricks, pattern spotting | ★★☆☆ to ★★★★★ | competitive programming |
| E3 | [🧪 Black-box Archaeology](E3_blackbox/) | careful experiments, plotting | ★★★☆ | systems, reverse engineering |
| E4 | [📏 The Entropy of English](E4_entropy_of_english/) | statistics, curve fitting, friends to play a game | ★★★★ | research, estimation |
| E5 | [🚀 Your own question](E5_your_own_question/) | taste | ★★★★★ | being original |

## How every expedition works

```
week1/expeditions/E?_name/
├── README.md        <- the brief (don't edit)
├── ...              <- data or helpers (don't edit)
└── my_work/         <- create this; everything you write goes here
    ├── lab.ipynb    <- runs top to bottom on a fresh clone
    └── FINDINGS.md  <- your conclusions, each one pointing at the cell or plot that proves it
```

`FINDINGS.md` should read like a short research note: **what you found → the evidence → how sure you are → what you'd try next**. One page is plenty. Plots go in the notebook; screenshots of plots are fine in the markdown.

## The AI rule, again

Use any AI you like as a tutor. But these problems were built so that the answer isn't in its training data:
the files were generated for this course, two golf targets have secret generators, and the compressor parameters have
to be *measured*, not quoted. A finding with no measurement behind it doesn't count, even if it's correct.

## No spoilers

Discuss techniques freely ("has anyone tried autocorrelation?"). Do **not** post identities, keys, passphrases, seeds or programs until the Monday reveal. The one exception is E1's passphrase, which you post *by itself*, with no explanation, to claim first blood.
