"""Image entry: a cat serving as an alarm clock.

The artwork already sits next to this script as ``entry.jpg``. This
module's job is purely custodial: confirm the file really is a
complete JPEG (sensible size, correct start and end markers), copy
it to the output location the submission expects, and report how
many bytes were delivered.
"""

import shutil
from pathlib import Path

SOURCE_PATH = Path(__file__).resolve().parent / "entry.jpg"
OUTPUT_PATH = Path("/output/entry.png")

MIN_SIZE_BYTES = 10_000
JPEG_START_MARKER = b"\xff\xd8"  # Start Of Image
JPEG_END_MARKER = b"\xff\xd9"  # End Of Image


def read_and_validate_jpeg(source: Path) -> bytes:
    """Read ``source`` and verify it holds a complete JPEG image.

    Checks, in order: the file exists, it is larger than 10,000
    bytes (a real photo, not a stub or error page), it opens with
    the JPEG start marker, and it closes with the end marker, which
    together rule out truncated downloads.

    Returns the raw bytes. Raises ``FileNotFoundError`` for a missing
    file and ``ValueError`` for any failed integrity check.
    """
    if not source.is_file():
        raise FileNotFoundError(f"source image not found: {source}")
    data = source.read_bytes()
    if len(data) <= MIN_SIZE_BYTES:
        raise ValueError(
            f"image is only {len(data)} bytes; expected more than {MIN_SIZE_BYTES}"
        )
    if not data.startswith(JPEG_START_MARKER):
        raise ValueError("image does not start with the JPEG FFD8 marker")
    if not data.endswith(JPEG_END_MARKER):
        raise ValueError("image does not end with the JPEG FFD9 marker; truncated?")
    return data


def copy_to_output(source: Path, destination: Path = OUTPUT_PATH) -> int:
    """Copy the validated image to ``destination``; return its byte count."""
    data = read_and_validate_jpeg(source)
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)
    if destination.stat().st_size != len(data):
        raise OSError("copied file size does not match the validated source")
    return len(data)


def main() -> None:
    """Validate the cat alarm-clock image, copy it out, and report size."""
    byte_count = copy_to_output(SOURCE_PATH)
    print(f"Copied {byte_count} bytes to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
