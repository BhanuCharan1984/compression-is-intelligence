# Week 2 lab note: <your name>

> Copy this file to `week2/LAB_NOTE.md`. Write like you're explaining it to a friend. Numbers to 3 decimals, in bpc.

## 1. The table

First 200,000 characters of Shakespeare, from the notebook:

| gzip | xz | bzip2 | best single order-k (which k?) | Blend(4) | my best model |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 3.164 | 2.848 | 2.504 | | | |

`benchmark.py`, Shakespeare 100 KB: **___** bpc, and **___** with the program counted.

## 2. Questions (2–4 sentences each)

1. **Floats.** What did you guess, and when did it really break? How many bits of surprise was that, and why that number?
2. **Owed bits.** Explain case 3 to a friend who knows binary but not compression. Why is the owed bit always the *opposite* of the next one?
3. **Three curves.** Why is the best k for held-out text neither 0 nor 6? And last week the train-side number fell towards 0 as k grew, but this week it turns around and rises. What is different?
4. **Learning speed.** What was the best `inc` for k = 0 and for k = 3? Why does it move?
5. **In sync.** Your decoder never receives the model. What exactly guarantees that it has the same one as the encoder at every step? Name one change that would silently break that.

## 3. My worst bug

What did you see, what was it really, and how did you find it? If everything worked first time, use "Break your own coder" from the README.

## 4. Where the bits go

A line or two from your `surprise_map`, with the most expensive letters marked. What do they have in common?

## 5. Bottles, race, or something else

**Race:** at least three things you tried. Failed ideas are welcome.

| Idea | Why I thought it would help | bpc before → after | Kept? |
| --- | --- | --- | --- |
| | | | |

**Bottles:** how you opened each one, and your answers to "Things to write down". *Don't paste the messages.*

**Something else:** what you did, what you found, and a link to your work in `week2/my_work/`.

## 6. One thing that surprised me

<one or two sentences>
