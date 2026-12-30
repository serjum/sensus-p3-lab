import hashlib
import tempfile
import unittest
from pathlib import Path

from inventory import header_kind, inventory


class InventoryTests(unittest.TestCase):
    def test_header_is_only_heuristic(self):
        self.assertEqual(header_kind(b"MZx"), "MZ candidate")
        self.assertEqual(header_kind(b"\x7fELF"), "ELF candidate")
        self.assertEqual(header_kind(b"SQLite format 3\x00"), "SQLite candidate")
        self.assertEqual(header_kind(b"PK\x03\x04"), "ZIP candidate")
        self.assertEqual(header_kind(b"\x1f\x8b"), "gzip candidate")
        self.assertEqual(header_kind(b"<?xml test?>"), "XML candidate")
        self.assertEqual(header_kind(b"  {}"), "JSON candidate")
        self.assertEqual(header_kind(b"abc"), "unclassified")

    def test_inventory_sorted_and_relative(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "HDD2").mkdir()
            (root / "HDD2" / "b.dat").write_bytes(b"opaque")
            (root / "a.xml").write_bytes(b"<?xml ?>")
            result = inventory(root)
            self.assertEqual(result["file_count"], 2)
            self.assertEqual([r["path"] for r in result["files"]], ["HDD2/b.dat", "a.xml"])
            self.assertEqual(result["total_bytes"], 14)
            self.assertNotIn("sha256", result["files"][0])

    def test_full_hash_includes_prefix(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            data = b"A" * (2 * 1024 * 1024 + 600)
            (root / "one.dat").write_bytes(data)
            result = inventory(root, hashes=True)
            self.assertEqual(result["files"][0]["sha256"], hashlib.sha256(data).hexdigest())

    def test_symlinks_are_skipped(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "real.dat").write_bytes(b"x")
            (root / "link.dat").symlink_to(root / "real.dat")
            (root / "loop").symlink_to(root, target_is_directory=True)
            self.assertEqual(inventory(root)["file_count"], 1)
            with self.assertRaises(ValueError):
                inventory(root / "loop")

    def test_missing_directory_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                inventory(Path(tmp) / "missing")


if __name__ == "__main__":
    unittest.main()
