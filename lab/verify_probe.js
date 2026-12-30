/* Node VM: mocked objects only. This is not a NetFront emulator. */
"use strict";
const assert = require("node:assert/strict");
const vm = require("node:vm");
const cp = require("node:child_process");
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "sensus-p3-"));
try {
    const out = path.join(tmp, "pages");
    cp.execFileSync(process.env.PYTHON || "python3", ["-B", path.join(__dirname, "lab.py"), out]);
    const html = fs.readFileSync(path.join(out, "probe.html"), "ascii");
    const scripts = [...html.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi)];
    assert.equal(scripts.length, 1);
    assert.doesNotMatch(html, /<(?:script|img|iframe|link)\b[^>]*(?:src|href)\s*=/i);
    const script = scripts[0][1];
    const keys = ["js", "vehicle", "geo", "xhr", "ws"];
    function run(extra, expected) {
        const elems = Object.fromEntries(keys.map(k => [k, {innerHTML: "NOT CHECKED"}]));
        vm.runInNewContext(script, {document: {getElementById: k => elems[k]}, ...extra}, {timeout: 1000});
        assert.deepEqual(keys.map(k => elems[k].innerHTML), expected);
    }
    run({}, ["RUN", "UNAVAILABLE", "UNAVAILABLE", "UNAVAILABLE", "UNAVAILABLE"]);
    run({navigator: {}, window: {}}, ["RUN", "ABSENT", "ABSENT", "ABSENT", "ABSENT"]);
    run({navigator: {vehicle: {}}, window: {WebSocket: {}}}, ["RUN", "PRESENT", "ABSENT", "ABSENT", "PRESENT"]);
    run({navigator: Object.create({vehicle: {}})}, ["RUN", "PRESENT", "ABSENT", "UNAVAILABLE", "UNAVAILABLE"]);
    run({navigator: 1, window: null}, ["RUN", "UNKNOWN", "UNKNOWN", "UNAVAILABLE", "UNAVAILABLE"]);
    let reads = 0;
    const trap = () => { reads++; throw Error("Getter must not be invoked"); };
    run({navigator: Object.defineProperties({}, {vehicle: {get: trap}, geolocation: {get: trap}}),
         window: Object.defineProperties({}, {XMLHttpRequest: {get: trap}, WebSocket: {get: trap}})},
        ["RUN", "PRESENT", "PRESENT", "PRESENT", "PRESENT"]);
    assert.equal(reads, 0);
    vm.runInNewContext(script, {}, {timeout: 1000});
    assert.match(html, /id="js">NOT RUN/);
    for (const key of keys.slice(1)) assert.match(html, new RegExp('id="' + key + '">NOT CHECKED'));
    console.log("PASS: 7 mocked execution cases plus fallback/resource/property-getter checks.");
} finally {
    fs.rmSync(tmp, {recursive: true, force: true});
}
