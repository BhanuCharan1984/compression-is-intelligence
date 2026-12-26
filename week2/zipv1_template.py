"""zip v1: my compressor.

Copy this file to my_work/zipv1.py and fill it in. Everything must live in this ONE file.
Allowed imports: the Python standard library (except its compressors: zlib, gzip, bz2, lzma, zipfile, ...) and numpy.

    python zipv1.py compress   input.txt  output.cii
    python zipv1.py decompress output.cii  back.txt
"""
import sys

# TODO: paste your BitWriter, BitReader, Encoder, Decoder, compress_with, decompress_with, quantise and model here


def compress(data: bytes) -> bytes:
    # TODO: the decoder needs to know how many bytes to decode, so store len(data) first
    #       (len(data).to_bytes(4, "big") is fine. Can you do it in fewer bytes?)
    raise NotImplementedError


def decompress(blob: bytes) -> bytes:
    # TODO: read the length back, then decode with a FRESH model
    raise NotImplementedError


if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] not in ("compress", "decompress"):
        sys.exit(__doc__)
    mode, src, dst = sys.argv[1:]
    with open(src, "rb") as f:
        data = f.read()
    result = compress(data) if mode == "compress" else decompress(data)
    with open(dst, "wb") as f:
        f.write(result)
