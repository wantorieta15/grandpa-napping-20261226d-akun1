"""One Image: Grandpa Napping Through His Own Birthday Surprise.

Concept: a single square illustration captures the exact comic beat of a
birthday surprise failing in the sweetest possible way. Grandpa is sound
asleep in his armchair, snoring through the moment, wearing a crooked party
hat and covered with a blanket, slippers on his feet, while his family is
frozen mid-surprise around him with a birthday cake and balloons. The humour
comes from the contrast between their wide-eyed, held-breath anticipation
and his complete, peaceful oblivion -- the surprise party is ready, the
guest of honour is dreaming through it.

This program is the deterministic delivery step for that image. It reads
the bundled ``entry.jpg`` next to this file, validates that it is a
well-formed JPEG of exactly 1024x1024 pixels within the allowed size
range, and writes the identical bytes to ``entry.png`` in the output
directory named by ``MAKEFUN_OUTPUT_DIR`` (default ``/output``). No
re-encoding is performed, so every run produces byte-for-byte the same
output.
"""

import os
import struct
import sys

EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MIN_SIZE = 1
MAX_SIZE = 1048576
JPEG_HEADER = b"\xff\xd8"
JPEG_TRAILER = b"\xff\xd9"
SOF_MARKERS = {0xC0, 0xC2}  # SOF0 (baseline) and SOF2 (progressive)


def jpeg_dimensions(data):
    """Return (width, height) parsed from a JPEG SOF0/SOF2 marker.

    Walks the marker segments after the SOI header using only ``struct``
    for the big-endian length and dimension fields. Raises ValueError if
    no start-of-frame segment is found or the structure is malformed.
    """
    offset = 2  # skip the SOI marker (FFD8), already validated
    length = len(data)
    while offset < length:
        # Each segment starts with 0xFF followed by a marker byte; padding
        # 0xFF bytes may appear before the actual marker.
        if data[offset] != 0xFF:
            raise ValueError(f"expected marker at offset {offset}")
        while offset < length and data[offset] == 0xFF:
            offset += 1
        if offset >= length:
            break
        marker = data[offset]
        offset += 1
        # Standalone markers carry no length field: SOI, EOI, RSTn, TEM.
        if marker == 0xD8 or marker == 0xD9 or marker == 0x01 or 0xD0 <= marker <= 0xD7:
            continue
        if offset + 2 > length:
            raise ValueError("truncated segment length")
        (segment_length,) = struct.unpack_from(">H", data, offset)
        if segment_length < 2 or offset + segment_length > length:
            raise ValueError("invalid segment length")
        if marker in SOF_MARKERS:
            # SOF payload: precision (1), height (2), width (2), ...
            if segment_length < 7:
                raise ValueError("truncated start-of-frame segment")
            height, width = struct.unpack_from(">HH", data, offset + 3)
            return width, height
        if marker == 0xDA:  # start of scan: no SOF seen before image data
            break
        offset += segment_length
    raise ValueError("no SOF0/SOF2 marker found")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(here, "entry.jpg")
    with open(source_path, "rb") as handle:
        data = handle.read()

    if not MIN_SIZE <= len(data) <= MAX_SIZE:
        raise ValueError(
            f"entry.jpg size {len(data)} outside {MIN_SIZE}..{MAX_SIZE} bytes"
        )
    if len(data) < 1024:
        print(
            f"error: entry.jpg suspiciously small ({len(data)} bytes < 1024)",
            file=sys.stderr,
        )
        return 1
    if not data.startswith(JPEG_HEADER):
        raise ValueError("entry.jpg missing JPEG header FFD8")
    if not data.endswith(JPEG_TRAILER):
        raise ValueError("entry.jpg missing JPEG trailer FFD9")

    width, height = jpeg_dimensions(data)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"entry.jpg dimensions {width}x{height}, "
            f"expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.png")
    with open(output_path, "wb") as handle:
        handle.write(data)
    os.chmod(output_path, 0o644)
    print(f"wrote {output_path} ({len(data)} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
