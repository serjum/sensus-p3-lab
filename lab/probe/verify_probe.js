/* Offline Node.js VM tests. No browser, network, OBD, or vehicle I/O. */
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const assert = require("node:assert/strict");

const html = fs.readFileSync(path.join(__dirname, "capability_probe.html"), "utf8");
const scripts = [...html.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi)];
assert.equal(scripts.length, 1);
assert.doesNotMatch(html, /<(?:script|img|iframe|link)\b[^>]*(?:src|href)\s*=/i);
const probe = scripts[0][1];

function execute(nav, expected, omitNavigator = false) {
  const items = {
    js: {innerHTML: "NOT RUN"},
    vehicle: {innerHTML: "NOT CHECKED"},
    geo: {innerHTML: "NOT CHECKED"}
  };
  const context = {document: {getElementById: id => items[id]}};
  if (!omitNavigator) context.navigator = nav;
  vm.runInNewContext(probe, context, {timeout: 1000});
  assert.deepEqual(Object.values(items).map(item => item.innerHTML), expected);
}

execute({}, ["RUN", "ABSENT", "ABSENT"]);
execute({vehicle: {}, geolocation: {}}, ["RUN", "PRESENT", "PRESENT"]);
execute(Object.create({vehicle: {}}), ["RUN", "PRESENT", "ABSENT"]);
execute(null, ["RUN", "UNAVAILABLE", "UNAVAILABLE"]);
execute(undefined, ["RUN", "UNAVAILABLE", "UNAVAILABLE"], true);
execute(3, ["RUN", "UNKNOWN", "UNKNOWN"]);

let invoked = 0;
const guarded = Object.defineProperties({}, {
  vehicle: {get() { invoked++; throw Error("must not access vehicle"); }},
  geolocation: {get() { invoked++; throw Error("must not access geolocation"); }}
});
execute(guarded, ["RUN", "PRESENT", "PRESENT"]);
assert.equal(invoked, 0, "membership must not invoke API getters");

vm.runInNewContext(probe, {}, {timeout: 1000}); // no DOM: safe return
assert.match(html, /id="js">NOT RUN/);
assert.match(html, /id="vehicle">NOT CHECKED/);
assert.match(html, /id="geo">NOT CHECKED/);
console.log("PASS: 8 offline execution cases; static fallback and no external resource references");
