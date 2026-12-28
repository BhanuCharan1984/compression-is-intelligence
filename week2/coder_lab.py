"""Your workbench for Week 2: pictures and a debugger for the code YOU write.

Nothing in here can compress anything. It only looks at your own functions and shows you what they did.

    paper("P1", "...")                            Part 0: checks your pen-and-paper answers
    draw_zoom(message_interval, "ba", probs)      Part 1: the interval shrinking, one row per letter
    scope(Encoder, [1, 2], [2, 1, 1])             Part 2: every register after every symbol, as a table
    golden_check(Encoder)                         Part 2: finds the first step where your encoder goes wrong
    waveform(Encoder, syms, freqs)                Part 2: the same registers as waveforms
    surprise_map(data, bits)                      Part 3 on: your text, coloured by what each letter cost
"""
import html
import json
import math
from itertools import accumulate
from pathlib import Path

HERE = Path(__file__).resolve().parent
FULL = 1 << 32
PAPER = {"P1": "411c06c8d225fc7c", "P2": "67c75b6f2c824319", "P3": "6d72c4c385c3c1b8",
         "P4": "e6f4e70582aff0b0", "P5": "3533595579ce3e2f"}
INK, MUTED, GRID = "#0b0b0b", "#52514e", "#e1e0d9"
BLUE, ORANGE, PALE = "#257de0", "#f47230", "#cfe2f9"


# ---------------------------------------------------------------- Part 0

def paper(question, answer):
    "Check a pen-and-paper answer. Spaces and capitals don't matter."
    import hashlib
    key = "".join(str(answer).lower().split())
    ok = hashlib.sha256(f"cii-week2-{question}-{key}".encode()).hexdigest()[:16] == PAPER[question]
    print(f"{question}: {'correct' if ok else 'not yet. Check your working before you check your typing.'}")
    return ok


# ---------------------------------------------------------------- Part 1

def draw_zoom(message_interval, msg, probs):
    "One row per letter. Each row stretches the slice chosen in the row above to full width."
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(8, 0.95 * len(msg) + 0.6))
    for row, ch in enumerate(msg):
        lo, hi = map(float, message_interval(msg[:row], probs))
        y, x = -row, 0.0
        for s, p in probs.items():
            p = float(p)
            ax.barh(y, p, left=x, height=0.5, color=BLUE if s == ch else PALE, edgecolor="white", linewidth=2)
            if p > 0.03:
                ax.text(x + p / 2, y, repr(s)[1:-1], ha="center", va="center", color="white" if s == ch else INK)
            if s == ch and row + 1 < len(msg):
                ax.plot([x, 0], [y - 0.25, y - 0.75], color=MUTED, lw=0.8)
                ax.plot([x + p, 1], [y - 0.25, y - 0.75], color=MUTED, lw=0.8)
            x += p
        ax.text(-0.01, y, f"{lo:.4g}", ha="right", va="center", color=MUTED, fontsize=9)
        ax.text(1.01, y, f"{hi:.4g}", ha="left", va="center", color=MUTED, fontsize=9)
    lo, hi = map(float, message_interval(msg, probs))
    ax.set_title(f"'{msg}' ends in [{lo:.6g}, {hi:.6g}): width {hi - lo:.4g} = {-math.log2(hi - lo):.2f} bits",
                 loc="left", fontsize=10, color=INK)
    ax.set_xlim(-0.12, 1.12)
    ax.axis("off")
    plt.show()


# ---------------------------------------------------------------- Part 2

def _bits_out(enc):
    "Every bit written so far, as a string."
    out = enc.out
    return "".join(f"{b:08b}" for b in out.buf) + (f"{out.acc:0{out.n}b}" if out.n else "")


def _steps(Encoder, syms, freqs):
    cum = [0, *accumulate(freqs)]
    enc = Encoder()
    for s in syms:
        enc.encode(cum[s], cum[s + 1], cum[-1])
        yield s, enc


def _top(v):
    return f"{v >> 24 & 255:08b}…" if 0 <= v < FULL else "out of range"


def scope(Encoder, syms, freqs, names=None, limit=40):
    "Print the encoder's registers after every symbol. `freqs` is the table, `syms` are indices into it."
    print(f"{'step':>4}  {'symbol':8}{'low':12}{'high':12}{'pending':>7}   bits written in this step")
    print(f"{'':4}  {'(start)':8}{_top(0):12}{_top(FULL - 1):12}{0:7d}")
    before = ""
    for i, (s, enc) in enumerate(_steps(Encoder, syms, freqs)):
        if i == limit:
            print(f"  ... stopped after {limit} steps")
            return
        now = _bits_out(enc)
        print(f"{i + 1:4d}  {str(names[s] if names else s):8}{_top(enc.low):12}{_top(enc.high):12}"
              f"{enc.pending:7d}   {now[len(before):] or '-'}")
        before = now
    print(f"\n{len(before)} bits so far, {enc.pending} pending" if syms else "")


def golden_check(Encoder):
    """Compare your encoder with recorded traces of a correct one and stop at the FIRST difference.
    This is how chips are verified: run the design next to a golden model and catch the first wrong cycle."""
    cases = json.loads((HERE / "golden.json").read_text())
    for c in cases:
        start = ([0, FULL - 1, 0], "")
        for i, ((s, enc), (low, high, pending, bits)) in enumerate(zip(_steps(Encoder, c["syms"], c["freqs"]), c["trace"])):
            got = ([enc.low, enc.high, enc.pending], _bits_out(enc))
            want = ([low, high, pending], start[1] + bits)
            if got != want:
                print(f"First difference: case {c['name']!r}, step {i + 1} of {len(c['syms'])}\n")
                print(f"  table {c['freqs']}, message {c['syms'][:i + 1]}")
                print(f"  before this step   low={start[0][0]:>10}  high={start[0][1]:>10}  pending={start[0][2]}")
                print(f"  symbol {s} owns counts {sum(c['freqs'][:s])}..{sum(c['freqs'][:s + 1])} of {sum(c['freqs'])}\n")
                for name, g, w in zip(("low", "high", "pending"), got[0], want[0]):
                    print(f"  {name:8} yours {g:>11}   golden {w:>11}{'' if g == w else '   <--'}")
                a, b = got[1][len(start[1]):], bits
                print(f"  {'bits':8} yours {a or '-':>11}   golden {b or '-':>11}{'' if got[1] == want[1] else '   <--'}")
                raise AssertionError("your encoder and the golden trace disagree (details printed above)")
            start = want
        enc = Encoder()
        cum = [0, *accumulate(c["freqs"])]
        for s in c["syms"]:
            enc.encode(cum[s], cum[s + 1], cum[-1])
        if enc.finish().hex() != c["final"]:
            raise AssertionError(f"case {c['name']!r}: every step is right, but finish() is not")
    print(f"golden_check: {len(cases)} traces, {sum(len(c['syms']) for c in cases)} steps, no differences")


def waveform(Encoder, syms, freqs):
    "The registers over time, drawn like a logic analyser would."
    import matplotlib.pyplot as plt
    total = sum(freqs)
    lows, highs, pend, sent, ideal, acc = [0], [1], [0], [0], [0], 0
    for s, enc in _steps(Encoder, syms, freqs):
        acc -= math.log2(freqs[s] / total)
        lows.append(enc.low / FULL), highs.append((enc.high + 1) / FULL)
        pend.append(enc.pending), sent.append(len(_bits_out(enc))), ideal.append(acc)
    t = range(len(lows))
    fig, axs = plt.subplots(3, 1, figsize=(9, 5.6), sharex=True, gridspec_kw={"height_ratios": [2, 1, 2]})
    axs[0].fill_between(t, lows, highs, step="post", color=PALE)
    axs[0].step(t, lows, where="post", color=BLUE, lw=1.5)
    axs[0].step(t, highs, where="post", color=BLUE, lw=1.5)
    axs[0].axhline(0.5, color=MUTED, lw=0.8, ls=":")
    axs[0].set_title("the window: low to high, as a fraction of 2³² (dotted: HALF)", loc="left", fontsize=9, color=INK)
    axs[1].step(t, pend, where="post", color=BLUE, lw=1.5)
    axs[1].set_title("pending bits", loc="left", fontsize=9, color=INK)
    axs[2].plot(t, ideal, color=ORANGE, lw=2, label="total surprise")
    axs[2].step(t, sent, where="post", color=BLUE, lw=1.5, label="bits actually written")
    axs[2].legend(frameon=False, fontsize=9, loc="upper left")
    axs[2].set_title("bits", loc="left", fontsize=9, color=INK)
    axs[2].set_xlabel("symbols encoded", color=MUTED)
    axs[1].yaxis.get_major_locator().set_params(integer=True)
    axs[1].set_ylim(-0.2, max(4, max(pend)) * 1.1)
    for a in axs:
        a.spines[["top", "right"]].set_visible(False)
        a.grid(axis="y", color=GRID, lw=0.6)
        a.set_axisbelow(True)
        a.tick_params(colors=MUTED, labelsize=8)
    fig.tight_layout()
    plt.show()


# ---------------------------------------------------------------- Part 3 onwards

def surprise_map(data, bits, title="", save=None):
    """Show `data` (bytes) with every byte shaded by what it cost. `bits` is a list, one number per byte.
    Hover over a letter for the exact cost. Pass save="map.html" to keep it."""
    assert len(bits) == len(data), "one cost per byte"
    out, i = [], 0
    text = data.decode("utf-8", errors="replace") if len(data.decode("utf-8", errors="ignore").encode()) == len(data) \
        else data.decode("latin-1")
    wide = len(text) != len(data)
    for ch in text:
        n = len(ch.encode("utf-8")) if wide else 1
        cost = sum(bits[i:i + n])
        i += n
        a = min(cost / 10, 1) * 0.75
        shown = "↵\n" if ch == "\n" else "·" if ch == " " and cost > 4 else html.escape(ch)
        out.append(f'<span title="{html.escape(repr(ch), quote=True)}: {cost:.2f} bits" '
                   f'style="background:rgba(37,125,224,{a:.2f})">{shown}</span>')
    avg = sum(bits) / max(1, len(text))
    scale = "".join(f'<span style="background:rgba(37,125,224,{v / 10 * .75:.2f});padding:0 .5em">{v}</span>'
                    for v in (0, 2, 4, 6, 8, 10))
    page = (f'<div style="background:#fff;color:#0b0b0b;padding:12px;font:14px/1.7 ui-monospace,Menlo,Consolas,monospace">'
            f'<div style="font-size:12px;color:#52514e;margin-bottom:8px">{html.escape(title)} '
            f'average {avg:.3f} bpc &nbsp; bits: {scale}+</div>'
            f'<div style="white-space:pre-wrap;overflow-wrap:anywhere">{"".join(out)}</div></div>')
    if save:
        Path(save).write_text(f'<!doctype html><meta charset="utf-8">{page}', encoding="utf-8")
    try:
        from IPython.display import HTML, display
        display(HTML(page))
    except ImportError:
        print(f"{title} average {avg:.3f} bpc (pass save='map.html' to see the colours outside a notebook)")
