# Week 2 lab note: <your name> Bhanu Charan

> Copy this file to `week2/LAB_NOTE.md`. Write like you're explaining it to a friend. Numbers to 3 decimals, in bpc.

## 1. The table

First 200,000 characters of Shakespeare, from the notebook:

| gzip | xz | bzip2 | best single order-k (which k?) | Blend(4) | my best model |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 3.164 | 2.848 | 2.504 | 2.855(k=3) | 2.344 | 2.292 |

`benchmark.py`, Shakespeare 100 KB: **2.416** bpc, and **2.564** with the program counted.

## 2. Questions (2–4 sentences each)

1. **Floats.** What did you guess, and when did it really break? How many bits of surprise was that, and why that number?
A)  I guessed 11(53/4.76~11.13) and it did break on 11th character(tho i guessed it will survive 11 chars) . That was 61.3 bits of surprise, not sure about why "61.3" exactly(mostly would have encountered a expensive 11th char), but as its >53, cant be represented with float.
2. **Owed bits.** Explain case 3 to a friend who knows binary but not compression. Why is the owed bit always the *opposite* of the next one?
A) case 3 is when low>=QUARTER and low < HALF, so low will be of the form "01....", and high < 3*QUARTER and high >= HALF, so high will be of the form "10...", and the number would be some where in [low,high], which is of the form "01.." or "10...", so even if we dont know the MSB, we know the bit after it if we know the next bit.
3. **Three curves.** Why is the best k for held-out text neither 0 nor 6? And last week the train-side number fell towards 0 as k grew, but this week it turns around and rises. What is different?
A) at k = 0, model ignores context, so we cant expect it to be the best k, at k=6, it was trained on train, so most of the 6-grams in held-out were never seen before, so its distribution will be more flat, requiring more bpc, so i guessed maybe 2 will be the sweet spot, but it turned out to be 3. Last week, we trained and tested on same data, so for a 6-gram or high k-gram, as there was no smoothing too, model would give 100% prob to one char, so it would be done with 0 bpc too.
4. **Learning speed.** What was the best `inc` for k = 0 and for k = 3? Why does it move?
A)For k = 0, 16 was the best inc, for k = 3, 256 was best. At lower k, we would see a lot updates, so keeping inc smaller prevents from overreacting to local outbursts, at higher k, observations are split across thousands of rare contexts, so you need a larger inc to overcome the 256-count uniform prior after just 1 or 2 matches.
5. **In sync.** Your decoder never receives the model. What exactly guarantees that it has the same one as the encoder at every step? Name one change that would silently break that.
A) both run identical operations and updates at every step(freqs -> quantise -> update). If we somehow disrupt the order of operations even at a single step, it would break that.

## 3. My worst bug

What did you see, what was it really, and how did you find it? If everything worked first time, use "Break your own coder" from the README.
When opening Bottle 1, my decoder failed because every frequency in my 256-entry list came back as 0. I used table.get(str(i), 0) assuming the JSON keys were stringified byte numbers like "65". Printing the first few entries of bottle1_table.json ([('\n', 7), (' ', 503), ...]) immediately showed the keys were characters, not numbers.

## 4. Where the bits go

A line or two from your `surprise_map`, with the most expensive letters marked. What do they have in common?
"F"or t"r"uth to "o'"er-pe"er.·""Ra"ther than "f"ool"·i"t "s"o",↵"

Tho there is some clear exceptions, most expensive letters are usually first letters of new words, capital letters after period or newline, and also newline is expensive.


## 5. Bottles, race, or something else

**Race:** at least three things you tried. Failed ideas are welcome.

| Idea | Why I thought it would help | bpc before → after | Kept? |
| --- | --- | --- | --- |
| Lowering d to 0.25 in Blend(4), did test only on the slice | Thought trusting longer contexts immediately after a single match would adapt faster | 3.307 → 3.680(on the slice) | No |
| Increasing max_k = 5, d = 15.0 (from Blend(4, 1.0) baseline) | Ran a nested loop on some k and d and found this gave the best results | 2.960 → 2.545(benchmark) | Yes |
| dk = d * (1 + 0.5 * k) * len(counter) with max_k = 6, d = 2.0 | Contexts followed by only 1 distinct character (len(counter) == 1) should be trusted much faster than high-entropy contexts, while scaling with k protects long contexts from noise | 2.545 → 2.416 (100k benchmark) | Yes |

**Bottles:** how you opened each one, and your answers to "Things to write down". *Don't paste the messages.*

Bottle 3:
    Used fresh OrderK(2,inc=32). i would guess its probably because the text is not big enough for 2-gram model, so most of the contexts would have been seen rarely, making the distribution flatter.
Bottle 4:
    I used a ref model, which is trained on "train". In a nested loop for (k,inc), i decompress with this and compress again with ref and store code length in a dict. Found the required setting by checking the min in the dict. and yeah how i opened answers the "Things to write down" too.
Bottle 5:
    Just trained a fresh OrderK(3,inc=8) on train and decompressed. with fresh model, we get 422 bytes, which is basically no compression at all. So reading Shakespeare did save bpc, but maybe that model takes up more space in decoder code.
Bottle 6:
    Just went on a loop with flipping that particular bit, and storing code length in dict, and found flipped bit easily by finding min. flipping a bit shifts value into a different sub interval, which causes decoder to pick up wrong symbol and also update wrongly, which corrupts every subsequent step. i dont know what the question means by a bug, but for me it feels like just a feature because of nearly optimal coding.

**Something else:** what you did, what you found, and a link to your work in `week2/my_work/`.

## 6. One thing that surprised me

<one or two sentences>

Few lines of code written by me, beating gzip, bzip2 and xz also, in terms of bpc, even after taking program into account.
