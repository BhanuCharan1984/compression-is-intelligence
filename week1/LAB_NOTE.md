# Week 1 lab note — <Bhanu Charan>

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
A) python_code, english, random_64 (didn't include hindi_marathi as the bpc unit is not fair). As the syntax in code is strict, it makes it easier to predict.(colons, indentation, return and stuff).
2. **The lower bound that isn't.** Huffman can never go below the order-0 entropy, but gzip does. Explain exactly which assumption gzip violates.
A) The "source that emits each symbol independently"(order-0) assumption. 
3. **The wrong model.** In 5b, coding English with the Python model cost how many extra bits per character? How close was that to the KL divergence you computed in Part 4? What does this predict about a language model trained on code and then used on Shakespeare?
A) 0.390 extra bits per character. 0.415 is the KL divergence, so its considerably close. The language model will learn a distribution which is pretty different from english, resulting in poorer predictions and larger compressed files.
4. **Huffman's flaw.** For the 99%-`a` source: what k would block Huffman need to get within 5% of the entropy, and how many blocks would the codebook have to cover? Why is that a dead end?
A) ~253, so ~2^(253) blocks. It is a dead end because 2^(253)(complete code book) is physically impossible to store or transmit.
5. **Too good to be true** *(only if you did Part 6)*. Why does the plug-in conditional entropy fall towards 0 as k grows? How would you measure it honestly?
6. **Units** *(only if you added Hindi/Marathi)*. Is bits per *character* a fair way to compare English and Devanagari? Propose a fairer unit and justify it.
A) No. bits per number of unicode characters is fairer instead of UTF-8 bytes, because in Devanagari, for each unicode character, byte 1 and byte 2 is almost always fixed, making them easier to predict. But intuitively too, we would want number of bits used for a character in the language right.

## 3. One thing that surprised me

That the Huffman coding was invented by a student trying to do his term paper, also given how intuitive it was, was surprised to see that. Maybe it became intuitive after actually seeing the method.

## 4. Expedition

Which expedition, and a link to `expeditions/<E?>/my_work/FINDINGS.md`.
E1, Link: https://github.com/BhanuCharan1984/compression-is-intelligence/blob/main/week1/expeditions/E1_mystery_files/my_work/FINDINGS.md

## 5. Bonus (optional)

- Shannon game: who played, how many characters, average guesses, entropy of the guess counts.
- Lowest meaningful gzip text: what it is and its bpc.
