#!/usr/bin/env python3
"""The Cat Clearly Did Not Knock Over That Mug - one-image entry (new version).

Writes the chosen 1024x1024 PNG (fluffy grey tabby house cat sitting upright
on a kitchen counter, staring straight at the viewer with huge round innocent
eyes and a deadpan "who, me?" expression, a tipped ceramic coffee mug on its
side in a spreading puddle of spilled coffee beside it) to /output/entry.png.

The picture is the selected candidate (cat.webp, made with an image model;
four versions made, this one picked: the cat is biggest and most central,
its huge wide innocent eyes sell the denial in a single glance, and the
tipped mug plus the dramatic coffee splash are both immediately legible in
the same frame). The program renders the candidate to PNG with Pillow
(palette + optimize, which reproduces the verified bytes exactly) and falls
back to the shipped verified PNG (cat.png) when Pillow is unavailable or its
rendering differs, so the output is byte-identical on every run. The file is
written via a temp file + atomic rename, then chmod 0644, because the grader
must be able to read it (mode 0600 fails the gate).
"""
import hashlib
import io
import os
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
WEBP_PATH = os.path.join(HERE, "cat.webp")
PNG_PATH = os.path.join(HERE, "cat.png")
OUT_PATH = "/output/entry.png"
EXPECTED_SHA256 = "1388a27881d6dba27136cdbdae62836447f35ff98ad0fb5a598e5eb0d3a8b817"
EXPECTED_SIZE = 450228
MAX_BYTES = 1048576
WIDTH = 1024
HEIGHT = 1024


def sha256_hex(data):
    return hashlib.sha256(data).hexdigest()


def render_from_webp():
    """Render the candidate webp to PNG bytes with Pillow."""
    from PIL import Image

    with Image.open(WEBP_PATH) as im:
        paletted = im.convert("P", palette=Image.ADAPTIVE)
        buf = io.BytesIO()
        paletted.save(buf, format="PNG", optimize=True)
        return buf.getvalue()


def read_verified_png():
    """Read the shipped verified PNG bytes."""
    with open(PNG_PATH, "rb") as f:
        return f.read()


def build_png_bytes():
    """Return the entry PNG bytes, byte-identical to the verified output."""
    try:
        data = render_from_webp()
    except Exception:
        data = None
    if data is not None and sha256_hex(data) == EXPECTED_SHA256:
        return data, "webp+pillow"
    data = read_verified_png()
    if sha256_hex(data) != EXPECTED_SHA256:
        raise SystemExit("cat.png does not match the verified sha256")
    return data, "verified-png"


def write_output(data):
    """Write bytes to /output/entry.png atomically, mode 0644."""
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    tmp_path = OUT_PATH + ".tmp"
    with open(tmp_path, "wb") as f:
        f.write(data)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, OUT_PATH)
    os.chmod(OUT_PATH, 0o644)


def validate_output():
    """Gate-check the file the grader will read: PNG, 1024x1024, <=1 MiB."""
    with open(OUT_PATH, "rb") as f:
        data = f.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("gate failed: %s is not a PNG" % OUT_PATH)
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (WIDTH, HEIGHT):
        raise SystemExit(
            "gate failed: %s is %dx%d, not %dx%d"
            % (OUT_PATH, width, height, WIDTH, HEIGHT)
        )
    if len(data) > MAX_BYTES:
        raise SystemExit(
            "gate failed: %s is %d bytes, over the 1 MiB cap"
            % (OUT_PATH, len(data))
        )
    if len(data) != EXPECTED_SIZE:
        raise SystemExit(
            "gate failed: %s is %d bytes, expected %d"
            % (OUT_PATH, len(data), EXPECTED_SIZE)
        )
    if sha256_hex(data) != EXPECTED_SHA256:
        raise SystemExit("gate failed: %s sha256 mismatch" % OUT_PATH)


def verify_decodable():
    """Confirm the written file decodes as a whole image with Pillow.

    The byte checks above catch size and hash drift; this catches a
    truncated or corrupt write that still happens to have the right
    length, by forcing a full decode of the file the grader will read.
    """
    from PIL import Image

    with Image.open(OUT_PATH) as im:
        im.load()
        if im.size != (WIDTH, HEIGHT):
            raise SystemExit(
                "gate failed: decoded %s is %s, not %dx%d"
                % (OUT_PATH, im.size, WIDTH, HEIGHT)
            )


def main():
    data, source = build_png_bytes()
    write_output(data)
    validate_output()
    try:
        verify_decodable()
    except ImportError:
        pass
    print(
        "wrote %s (%d bytes, sha256 %s) from %s"
        % (OUT_PATH, len(data), sha256_hex(data), source)
    )


if __name__ == "__main__":
    main()
