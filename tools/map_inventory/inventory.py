"""Read-only inventory of an original, already downloaded map package."""
import argparse
import hashlib
import json
import os
import stat
import sys
from pathlib import Path


def header_kind(prefix):
    # Heuristics only: a recognizable prefix is not proof of validity/execution.
    if prefix.startswith(b"MZ"):
        return "MZ candidate"
    if prefix.startswith(b"\x7fELF"):
        return "ELF candidate"
    if prefix.startswith(b"PK\x03\x04"):
        return "ZIP candidate"
    if prefix.startswith(b"SQLite format 3\x00"):
        return "SQLite candidate"
    if prefix.startswith(b"\x1f\x8b"):
        return "gzip candidate"
    trimmed = prefix.lstrip(b"\xef\xbb\xbf \t\r\n")
    if trimmed.startswith(b"<?xml"):
        return "XML candidate"
    if trimmed.startswith((b"{", b"[")):
        return "JSON candidate"
    return "unclassified"


def inventory(root, hashes=False):
    root = Path(root)
    if not root.is_dir() or root.is_symlink():
        raise ValueError("Supply an original package directory, not a symlink.")
    records = []

    def fail(error):
        raise error

    for base, dirs, names in os.walk(root, followlinks=False, onerror=fail):
        dirs[:] = sorted(d for d in dirs if not (Path(base) / d).is_symlink())
        for name in sorted(names):
            path = Path(base) / name
            info = path.lstat()
            if not stat.S_ISREG(info.st_mode):
                continue
            # O_NOFOLLOW prevents substituting a symlink on Linux.
            with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), "rb") as f:
                opened = os.fstat(f.fileno())
                if not stat.S_ISREG(opened.st_mode):
                    raise ValueError("A package file changed while being inspected.")
                prefix = f.read(512)
                record = {
                    "path": path.relative_to(root).as_posix(),
                    "bytes": opened.st_size,
                    "suffix": path.suffix.lower(),
                    "header_kind": header_kind(prefix),
                }
                if hashes:
                    digest = hashlib.sha256(prefix)
                    for chunk in iter(lambda: f.read(1024 * 1024), b""):
                        digest.update(chunk)
                    record["sha256"] = digest.hexdigest()
                after = os.fstat(f.fileno())
                if (opened.st_size, opened.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
                    raise ValueError("A package file changed while being inspected.")
                records.append(record)
    records.sort(key=lambda record: record["path"])
    return {
        "format": "sensus-map-inventory-v1",
        "file_count": len(records),
        "total_bytes": sum(r["bytes"] for r in records),
        "sha256_included": hashes,
        "files": records,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", help="Original map package folder on the PC")
    parser.add_argument("--sha256", action="store_true", help="Read and hash complete files (may take minutes)")
    args = parser.parse_args()
    try:
        result = inventory(args.directory, args.sha256)
    except (OSError, ValueError) as error:
        print(f"Inventory failed: {error}", file=sys.stderr)
        return 1
    json.dump(result, sys.stdout, ensure_ascii=True, indent=2)
    print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
