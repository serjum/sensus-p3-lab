import csv
import io
import json
from pathlib import Path
import tempfile
import unittest
import zipfile
import stat
import struct
import hashlib
import threading
from http.client import HTTPConnection
from http.server import HTTPServer

import lab
import artifact_scan as artifact
import dns_summary as dns
import preview


class StaticLabTests(unittest.TestCase):
    def test_default_source_and_fields(self):
        rendered = lab.dashboard(lab.DEMO)
        self.assertIn("SYNTHETIC - NOT VEHICLE DATA", rendered)
        self.assertIn("48.2 %", rendered)
        self.assertIn("5.8 L/100 km", rendered)
        self.assertIn("9.1 kWh/100 km", rendered)
        self.assertIn("11.0 g", rendered)
        self.assertNotIn("<script", rendered)

    def test_missing_and_stale_are_not_numeric(self):
        missing = lab.dashboard({"source": "synthetic", "age_s": 0, "values": {}})
        stale = lab.dashboard({**lab.DEMO, "age_s": 61})
        self.assertEqual(missing.count(">UNAVAILABLE<"), 4)
        self.assertEqual(stale.count(">STALE<"), 4)
        self.assertNotIn("48.2", stale)

    def test_zero_and_negative_net_electricity(self):
        result = lab.dashboard({"source": "synthetic", "age_s": 60,
                                "values": {"hv_soc_pct": 0, "trip_net_kwh_per_100km": -1.2}})
        self.assertIn("0.0 %", result)
        self.assertIn("-1.2 kWh/100 km", result)

    def test_reject_real_source_unknown_field_and_invalid_types(self):
        cases = [
            {**lab.DEMO, "source": "vehicle"}, {**lab.DEMO, "age_s": True},
            {**lab.DEMO, "age_s": -1}, {**lab.DEMO, "values": {"vin": "secret"}},
            {**lab.DEMO, "values": {"hv_soc_pct": True}},
            {**lab.DEMO, "values": {"hv_soc_pct": 101}},
            {**lab.DEMO, "values": {"hv_soc_pct": float("nan")}},
            {**lab.DEMO, "values": {"hv_soc_pct": "<script>"}},
            {**lab.DEMO, "extra": 1},
        ]
        for case in cases:
            with self.subTest(case=case), self.assertRaises(ValueError):
                lab.dashboard(case)

    def test_build_only_known_pages_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "pages"
            lab.build(root)
            self.assertEqual({p.name for p in root.iterdir()}, set(preview.NAMES))
            for p in root.iterdir():
                content = p.read_text("ascii")
                self.assertTrue(content.startswith("<!DOCTYPE HTML"))
                self.assertNotIn("<iframe", content)
                self.assertNotIn("src=", content)
                self.assertNotIn('href="http', content)
            with self.assertRaises(FileExistsError):
                lab.build(root)

    def test_preview_allowlist(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "pages"
            lab.build(root)
            (root / "secret.txt").write_text("synthetic private marker")
            server = HTTPServer(("127.0.0.1", 0), preview.handler_class(root))
            worker = threading.Thread(target=server.serve_forever, daemon=True)
            worker.start()
            try:
                for path, code in (("/", 200), ("/dashboard.html", 200), ("/secret.txt", 404),
                                   ("/../secret.txt", 404), ("/%2e%2e/secret.txt", 404),
                                   ("/probe.html?test=x", 404)):
                    client = HTTPConnection("127.0.0.1", server.server_port, timeout=2)
                    client.request("GET", path)
                    response = client.getresponse()
                    self.assertEqual(response.status, code)
                    self.assertNotIn(b"synthetic private marker", response.read())
                    client.close()
                client = HTTPConnection("127.0.0.1", server.server_port, timeout=2)
                client.request("POST", "/")
                self.assertEqual(client.getresponse().status, 501)
                client.close()
            finally:
                server.shutdown()
                server.server_close()
                worker.join(timeout=2)


class ArtifactTests(unittest.TestCase):
    def test_pe_header_fields_not_host_os(self):
        payload = bytearray(128 + 24 + 224)
        payload[:2] = b"MZ"
        struct.pack_into("<I", payload, 60, 128)
        payload[128:132] = b"PE\0\0"
        struct.pack_into("<HHIIIHH", payload, 132, 0x1c0, 1, 0, 0, 0, 224, 0)
        struct.pack_into("<H", payload, 152, 0x10b)
        struct.pack_into("<H", payload, 152 + 68, 9)
        self.assertEqual(artifact.native_header_hint(payload),
                         "PE32:machine=0x01c0:subsystem=9:Windows-CE-subsystem")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "private.zip"
            with zipfile.ZipFile(path, "w") as z:
                z.writestr("not-a-real-program", payload)
                z.writestr("truncated", b"MZ")
            report = artifact.scan(path)
            self.assertEqual(report["native_header_hints"], {
                "PE32:machine=0x01c0:subsystem=9:Windows-CE-subsystem": 1,
                "PE-header-unconfirmed": 1})
            self.assertNotIn("not-a-real-program", json.dumps(report))
        self.assertEqual(artifact.native_header_hint(payload[:200]), "PE-header-unconfirmed")
        struct.pack_into("<H", payload, 152 + 68, 2)
        self.assertEqual(artifact.native_header_hint(payload), "PE32:machine=0x01c0:subsystem=2")
        struct.pack_into("<I", payload, 60, 0xffffffff)
        self.assertEqual(artifact.native_header_hint(payload), "PE-header-unconfirmed")

    def test_elf_fields_no_os_inference(self):
        for width, endian, size, offset, fmt in ((1, 2, 52, 40, ">"), (2, 1, 64, 52, "<")):
            with self.subTest(width=width, endian=endian):
                payload = bytearray(size)
                payload[:8] = b"\x7fELF" + bytes((width, endian, 1, 15))
                struct.pack_into(fmt + "H", payload, 18, 40)
                struct.pack_into(fmt + "I", payload, 20, 1)
                struct.pack_into(fmt + "H", payload, offset, size)
                self.assertEqual(artifact.native_header_hint(payload),
                                 f"ELF{32 if width == 1 else 64}:{'little' if endian == 1 else 'big'}:machine=40:osabi=15")
                self.assertEqual(artifact.native_header_hint(payload[:-1]), "ELF-header-unconfirmed")
                payload[6] = 0
                self.assertEqual(artifact.native_header_hint(payload), "ELF-header-unconfirmed")
        self.assertIsNone(artifact.native_header_hint(b"plain text"))

    def test_single_file_hash_and_no_names(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "private-name.html"
            payload = b"<!DOCTYPE html><html></html>"
            path.write_bytes(payload)
            report = artifact.scan(path)
            self.assertEqual(report["sha256"], hashlib.sha256(payload).hexdigest())
            self.assertEqual(report["heuristic_types"], {"HTML-prefix": 1})
            self.assertNotIn("private-name", json.dumps(report))

    def test_zip_crc_and_unknown_suffix(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "app.zip"
            with zipfile.ZipFile(path, "w") as z:
                z.writestr("fake/index.html", "<html></html>")
                z.writestr("fake/metadata.json", "{}")
                z.writestr("fake/blob.bin", b"MZabc")
            report = artifact.scan(path)
            self.assertEqual(report["member_count"], 3)
            self.assertTrue(report["zip_crc_checked"])
            self.assertEqual(report["heuristic_types"], {
                "HTML-prefix": 1, "MZ-prefix": 1, "json-suffix-only": 1})
            self.assertNotIn("fake/", json.dumps(report))

    def test_reject_zip_unsafe_names(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "app.zip"
            for name in ("../x", "/x", "a/../b", "a\\b", "C:x"):
                with self.subTest(name=name):
                    with zipfile.ZipFile(path, "w") as z:
                        z.writestr(name, "x")
                    with self.assertRaises(ValueError):
                        artifact.scan(path)

    def test_reject_duplicate_casefold_symlink(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "app.zip"
            with zipfile.ZipFile(path, "w") as z:
                z.writestr("A", "x")
                z.writestr("a", "y")
            with self.assertRaises(ValueError):
                artifact.scan(path)
            with zipfile.ZipFile(path, "w") as z:
                i = zipfile.ZipInfo("link")
                i.create_system = 3
                i.external_attr = stat.S_IFLNK << 16
                z.writestr(i, "target")
            with self.assertRaises(ValueError):
                artifact.scan(path)

    def test_reject_bad_crc(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "app.zip"
            with zipfile.ZipFile(path, "w") as z:
                z.writestr("x", b"abcDEFG")
            path.write_bytes(path.read_bytes().replace(b"abcDEFG", b"abcDEFX"))
            with self.assertRaises(zipfile.BadZipFile):
                artifact.scan(path)

    def test_reject_high_ratio(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "app.zip"
            with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as z:
                z.writestr("x", b"x" * 100000)
            with self.assertRaises(ValueError):
                artifact.scan(path)


class DnsTests(unittest.TestCase):
    def sample(self):
        stream = io.StringIO()
        writer = csv.writer(stream)
        writer.writerow(dns.HEADER)
        writer.writerows([
            (0, "0", "Private.EXAMPLE.", ""),
            (10, "0", "Private.EXAMPLE.", ""),
            (63, "0", "private.example", ""),
            (64, "0", "catalog.example", ""),
            (65, "1", "catalog.example", "0"),
            (123, "0", "stream.example", ""),
            (124, "1", "stream.example", "3"),
            (120, "0", "boundary.example", ""),
            (125, "0", "multiple.example,other.example", ""),
            ("nan", "0", "invalid.example", ""),
        ])
        return stream.getvalue()

    def test_no_unmeasured_stage_or_names(self):
        result = dns.summarize(self.sample())
        self.assertEqual(set(result["groups"]), {"unaligned"})
        self.assertEqual(result["groups"]["unaligned"]["distinct_queried_names"], 4)
        self.assertNotIn("example", json.dumps(result).lower())

    def test_aligned_baseline_and_boundary(self):
        result = dns.summarize(self.sample(), 0)
        self.assertEqual(result["groups"]["apps"]["queried_names_not_seen_in_baseline"], 1)
        self.assertEqual(result["groups"]["tunein"]["response_codes"], {"3": 1})
        self.assertEqual(result["groups"]["boundary_or_outside"]["queries"], 2)
        self.assertEqual(result["counts"], {"usable_rows": 8, "unusable_name_rows": 1, "invalid_rows": 1})

    def test_offset_applies_to_first_packet(self):
        self.assertEqual(dns.stage_for(0, 65), "apps")
        self.assertEqual(dns.stage_for(118, 5), "tunein")
        self.assertEqual(dns.stage_for(119, 0), "boundary_or_outside")

    def test_bad_header_and_bad_offset(self):
        with self.assertRaises(ValueError):
            dns.summarize("other,fields\n")
        with self.assertRaises(ValueError):
            dns.summarize(self.sample(), float("nan"))

    def test_empty_capture_is_not_inferred(self):
        result = dns.summarize(",".join(dns.HEADER) + "\n", 0)
        self.assertEqual(result["groups"], {})


if __name__ == "__main__":
    unittest.main()
