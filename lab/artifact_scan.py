"""Bounded static app-artifact triage. Does not extract, execute, decrypt or install."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path, PurePosixPath
import stat
import struct
import zipfile

MAX_BYTES = 64 * 1024 * 1024
MAX_MEMBER = 16 * 1024 * 1024
MAX_FILES = 2048
PREFIX = 4096


def classify(prefix, name):
    suffix = PurePosixPath(name).suffix.lower()
    head = prefix.lstrip(b"\xef\xbb\xbf \t\r\n").lower()
    if prefix.startswith(b"MZ"):
        return "MZ-prefix"
    if prefix.startswith(b"\x7fELF"):
        return "ELF-prefix"
    if prefix.startswith(b"PK\x03\x04"):
        return "nested-ZIP-prefix"
    if prefix.startswith(b"\x1f\x8b"):
        return "gzip-prefix"
    if head.startswith((b"<!doctype html", b"<html")):
        return "HTML-prefix"
    if head.startswith(b"<?xml"):
        return "XML-prefix"
    if suffix in (".html", ".htm", ".js", ".css", ".qml", ".json", ".xml", ".manifest"):
        return suffix[1:] + "-suffix-only"
    return "unknown"


def native_header_hint(prefix):
    """Describe bounded header fields, not a verified executable or host OS."""
    if prefix.startswith(b"MZ"):
        if len(prefix) < 64:
            return "PE-header-unconfirmed"
        offset = int.from_bytes(prefix[60:64], "little")
        if offset < 64 or offset + 24 > len(prefix) or prefix[offset:offset + 4] != b"PE\0\0":
            return "PE-header-unconfirmed"
        machine, _, _, _, _, optional_size, _ = struct.unpack_from("<HHIIIHH", prefix, offset + 4)
        opt = offset + 24
        if optional_size < 70 or opt + optional_size > len(prefix):
            return "PE-header-unconfirmed"
        magic = int.from_bytes(prefix[opt:opt + 2], "little")
        if magic not in (0x10b, 0x20b):
            return "PE-header-unconfirmed"
        subsystem = int.from_bytes(prefix[opt + 68:opt + 70], "little")
        width = "PE32" if magic == 0x10b else "PE32+"
        return f"{width}:machine=0x{machine:04x}:subsystem={subsystem}" + (
            ":Windows-CE-subsystem" if subsystem == 9 else "")
    if prefix.startswith(b"\x7fELF"):
        if len(prefix) < 16 or prefix[4] not in (1, 2) or prefix[5] not in (1, 2) or prefix[6] != 1:
            return "ELF-header-unconfirmed"
        width, byteorder = prefix[4], "little" if prefix[5] == 1 else "big"
        size, ehsize_offset = (52, 40) if width == 1 else (64, 52)
        if (len(prefix) < size or int.from_bytes(prefix[20:24], byteorder) != 1
                or int.from_bytes(prefix[ehsize_offset:ehsize_offset + 2], byteorder) != size):
            return "ELF-header-unconfirmed"
        machine = int.from_bytes(prefix[18:20], byteorder)
        # Do not infer QNX/Linux from ELF magic or assign OSABI 15 a vendor name.
        return f"ELF{32 if width == 1 else 64}:{byteorder}:machine={machine}:osabi={prefix[7]}"
    return None


def safe_name(name):
    parts = name.rstrip("/").split("/")
    return bool(name and len(name) <= 512 and not any(ord(c) < 32 for c in name)
                and "\\" not in name and ":" not in name and all(p not in ("", ".", "..") for p in parts))


def scan(path):
    if not path.is_file() or path.is_symlink() or path.stat().st_size > MAX_BYTES:
        raise ValueError("Expected bounded regular file")
    with path.open("rb") as source:
        raw = source.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError("Input exceeds byte limit")
    result = {"bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest(),
              "container": "single-file", "member_count": None, "zip_crc_checked": False}
    counts = Counter()
    native = Counter()

    def record(data, name):
        prefix = data[:PREFIX]
        counts[classify(prefix, name)] += 1
        hint = native_header_hint(prefix)
        if hint is not None:
            native[hint] += 1
    if raw.startswith((b"PK\x03\x04", b"PK\x05\x06")):
        import io
        with zipfile.ZipFile(io.BytesIO(raw)) as archive:
            infos = archive.infolist()
            if len(infos) > MAX_FILES or sum(i.file_size for i in infos) > MAX_BYTES:
                raise ValueError("ZIP entry/size limit exceeded")
            seen = set()
            total = 0
            for info in infos:
                name = info.filename
                mode = (info.external_attr >> 16) & 0o170000
                key = name.rstrip("/").casefold()
                if (name != info.orig_filename or not safe_name(name) or key in seen or mode not in (0, stat.S_IFREG, stat.S_IFDIR)
                        or info.flag_bits & 1 or info.file_size > MAX_MEMBER
                        or info.compress_type not in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED)):
                    raise ValueError("Ambiguous, encrypted or unsupported ZIP entry")
                seen.add(key)
                if info.is_dir():
                    if info.file_size:
                        raise ValueError("Nonempty ZIP directory")
                    continue
                if info.file_size > max(4096, info.compress_size * 100):
                    raise ValueError("ZIP expansion ratio limit exceeded")
                with archive.open(info) as stream:
                    data = stream.read(info.file_size + 1)
                total += len(data)
                if len(data) != info.file_size or total > MAX_BYTES:
                    raise ValueError("ZIP expanded size mismatch")
                record(data, name)
            result.update(container="ZIP", member_count=sum(counts.values()), zip_crc_checked=bool(counts))
    else:
        record(raw, path.name)
    result["heuristic_types"] = dict(sorted(counts.items()))
    result["native_header_hints"] = dict(sorted(native.items()))
    result["limits"] = "Prefix/suffix and bounded header fields only. No complete executable, host OS, OEM signature, ABI compatibility, permission or installation verification."
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(scan(args.file), indent=2, sort_keys=True))
    except (ValueError, OSError, RuntimeError, NotImplementedError, zipfile.BadZipFile) as exc:
        parser.exit(1, f"Artifact rejected: {type(exc).__name__}\n")


if __name__ == "__main__":
    main()
