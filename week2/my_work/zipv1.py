from bisect import bisect_right
from collections import defaultdict, Counter
import collections
import sys
import numpy as np
BITS = 32
FULL = 1 << BITS
HALF = FULL >> 1
QUARTER = FULL >> 2
MAX_TOTAL = 1 << 16
class BitWriter:
    def __init__(self):
        self.buf, self.acc, self.n = bytearray(), 0, 0
    def write(self, bit):
        self.acc = (self.acc << 1) | bit
        self.n += 1
        if self.n == 8:
            self.buf.append(self.acc)
            self.acc = self.n = 0
    def getvalue(self):
        return bytes(self.buf) + (bytes([self.acc << (8 - self.n)]) if self.n else b"")
class BitReader:
    def __init__(self, data):
        self.data, self.pos = data, 0
    def read(self):
        i = self.pos >> 3
        bit = (self.data[i] >> (7 - (self.pos & 7))) & 1 if i < len(self.data) else 0
        self.pos += 1
        return bit
class Encoder:
    def __init__(self):
        self.low, self.high, self.pending = 0, FULL - 1, 0
        self.out = BitWriter()
    def _emit(self, bit):
        self.out.write(bit)
        if bit == 0:
            for _ in range(self.pending):
                self.out.write(1)
        else:
            for _ in range(self.pending):
                self.out.write(0)
        self.pending = 0
    def encode(self, lo, hi, total):
        assert 0 <= lo < hi <= total <= MAX_TOTAL, "bad frequencies from the model"
        span = self.high - self.low + 1
        self.high = self.low + span*hi // total - 1
        self.low = self.low + span*lo//total
        assert self.low <= self.high, "underflow"
        while True:
            if self.high < HALF:
                self._emit(0)
            elif self.low >= HALF:
                self._emit(1)
                self.low -= HALF
                self.high -= HALF
            elif self.low >= QUARTER and self.high < QUARTER*3:
                self.pending += 1
                self.low -= QUARTER
                self.high -= QUARTER
            else:
                break
            self.low *= 2
            self.high *=2
            self.high += 1
    def finish(self):
        self.pending += 1
        if self.low < QUARTER:
            self._emit(0)
        else:
            self._emit(1)
        return self.out.getvalue()
class Decoder:
    def __init__(self, data):
        self.low, self.high = 0, FULL - 1
        self.inp = BitReader(data)
        self.value = 0
        for _ in range(BITS):
            self.value = (self.value << 1) | self.inp.read()
    def target(self, total):
        return ((self.value - self.low + 1)*total - 1)//(self.high - self.low + 1)
    def advance(self, lo, hi, total):
        span = self.high - self.low + 1
        self.high = self.low + span*hi // total - 1
        self.low = self.low + span*lo//total
        while True:
            if self.high < HALF:
                pass
            elif self.low >= HALF:
                self.low -= HALF
                self.high -= HALF
                self.value -= HALF
            elif self.low >= QUARTER and self.high < 3 * QUARTER:
                self.low -= QUARTER
                self.high -= QUARTER
                self.value -= QUARTER
            else:
                break
            self.low = 2*self.low
            self.high = 2*self.high + 1
            self.value = 2*self.value + self.inp.read()
def compress_with(model, data):
    coder = Encoder()
    for symbol in data:
        freq = model.freqs()
        cumu = [0]
        for _ in range(256):
            cumu.append(cumu[-1] + freq[_])
        lo, hi = cumu[symbol], cumu[symbol + 1]
        coder.encode(lo, hi, cumu[-1])
        model.update(symbol)
    return coder.finish()
def decompress_with(model, n, payload):
    decode = Decoder(payload)
    out = bytearray()
    for _ in range(n):
        freq = model.freqs()
        cumu = [0]
        for _ in range(256):
            cumu.append(cumu[-1] + freq[_])
        t = decode.target(cumu[-1])
        symbol = bisect_right(cumu, t) - 1
        out.append(symbol)
        decode.advance(cumu[symbol], cumu[symbol + 1], cumu[-1])
        model.update(symbol)
    return bytes(out)
def quantise(p, total=MAX_TOTAL):
    n = len(p)
    result = np.ones(n, dtype=np.int64)
    for i in range(n):
        result[i] = 1 + int(p[i] * (total - n))
    left = total - np.sum(result)
    sorted_indices = np.argsort(p)[::-1]
    for i in range(left):
        result[sorted_indices[i]] += 1
    return result
class Blend:
    def __init__(self, max_k=6, d=2.0):
        self.max_k, self.d = max_k, d
        self.history = collections.deque(maxlen=max_k)
        self.context = defaultdict(Counter)
    def freqs(self):
        p = np.full(256, 1/256)
        for k in range(len(self.history)+1):
            context = () if k == 0 else tuple(list(self.history)[-k:])
            counter = self.context[context]
            total = sum(counter.values())
            if total > 0:
                dk = self.d * (1 + 0.5 * k) * len(counter)
                p *= dk / (total + dk)
                for sym, count in counter.items():
                    p[sym] += count / (total + dk)
        return quantise(p).tolist()
    def update(self, sym, learn=True):
        if learn:
            for k in range(len(self.history) + 1):
                context = () if k == 0 else tuple(list(self.history)[-k:])
                self.context[context][sym] += 1
                if sum(self.context[context].values()) > MAX_TOTAL:
                    for s in list(self.context[context]):
                        self.context[context][s] = self.context[context][s] // 2
                        if self.context[context][s] == 0:
                            del self.context[context][s]
        self.history.append(sym)
def compress(data: bytes) -> bytes:
    return len(data).to_bytes(4, "big") + compress_with(Blend(), data)
def decompress(blob: bytes) -> bytes:
    return decompress_with(Blend(), int.from_bytes(blob[:4], "big"), blob[4:])
if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] not in ("compress", "decompress"):
        sys.exit(__doc__)
    mode, src, dst = sys.argv[1:]
    with open(src, "rb") as f:
        data = f.read()
    result = compress(data) if mode == "compress" else decompress(data)
    with open(dst, "wb") as f:
        f.write(result)
