"""Import the exact evidence package. Standard library only, no training or CI."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parent
MANIFEST = ROOT / "research_evidence" / "archive_manifest.json"


def verify_bytes(name, data, expected):
    if len(data) != expected["bytes"] or hashlib.sha256(data).hexdigest() != expected["sha256"]:
        raise ValueError(f"Size or SHA256 mismatch: {name}")
    if name.endswith(".zip"):
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            if archive.testzip() is not None:
                raise ValueError(f"CRC mismatch: {name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", nargs="?", type=Path, help="github_evidence_upload.zip; omit to verify imported files")
    args = parser.parse_args()
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    destinations = {}
    for name in manifest:
        dest = (ROOT / name).resolve()
        if not dest.is_relative_to((ROOT / "research_evidence").resolve()):
            raise ValueError(f"Invalid evidence path: {name}")
        destinations[name] = dest
    if args.package:
        with zipfile.ZipFile(args.package) as z:
            names = z.namelist()
            if len(names) != len(manifest) or set(names) != set(manifest):
                raise ValueError("Package contents differ from manifest")
            # Validate every input and check all conflicts before writing any file.
            for name, expected in manifest.items():
                data = z.read(name)
                verify_bytes(name, data, expected)
                dest = destinations[name]
                if dest.exists() and dest.read_bytes() != data:
                    raise FileExistsError(f"Conflicting existing file: {dest}")
            for name, dest in destinations.items():
                if not dest.exists():
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    with dest.open("xb") as f:
                        f.write(z.read(name))
    for name, expected in manifest.items():
        dest = destinations[name]
        if not dest.is_file():
            raise FileNotFoundError(f"Missing evidence: {dest}")
        verify_bytes(name, dest.read_bytes(), expected)
        print(f"OK {name}")
    print(f"Verified {len(manifest)} evidence files. No training or CI performed.")


if __name__ == "__main__":
    main()
