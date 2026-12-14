"""
Kolmogorov Golf checker.

    python golf_check.py my_programs/t3.py      # check one program
    python golf_check.py my_programs/           # check every t*.py in a folder
    python golf_check.py --targets              # show the targets and the sizes to beat

A program for target tN must be named tN*.py (e.g. t3.py, t3_spigot.py).
Score = size of the program file in bytes. Smaller is better.
"""
import bz2, lzma, re, subprocess, sys, tempfile, zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
TARGETS = HERE / "targets"
TIME_LIMIT = 10  # seconds

# The rules are honour-based; this catches accidents, not determined cheaters.
# Every leaderboard program is read by a human.
BANNED = [r"\bopen\s*\(", r"\bPath\b", r"read_text|read_bytes", r"\burllib\b", r"\bsocket\b",
          r"\bsubprocess\b", r"\b__file__\b", r"targets", r"\bos\.system\b", r"\bimportlib\b"]


def load_target(tid):
    p = TARGETS / f"{tid}.txt"
    if not p.exists():
        sys.exit(f"no target {p.name}")
    return p.read_text(encoding="utf-8")


def reference_sizes(target):
    b = target.encode()
    literal = len(f"print({target!r})".encode())
    return {
        "print(literal)": literal,
        "gzip -9": len(zlib.compress(b, 9)),
        "bzip2 -9": len(bz2.compress(b, 9)),
        "xz -9e": len(lzma.compress(b, preset=9 | lzma.PRESET_EXTREME)),
    }


def check(prog):
    m = re.match(r"(t\d+)", prog.name)
    if not m:
        print(f"skip {prog.name}: name must start with t1..t6")
        return None
    tid = m.group(1)
    target = load_target(tid)
    src = prog.read_bytes()
    size = len(src)

    text = src.decode("utf-8", errors="replace")
    hits = [pat for pat in BANNED if re.search(pat, text)]
    if hits:
        print(f"{prog.name}: REJECTED (looks like file/network/process access: {hits})")
        return None

    with tempfile.TemporaryDirectory() as tmp:  # run somewhere the targets are not
        try:
            r = subprocess.run([sys.executable, "-I", str(prog.resolve())], cwd=tmp,
                               capture_output=True, timeout=TIME_LIMIT)
        except subprocess.TimeoutExpired:
            print(f"{prog.name}: TIMEOUT (> {TIME_LIMIT} s)")
            return None
    if r.returncode != 0:
        err = r.stderr.decode(errors="replace").strip().splitlines()[-1:] or ["?"]
        print(f"{prog.name}: CRASHED ({err[0]})")
        return None

    out = r.stdout.decode("utf-8", errors="replace")
    if out.rstrip("\n") != target.rstrip("\n"):
        n = next((i for i, (a, b) in enumerate(zip(out, target)) if a != b), min(len(out), len(target)))
        print(f"{prog.name}: WRONG OUTPUT (first difference at char {n:,}; "
              f"got {len(out):,} chars, want {len(target):,})")
        print(f"    want ...{target[max(0, n-20):n+20]!r}")
        print(f"    got  ...{out[max(0, n-20):n+20]!r}")
        return None

    refs = reference_sizes(target)
    best = min(refs.values())
    beat = [k for k, v in refs.items() if size < v]
    print(f"{prog.name}: OK  {size:,} bytes   "
          f"({size / best:.2f}x the best reference; beats {', '.join(beat) if beat else 'nothing yet'})")
    return tid, size


def show_targets():
    print(f"{'target':8s}{'chars':>8s}" + "".join(f"{k:>16s}" for k in reference_sizes("x")))
    for p in sorted(TARGETS.glob("t*.txt")):
        t = p.read_text(encoding="utf-8")
        print(f"{p.stem:8s}{len(t):>8,d}" + "".join(f"{v:>16,d}" for v in reference_sizes(t).values()))
    print("\nAll sizes in bytes. Your program has to beat these to be interesting.")


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return
    if args[0] == "--targets":
        show_targets()
        return
    path = Path(args[0])
    progs = sorted(path.glob("t*.py")) if path.is_dir() else [path]
    results = [r for r in (check(p) for p in progs) if r]
    if len(progs) > 1:
        best = {}
        for tid, size in results:
            best[tid] = min(size, best.get(tid, size))
        print("\nyour best:", "  ".join(f"{k}={v}" for k, v in sorted(best.items())))


if __name__ == "__main__":
    main()
