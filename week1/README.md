# Week 1 — Information is surprise

**Mon 14 Dec → Sun 20 Dec 2026** · about 8–10 hours · no marks, just ✅ done / ⏳ not yet

> Raw text spends 8 bits on every character. Shakespeare needs about 3.2 if you ask gzip, 2.5 if you ask bzip2,
> and somewhere near **1** if you ask a human. This week you find out where all those missing bits went,
> and why the loss function of every language model you will ever train is secretly a file size.

## The two tracks

**🧱 Core track** (`starter.ipynb`, guided, with tests). You build the measuring instruments:
surprise, entropy, cross-entropy and KL divergence, real compressor baselines, and a Huffman coder with a bit-exact round trip.
Then you break Huffman in three different ways, which is exactly why Week 2 exists.

**🧭 Expedition track** (`expeditions/`, open-ended, pick at least one). No tests and no single right answer, and
pasting the prompt into ChatGPT won't solve it. The data is hidden, the generators are secret, and the only
way through is to measure things yourself:

| | Expedition | One-line pitch |
| --- | --- | --- |
| E1 | 🔍 **Mystery Files** | 13 unlabelled binary files. Identify every one using nothing but information measures. Some of them hide messages. |
| E2 | ⛳ **Kolmogorov Golf** | Write the *shortest* Python program that prints each target. Two targets have secret generators. Live leaderboard. |
| E3 | 🧪 **Black-box Archaeology** | Reverse-engineer gzip, bzip2 and xz with experiments alone. Find their hidden parameters, then beat them at their own game. |
| E4 | 📏 **The Entropy of English** | How many bits does a character of English *really* carry? Bound it from above and below, with error bars. |
| E5 | 🚀 **Your own question** | Propose a question nobody has handed you. Get a 👍 from the mentor by Wednesday. |

## Suggested week

| Day | Do this | Time |
| --- | --- | --- |
| Mon | [`SETUP.md`](../SETUP.md) · skim the expeditions and pick one | 1 h |
| Mon–Tue | Watch 3Blue1Brown on Wordle · read Colah's *Visual Information* · notebook Parts 1–3 | 2.5 h |
| Wed | Notebook Part 4 (cross-entropy). **Start your expedition today**, not on Saturday | 2 h |
| Thu | MacKay Ch. 5 · notebook Part 5 (Huffman + 5b + 5c) | 2 h |
| Fri–Sat | Expedition deep dive · Part 6 ⭐ if you want it | 2–3 h |
| Sun | Lab note · push · submit the form before **23:59** | 0.5 h |

Reading list with links: [`resources.md`](resources.md).

## What you hand in

1. `week1/starter.ipynb`, run top to bottom **with outputs saved**, all tests passing
2. `week1/LAB_NOTE.md` (copy `LAB_NOTE_TEMPLATE.md`): one table and short, sharp answers
3. Your expedition folder: `week1/expeditions/<E?>/my_work/` with a notebook that runs top to bottom, plus `FINDINGS.md`
4. The submission form: your repo link and the **commit hash** you want me to look at

What counts as done, and how to submit: [`assignment1.md`](assignment1.md).

## Rules of the road

- **AI tools are allowed.** Use ChatGPT, Claude or Copilot to explain, debug, or argue with you. But every claim you make has to be backed by **your own measurement on this data**. "ChatGPT says gzip's window is 32 KB" isn't a finding; a plot with the cliff where *you* found it is. (And if you measure carefully, you will find that the famous number is slightly wrong.)
- **Never paste the tests away.** Don't edit test cells. If a test looks wrong, tell the mentor; finding a real bug in a test earns a shout-out.
- **Stuck for more than 30 minutes?** Post in the group with the cell, the error, and what you tried. Or ask for a 15-minute unblock call.
- **Discussing ideas is encouraged; sharing code or answers is not.** Expedition findings in particular stay secret until Monday's reveal. Don't spoil the hunt for others.

## Leaderboards and glory (just for fun)

- ⛳ **Golf board** (E2): smallest program per target, updated every Monday.
- 🔍 **First blood** (E1): the first person to post the hidden passphrase in the group.
- 🗜️ **Lowest meaningful gzip**: the real, meaningful text with the lowest gzip bpc you can find (not `aaaa…`). Post the text and its number.

Next week: arithmetic coding fixes everything that is wrong with Huffman, and your models start learning while they compress.
