"""Cutest kitten picture showdown — make.fun entry.

Writes the bundled kitten photograph (kitten.png, an orange tabby kitten
in a woven basket) to /output/entry.png, byte for byte. The image is
896x896 PNG, 985,589 bytes — inside the gate of at most 1 MiB and
1024x1024 pixels.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "kitten.png")
MAX_BYTES = 1_048_576


def main() -> None:
    size = os.path.getsize(SOURCE)
    assert 0 < size <= MAX_BYTES, f"kitten.png is {size} bytes, over the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, path)
    print(f"wrote {path} ({size} bytes)")

    # Read-back verification: entry.png must be byte-identical to the
    # bundled kitten.png and still inside the size gate.
    with open(SOURCE, "rb") as fh:
        src_bytes = fh.read()
    with open(path, "rb") as fh:
        out_bytes = fh.read()
    assert out_bytes == src_bytes, "entry.png differs from kitten.png"
    assert len(out_bytes) <= MAX_BYTES, "written entry over the size gate"
    print("verified: entry.png matches kitten.png exactly")


if __name__ == "__main__":
    main()
