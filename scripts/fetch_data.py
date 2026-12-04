"""Download checksum-pinned photographs and remove metadata from display copies."""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import urllib.request
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SOURCES = ROOT / "examples" / "photographs"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archives", type=Path, help="Local files named as manifest filenames")
    parser.add_argument("--out", default=SOURCES, type=Path)
    args = parser.parse_args()
    manifest = json.loads((SOURCES / "manifest.json").read_text(encoding="utf-8"))
    args.out.mkdir(exist_ok=True, parents=True)
    for record in manifest["inputs"]:
        filename = record["filename"]
        if args.archives:
            content = (args.archives / filename).read_bytes()
        else:
            request = urllib.request.Request(
                record["download"],
                headers={"User-Agent": "BuildCoach open-data example; github.com/Harry0052/buildcoach"},
            )
            with urllib.request.urlopen(request, timeout=30) as response:
                content = response.read(2_000_001)
        if len(content) > 2_000_000 or hashlib.sha256(content).hexdigest() != record["original_sha256"]:
            raise ValueError(f"Source file failed checksum/size validation: {filename}")
        with Image.open(io.BytesIO(content)) as source:
            cropped = source.crop(record["crop"]).convert("RGB")
            cropped.thumbnail((800, 800), Image.Resampling.LANCZOS)
            clean = Image.frombytes("RGB", cropped.size, cropped.tobytes())
            if filename.endswith(".jpg"):
                clean.save(args.out / filename, quality=88)
            else:
                clean.save(args.out / filename)


if __name__ == "__main__":
    main()
