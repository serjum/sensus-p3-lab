# Offline tools

- `map_inventory/inventory.py`: list regular files in an existing local map directory, classify prefixes and optionally hash bytes. Linux only. Output includes paths and hashes; **keep it private**. Do not use on a live vehicle unit.
- `../lab/artifact_scan.py`: bounded static file/unencrypted ZIP prefix and header triage; refuses encrypted/unsafe ZIP entries. No extraction to disk, execution, decryption or installation. A SHA-256 is file identity, not authorization. Keep output private unless independently reviewed.
- `../lab/dns_summary.py`: offline counts from an existing TShark-format DNS CSV; does not capture packets or emit queried names. No stage attribution without measured offset. Input remains private.
- `../lab/lab.py` and `../lab/preview.py`: independent synthetic-only dashboard and loopback preview.
- `../lab/probe/`: membership-only standard name probe with mock tests; not a hardware emulator.

Run `make verify` on a desktop. No real data is needed.
