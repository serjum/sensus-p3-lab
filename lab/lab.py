"""Original HTML4-first static experiment. No vehicle/HA/OBD connector."""
import argparse
import html
import json
import math
from pathlib import Path

FIELDS = {
    "hv_soc_pct": ("HV state of charge", "%", 0, 100),
    "trip_fuel_l_per_100km": ("Trip fuel", "L/100 km", 0, 100),
    "trip_net_kwh_per_100km": ("Trip net electricity", "kWh/100 km", -100, 100),
    "dpf_soot_g": ("DPF soot estimate", "g", 0, 200),
}
# Bounds are synthetic input sanity limits, NOT vehicle/service thresholds.
MAX_AGE = 60
DEMO = {"source": "synthetic", "age_s": 5, "values": {
    "hv_soc_pct": 48.2, "trip_fuel_l_per_100km": 5.8,
    "trip_net_kwh_per_100km": 9.1, "dpf_soot_g": 11.0}}
CSS = """body {background:#18222b;color:#f1f5f8;font-family:Arial,sans-serif;margin:18px;font-size:18px}
h1 {font-size:25px;margin:0 0 12px} p {margin:8px 0} a {color:#9ad9fd}
table {border-collapse:collapse;width:100%;max-width:720px} th,td {text-align:left;padding:9px;border-bottom:1px solid #647888}
th {color:#b8d2e3} .notice {background:#3a4b59;padding:10px;color:#fff} .value {font-size:23px;font-weight:bold}
"""


def validate(snapshot):
    if not isinstance(snapshot, dict) or set(snapshot) != {"source", "age_s", "values"}:
        raise ValueError("Invalid snapshot schema")
    if snapshot["source"] != "synthetic":
        raise ValueError("Only fabricated synthetic inputs are accepted by this lab")
    age = snapshot["age_s"]
    values = snapshot["values"]
    if type(age) is not int or not 0 <= age <= 86400 or not isinstance(values, dict):
        raise ValueError("Invalid simulated age or values")
    if not set(values) <= set(FIELDS):
        raise ValueError("Unsupported field")
    for key, value in values.items():
        if value is None:
            continue
        _, _, low, high = FIELDS[key]
        if type(value) not in (int, float) or not low <= value <= high or not math.isfinite(value):
            raise ValueError("Invalid synthetic value")
    return age, values


def page(title, body):
    return ('<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01 Strict//EN" '
            '"http://www.w3.org/TR/html4/strict.dtd">\n<html lang="en"><head>'
            '<meta http-equiv="Content-Type" content="text/html; charset=US-ASCII">'
            '<title>' + html.escape(title) + '</title><style type="text/css">' + CSS +
            '</style></head><body><h1>' + html.escape(title) + '</h1>' + body + '</body></html>\n')


def dashboard(snapshot):
    age, values = validate(snapshot)
    stale = age > MAX_AGE
    rows = []
    for key, (label, unit, _, _) in FIELDS.items():
        value = values.get(key)
        display = "STALE" if stale else "UNAVAILABLE" if value is None else f"{value:.1f} {unit}"
        rows.append(f'<tr><th scope="row">{label}</th><td class="value">{html.escape(display)}</td></tr>')
    return page("D6 lab dashboard", '<p class="notice">SYNTHETIC - NOT VEHICLE DATA. '
                'Static snapshot; simulated age at creation: ' + str(age) + ' s.</p>'
                '<table><tbody>' + ''.join(rows) + '</tbody></table>'
                '<p><a href="index.html">Back to lab</a></p>')


PROBE = """(function () {
    if (typeof document == 'undefined' || !document.getElementById) { return; }
    function show(id, result) {
        var node = document.getElementById(id);
        if (node) { node.innerHTML = result; }
    }
    function present(obj, name) {
        if (obj === null || typeof obj == 'undefined') { return 'UNAVAILABLE'; }
        try { return name in obj ? 'PRESENT' : 'ABSENT'; }
        catch (err) { return 'UNKNOWN'; }
    }
    show('js', 'RUN');
    var n = typeof navigator == 'undefined' ? null : navigator;
    var w = typeof window == 'undefined' ? null : window;
    show('vehicle', present(n, 'vehicle'));
    show('geo', present(n, 'geolocation'));
    show('xhr', present(w, 'XMLHttpRequest'));
    show('ws', present(w, 'WebSocket'));
}());"""


def compatibility():
    rows = ''.join(f'<tr><th scope="row">{label}</th><td id="{ident}">NOT CHECKED</td></tr>'
                   for ident, label in (("vehicle", "navigator.vehicle"), ("geo", "navigator.geolocation"),
                                        ("xhr", "XMLHttpRequest"), ("ws", "WebSocket")))
    return page("Browser capability check", '<p class="notice">Property presence only. '
                'No API calls, permission prompts, coordinates, identifiers or telemetry.</p>'
                '<table><tbody><tr><th scope="row">JavaScript</th><td id="js">NOT RUN</td></tr>' + rows +
                '</tbody></table><p><a href="index.html">Back to lab</a></p>'
                '<script type="text/javascript">\n' + PROBE + '\n</script>')


def build(output, snapshot=DEMO):
    pages = {"index.html": page("Sensus P3 lab", '<p class="notice">Desktop-only prototype. '
             'Not an OEM app or installer.</p><p><a href="dashboard.html">Synthetic D6 dashboard</a></p>'
             '<p><a href="missing.html">Unavailable data case</a></p>'
             '<p><a href="stale.html">Stale data case</a></p>'
             '<p><a href="probe.html">Browser capability check</a></p>'),
             "dashboard.html": dashboard(snapshot),
             "missing.html": dashboard({"source": "synthetic", "age_s": 0, "values": {}}),
             "stale.html": dashboard({**DEMO, "age_s": MAX_AGE + 1}),
             "probe.html": compatibility()}
    # Refuse to overwrite an existing directory (including symlink).
    output.mkdir(mode=0o700)
    for name, content in pages.items():
        (output / name).write_text(content, encoding="ascii")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new output directory")
    parser.add_argument("--synthetic-json", type=Path, help="optional fabricated input only")
    args = parser.parse_args()
    try:
        snapshot = DEMO
        if args.synthetic_json:
            with args.synthetic_json.open("rb") as f:
                raw = f.read(4097)
            if len(raw) > 4096:
                raise ValueError("Synthetic snapshot too large")
            snapshot = json.loads(raw)
        build(args.output, snapshot)
    except (ValueError, OSError, OverflowError) as exc:
        parser.exit(1, f"Build rejected: {type(exc).__name__}\n")


if __name__ == "__main__":
    main()
