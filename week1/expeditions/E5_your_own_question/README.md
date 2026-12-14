# 🚀 E5 — Your own question

The best research questions are the ones nobody handed you. If something in this week made you think *"wait, but what about…"*, chase it.

## How it works

1. **By Wednesday night**, post a 3-line proposal in the group (or DM the mentor):
   - the question,
   - the experiment that would answer it,
   - what result would surprise you.
2. Get a 👍 (or a nudge to sharpen it).
3. Same deliverables as every expedition: `my_work/lab.ipynb` + `my_work/FINDINGS.md`.

A good question is **measurable this week with what you have** and has **an answer you can't just look up**.

## Starting points (steal one, or ignore them all)

- **Syntax or names?** Python compresses better than English. Is that because of syntax (keywords, indentation) or because identifiers repeat? Design a controlled experiment: rename every identifier to random strings, strip comments, normalise whitespace. Which change costs the most bits?
- **Information per meaning.** The Universal Declaration of Human Rights exists in hundreds of languages, all saying the same thing. Compress English, Hindi, Marathi and a few others. Per character, per byte, per *meaning*: which language is most efficient? Does the ranking depend on the unit?
- **Your own chats.** Is casual chat text more or less predictable than formal prose? (Use only your *own* messages, and never commit them: keep them in `data/`, which is gitignored.)
- **Music as text.** Take a few MIDI files, turn them into note sequences, and compare entropy across genres. Is pop more compressible than jazz?
- **Code across languages.** Same algorithm in C, Python, Rust and Haskell (Rosetta Code). Which language is least redundant?
- **Compression as a fingerprint.** Concatenate an unknown text with known authors' texts and see which pairing compresses best. Can gzip tell Shakespeare from Marlowe? (Sneak peek of Week 4's extension C.)
