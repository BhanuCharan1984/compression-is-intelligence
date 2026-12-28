# When your coder doesn't work

It probably won't work the first time, that's normal. Don't keep rereading the code. Do this:

1. Run `golden_check(Encoder)`. It names the first step where your encoder goes wrong.
2. Take the registers it prints from *before* that step, and do that one step on paper.
3. Now you know what should have happened. Compare with your code.

If the encoder passes and things still break, the problem is in the decoder or in the loop around it. Find your symptom below. I don't give the fix, only where to look.

## Encoder

| What you see | Where to look |
| --- | --- |
| Wrong on the very first step, `high` is off by one | `high` is *inclusive*. Check the `- 1`, and check what gets shifted in at the bottom when you zoom. |
| Wrong on the very first step, `high` is way off | Which of `low` and `high` do you compute first? What does the second formula use? |
| `pending` is right, then suddenly too big a few steps later | What should happen to `pending` after you've paid the bits? |
| It fails at "straddling the middle" or "uneven table", or it hangs forever | Case 3. Also check that you keep looping until *none* of the cases apply. |
| Every step is right, but `finish()` is not | How many bits do you owe at the end? And are the owed bits the same as the bit you just wrote, or the opposite? |

## Decoder

| What you see | Where to look |
| --- | --- |
| `target out of range` | The `target` formula, very carefully. Both the `+ 1` and the `- 1` matter. |
| The first 50 or 100 symbols are right, then one is wrong | Also `target`. A rounding mistake only shows when a value lands right at the edge of a slice. |
| The first few symbols are right, then garbage | Do you do the same three things to `value` that you do to `low` and `high`, in the same order? |

## Model and loop

| What you see | Where to look |
| --- | --- |
| Even one byte fails to round trip | Are you updating the model before you encode? The decoder can't do that. |
| The first byte is right and everything after is wrong | Does your decoder update its model at all? Does it start with a *fresh* one? |
| It works for k = 2 and fails for k = 0 | `history[-0:]` in Python is not empty. It's everything. |
| It works on short files and fails on long ones | Totals. What happens at `MAX_TOTAL`? |
| Your real size is much bigger than the total surprise | The coder is wasting bits. Look at `waveform`: do the two lines drift apart? |

## Two more tricks

- **Make it smaller.** Three symbols, two letters, a table like `[2, 1, 1]`. If a bug survives there, you can see all of it on one page.
- **Ask properly.** In the group, post the output of `golden_check`, or the failing test with its message. With only "it's not working" nobody can help you.
