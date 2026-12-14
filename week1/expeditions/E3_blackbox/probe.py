"""
Lab bench for Expedition E3. Plumbing only: making inputs and measuring outputs.
The experiments, and the conclusions, are yours.

    from probe import *
    sizes(b"hello")                       # compressed size under every compressor
    sweep(lambda d: repeat_at_distance(1000, d), [1_000, 10_000, 100_000])
"""
import bz2, lzma, random, zlib

COMPRESSORS = {
    "gzip-1": lambda b: zlib.compress(b, 1),
    "gzip-9": lambda b: zlib.compress(b, 9),
    "bzip2-1": lambda b: bz2.compress(b, 1),
    "bzip2-9": lambda b: bz2.compress(b, 9),
    "xz-0": lambda b: lzma.compress(b, preset=0),
    "xz-6": lambda b: lzma.compress(b, preset=6),
    "xz-9": lambda b: lzma.compress(b, preset=9),
}


def rand_bytes(n, seed=0):
    """n incompressible bytes. Same seed, same bytes."""
    return random.Random(seed).randbytes(n)


def sizes(data, which=None):
    """{compressor name: compressed size in bytes}."""
    names = which or COMPRESSORS
    return {k: len(COMPRESSORS[k](data)) for k in names}


def repeat_at_distance(block, distance, seed=0):
    """A random block, then `distance - block` bytes of fresh random filler, then the same block again.

    The second copy starts exactly `distance` bytes after the first one started.
    Requires distance >= block.
    """
    assert distance >= block, "distance is measured start-to-start, so it must be >= block"
    b = rand_bytes(block, seed)
    filler = rand_bytes(distance - block, seed + 1)
    return b + filler + b


def sweep(make, xs, which=None):
    """Run make(x) for every x and measure it. Returns {compressor: [size for each x]}."""
    names = list(which or COMPRESSORS)
    out = {k: [] for k in names}
    for x in xs:
        s = sizes(make(x), names)
        for k in names:
            out[k].append(s[k])
    return out


def plot_sweep(xs, results, xlabel="x", ylabel="compressed bytes", logx=False, title=None):
    """Quick matplotlib plot of a sweep() result."""
    import matplotlib.pyplot as plt
    plt.figure(figsize=(8, 4.5))
    for k, ys in results.items():
        plt.plot(xs, ys, marker=".", label=k)
    if logx:
        plt.xscale("log")
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    if title:
        plt.title(title)
    plt.grid(alpha=0.3)
    plt.legend()
    plt.show()
