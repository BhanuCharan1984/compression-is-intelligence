# Week 1 lab note — <your name>

> Copy this file to `week1/LAB_NOTE.md` and fill it in. Short and sharp beats long.
> Every number to 3 decimals, every rate in bits per character (bpc).

## 1. The table

| Text | Order-0 H | Huffman | gzip | bzip2 | xz |
| --- | ---: | ---: | ---: | ---: | ---: |
| english | 4.761 | 4.799 | 3.156 | 2.504 | 2.848 |
| python_code | 4.412 | 4.455 | 1.999 | 1.909 | 1.915 |
| random_64 | 6.000 | 6.000 | 6.060 | 6.053 | 6.149 |
| hindi_marathi | 4.879 | 4.918 | 0.768 | 0.794 | 0.693 |

## 2. Questions (2–4 sentences each)

1. **Ranking.** Rank your texts from most to least predictable. What *kind* of structure makes the top one predictable?
2. **The lower bound that isn't.** Huffman can never go below the order-0 entropy, but gzip does. Explain exactly which assumption gzip violates.
3. **The wrong model.** In 5b, coding English with the Python model cost how many extra bits per character? How close was that to the KL divergence you computed in Part 4? What does this predict about a language model trained on code and then used on Shakespeare?
4. **Huffman's flaw.** For the 99%-`a` source: what k would block Huffman need to get within 5% of the entropy, and how many blocks would the codebook have to cover? Why is that a dead end?
5. **Too good to be true** *(only if you did Part 6)*. Why does the plug-in conditional entropy fall towards 0 as k grows? How would you measure it honestly?
6. **Units** *(only if you added Hindi/Marathi)*. Is bits per *character* a fair way to compare English and Devanagari? Propose a fairer unit and justify it.

## 3. One thing that surprised me

<one or two sentences>

## 4. Expedition

Which expedition, and a link to `expeditions/<E?>/my_work/FINDINGS.md`.

## 5. Bonus (optional)

- Shannon game: who played, how many characters, average guesses, entropy of the guess counts.
- Lowest meaningful gzip text: what it is and its bpc.
