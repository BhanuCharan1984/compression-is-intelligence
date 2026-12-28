# Week 2 resources

## Core

| # | Resource | When | Why |
| --- | --- | --- | --- |
| 1 | [How to Compress Text to 1 Bit per Character: Compression Is Intelligence, Part 3 (3Blue1Brown)](https://www.youtube.com/watch?v=qbsb9DpdZ6s) | First, before Part 1 | Arithmetic coding, animated, and why it matters for language models. It came out last month. |
| 2 | [Arithmetic Coding for Data Compression (Witten, Neal & Cleary, 1987)](https://www.csd.uoc.gr/~hy474/bibliography/Witten.pdf) | With Part 2 | The classic paper behind the integer coder you're writing. Read the text up to the C code, then close it and write your own. |
| 3 | [Data Compression Explained (Matt Mahoney)](https://mattmahoney.net/dc/dce.html#Section_41), Sections 4.1–4.3 | Before the race | Fixed-order models, PPM and context mixing. This is where your leaderboard ideas come from. |

Forgot Week 1? Part 1 of the same 3Blue1Brown series, [Reinventing Entropy](https://www.youtube.com/watch?v=l6DKRf-fAAM), is a great recap.

## Key ideas you should be able to explain by the end

- Why a message's interval has width equal to its probability, and why naming it costs about −log₂ of that.
- Why arithmetic coding loses under 2 bits on the whole message, when Huffman can lose almost 1 bit per *symbol*.
- What underflow is, and how pending bits fix it.
- Why an adaptive model needs no header.
- Why the model must predict *before* it updates.
- Why long contexts hurt when data is limited, and how blending fixes it.

## Go deeper (optional)

- [Introduction to Arithmetic Coding: Theory and Practice (Amir Said)](https://arxiv.org/abs/2302.00819): the careful, complete version.
- [Stanford EE274 Data Compression, Lecture 6: Arithmetic Coding](https://classcentral.com/course/youtube-stanford-ee274-data-compression-i-2023-i-lecture-6-arithmetic-coding-289258): a full university lecture on it.
- [Reference arithmetic coding (Project Nayuki)](https://www.nayuki.io/page/reference-arithmetic-coding): clean code in several languages. **Only open it after your Part 2 passes.** Then compare: what did they do differently?

Stuck? [`DEBUGGING.md`](DEBUGGING.md) first, then the group.
