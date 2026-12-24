import os
import shutil
from pathlib import Path

SOURCE_IMAGE = Path(__file__).resolve().parent / "guilty-dog.png"
MAX_BYTES = 8 * 1024 * 1024


def validate_source() -> None:
    assert SOURCE_IMAGE.is_file()
    size = SOURCE_IMAGE.stat().st_size
    assert 0 < size <= MAX_BYTES
    with SOURCE_IMAGE.open("rb") as handle:
        assert handle.read(8) == b"\x89PNG\r\n\x1a\n"


def write_entry() -> Path:
    validate_source()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.png"
    shutil.copyfile(SOURCE_IMAGE, output_file)
    assert output_file.stat().st_size == SOURCE_IMAGE.stat().st_size
    return output_file


def main() -> None:
    output_file = write_entry()
    print(output_file.name)


if __name__ == "__main__":
    main()
