# ⛳ E2 — Kolmogorov Golf

> The **Kolmogorov complexity** K(x) of a string is the length of the shortest program that prints it.
> It is the ultimate compressed size, better than any compressor, and it is **provably uncomputable**.
> You can never know you've found it. You can only keep getting closer.

In `targets/` there are six strings. For each one, write the **shortest Python program** that prints it exactly.
Score = program size in bytes. Smaller wins.

| Target | Size | What we tell you |
| --- | ---: | --- |
| `t1.txt` | 23,892 chars | A warm-up. Look at it. |
| `t2.txt` | 8,192 chars | Zeros and ones with a famous pattern. bzip2 already crushes it to 61 bytes: can you beat a compressor that doesn't even pay for its own decompressor? |
| `t3.txt` | 3,002 chars | You know this number. Can your program compute it in under 10 seconds? |
| `t4.txt` | 16,384 chars | Zeros and ones. Looks random. Every compressor agrees it's incompressible. **It isn't.** |
| `t5.txt` | 20,000 chars | A, C, G and T. Looks random. Its generator fits on one line of standard-library Python. |
| `t6.txt` | 4,000 chars | Shakespeare. No hidden rule here, just you against the compressors. What is the smallest *self-contained* program? |

Run `python golf_check.py --targets` to see what gzip, bzip2 and xz manage on each target. Those numbers don't even include
the decompressor, so beating them means your *program* is smaller than their *output*.

## Rules

- Python 3.10+ standard library only. No network, no reading files (including the targets), no subprocesses.
- At most 10 seconds and a sane amount of memory on a laptop.
- Output must match the target exactly (one trailing newline is forgiven).
- Name your programs `my_work/t1.py`, `my_work/t3_spigot.py`, and so on (anything starting with the target id).
- Check them with:
  ```bash
  python golf_check.py my_work/          # all of them
  python golf_check.py my_work/t4.py     # one
  ```

## What to hand in

- `my_work/t*.py`: your best program for each target you attempted (attempt at least 4 of the 6)
- `my_work/FINDINGS.md`:
  - your score table vs the compressors,
  - for t4 and t5: **how you discovered the generator**. The detective work is the point, so show the measurements and hypotheses that failed too,
  - for t6: what limits you, and how close you think you are to K(x),
  - a paragraph answering: *Your t4 program is tiny, yet every compressor failed. What does a compressor fundamentally assume about data that your program doesn't?*

## Leaderboard

Post your score line (the `your best:` line from the checker, **numbers only, no code**) in the group by Sunday.
The board in [`LEADERBOARD.md`](LEADERBOARD.md) is updated every Monday. Programs are revealed after the week closes.

<details>
<summary>Hint for t4</summary>

Read the bits as a binary fraction. Have you seen that number before?
</details>

<details>
<summary>Hint for t5</summary>

Pseudo-random generators are deterministic: same seed, same output. The seed is a non-negative integer below one million. What does that make the Kolmogorov complexity of 20,000 "random" letters?
</details>

## Reading

- [Kolmogorov complexity (Wikipedia)](https://en.wikipedia.org/wiki/Kolmogorov_complexity): especially "Uncomputability" and "Compression"
- [Tips for golfing in Python](https://codegolf.stackexchange.com/questions/54/tips-for-golfing-in-python)
