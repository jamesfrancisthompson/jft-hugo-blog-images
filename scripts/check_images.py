"""Check PNG signatures, chunk checksums and the end marker without decoding images."""

from pathlib import Path
from zlib import crc32


def check_png(path: Path) -> None:
    with path.open("rb") as stream:
        if stream.read(8) != b"\x89PNG\r\n\x1a\n":
            raise ValueError(f"{path}: invalid PNG signature")
        first = True
        while True:
            header = stream.read(8)
            kind = header[4:]
            if len(header) != 8 or (first and kind != b"IHDR"):
                raise ValueError(f"{path}: missing PNG header or end marker")
            first = False
            size = int.from_bytes(header[:4], "big")
            data = stream.read(size)
            if len(data) != size or stream.read(4) != crc32(kind + data).to_bytes(4, "big"):
                raise ValueError(f"{path}: corrupt {kind!r} chunk")
            if kind == b"IEND":
                if size or stream.read(1):
                    raise ValueError(f"{path}: invalid PNG ending")
                return


if __name__ == "__main__":
    images = sorted(Path(".").glob("*.png"))
    if not images:
        raise SystemExit("No PNG assets found")
    for image in images:
        check_png(image)
    print(f"Checked {len(images)} PNG files")
