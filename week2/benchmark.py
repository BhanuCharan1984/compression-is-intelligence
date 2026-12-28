"""Score a compressor the way the leaderboard does.

    python benchmark.py my_work/zipv1.py                # correctness files + 100 KB of Shakespeare
    python benchmark.py my_work/zipv1.py my_text.txt    # your own files as well

Compression and decompression run in two separate processes, so nothing can be passed along in memory.
A compressor only gets a score if every file comes back bit-exact.
"""
import ast, bz2, lzma, random, subprocess, sys, tempfile, time, urllib.request, zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
TIMEOUT = 300     # seconds, for each direction, for each file
BANNED = {"zlib", "gzip", "bz2", "lzma", "zipfile", "tarfile", "compression", "zstandard", "brotli"}


def shakespeare():
    p = HERE / "data" / "english.txt"
    if not p.exists():
        p.parent.mkdir(exist_ok=True)
        urllib.request.urlretrieve(
            "https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt", p)
    return p.read_bytes()


def correctness_files():
    rng = random.Random(42)
    return {
        "empty file": b"",
        "one byte": b"\x00",
        "all 256 bytes": bytes(range(256)),
        "10 KB of zeros": bytes(10_000),
        "5 KB random": rng.randbytes(5_000),
        "utf-8 hindi": "सूचना ही आश्चर्य है। ".encode() * 50,
    }


def banned_imports(script):
    found = set()
    for node in ast.walk(ast.parse(Path(script).read_text(encoding="utf-8"))):
        if isinstance(node, ast.Import):
            found |= {a.name.split(".")[0] for a in node.names}
        elif isinstance(node, ast.ImportFrom) and node.module:
            found.add(node.module.split(".")[0])
    return sorted(found & BANNED)


def round_trip(script, data):
    "Return (compressed size, seconds to compress, seconds to decompress). Raises RuntimeError if anything is wrong."
    script = str(Path(script).resolve())
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        (d / "in").write_bytes(data)
        times = []
        for mode, src, dst in (("compress", "in", "blob"), ("decompress", "blob", "out")):
            t = time.time()
            try:
                r = subprocess.run([sys.executable, script, mode, str(d / src), str(d / dst)],
                                   capture_output=True, text=True, timeout=TIMEOUT)
            except subprocess.TimeoutExpired:
                raise RuntimeError(f"{mode} took longer than {TIMEOUT} s") from None
            times.append(time.time() - t)
            if r.returncode or not (d / dst).exists():
                last = (r.stderr.strip().splitlines() or ["no output file written"])[-1]
                raise RuntimeError(f"{mode} crashed: {last}")
            if mode == "compress":
                (d / "in").unlink()          # the decompressor gets the blob and nothing else
        out = (d / "out").read_bytes()
        if out != data:
            i = next((i for i, (a, b) in enumerate(zip(out, data)) if a != b), min(len(out), len(data)))
            raise RuntimeError(f"NOT LOSSLESS: first difference at byte {i:,}")
        return (d / "blob").stat().st_size, *times


def source_size(script):
    "Size of the compressor itself, compressed with xz: the 'program counts too' board."
    return len(lzma.compress(Path(script).read_bytes(), preset=9))


def bpc(size, data):
    return 8 * size / len(data.decode("utf-8", errors="replace"))


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    script, extra = sys.argv[1], sys.argv[2:]
    if bad := banned_imports(script):
        sys.exit(f"Not allowed: {', '.join(bad)}. The compression has to be yours.")

    ok = True
    print("Correctness")
    for name, data in correctness_files().items():
        try:
            size, *_ = round_trip(script, data)
            print(f"  ok    {name:15s} {len(data):>7,d} -> {size:>7,d} bytes")
        except RuntimeError as e:
            ok = False
            print(f"  FAIL  {name:15s} {e}")
    if not ok:
        sys.exit("\nFix these first. No score for a compressor that loses data.")

    files = {"shakespeare 100KB": shakespeare()[300_000:400_000]}
    files.update({Path(p).name: Path(p).read_bytes() for p in extra})
    src = source_size(script)
    print(f"\nScore (bits per character; your program is {src:,} bytes after xz)\n")
    print(f"{'file':20s}{'gzip':>8s}{'xz':>8s}{'bzip2':>8s}{'YOURS':>9s}{'+program':>10s}{'time':>13s}")
    for name, data in files.items():
        if not data:
            continue
        g, x, b = (len(f) for f in (zlib.compress(data, 9), lzma.compress(data, preset=9), bz2.compress(data, 9)))
        try:
            size, tc, td = round_trip(script, data)
        except RuntimeError as e:
            sys.exit(f"{name}: {e}")
        print(f"{name[:19]:20s}{bpc(g, data):8.3f}{bpc(x, data):8.3f}{bpc(b, data):8.3f}"
              f"{bpc(size, data):9.3f}{bpc(size + src, data):10.3f}{f'{tc:.0f}s + {td:.0f}s':>13s}")


if __name__ == "__main__":
    main()
