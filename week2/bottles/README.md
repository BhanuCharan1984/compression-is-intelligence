# Messages in bottles

Six files, all compressed with the coder and the models from this week's notebook. If your decoder follows the same rules, it can open them.

You open 1 and 2 in the notebook. The other four are optional.

| | Model used | Text | Coded | sha256 of the text starts with |
| --- | --- | ---: | ---: | --- |
| 1 | Fixed table, in `bottle1_table.json` | 326 | 171 | `edde402f6a252498` |
| 2 | Fresh `OrderK(0, inc=32)` | 370 | 218 | `9e7e41fbe56dc146` |
| 3 | Fresh `OrderK(2, inc=32)` | 580 | 473 | `6727513dc4f2efa0` |
| 4 | An `OrderK`, settings not given | 557 | 357 | `7ae59d85eb9feb7c` |
| 5 | `OrderK(3, inc=8)` that had **already read** `shakespeare[:200_000]` | 447 | 191 | `443267924ad8ad6c` |
| 6 | Fresh `OrderK(2, inc=64)`, but **exactly one bit is flipped** | 371 | 318 | `3d90e68a4d09ca8e` |

**File format:** 4 bytes, the length of the text (big-endian), then the coded bits. In bottle 6 the flipped bit is not in the first 4 bytes.

Each bottle tells you something about the next one, so go in order. The hash is there to check your answer.

## First blood

Bottle 6 ends with six words. First person to post them in the group, *by themselves with no explanation*, gets first blood. Until then please don't share what's inside any bottle, or the settings for bottle 4.

## Write these down as you go

- **Bottle 3** has a longer memory than bottle 2, and still needs more bits per character. Why?
- **Bottle 4:** how did your program decide that a text "looks like English"? Try to do it without a word list.
- **Bottle 5:** compress the same text with a *fresh* `OrderK(3, inc=8)` and compare the sizes. What did reading Shakespeare first save? Should it count? (We come back to this in Week 4.)
- **Bottle 6:** plot how "English" the text looks against the position of the bit you flip. Then explain why one wrong bit ruins everything after it, and why that isn't a bug.

If the bottles from 3 onwards don't open but 1 and 2 do, check two rules in the notebook: what the context is at the very start, before there are k bytes of history, and the exact formula for `freq`.
