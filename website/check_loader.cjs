const fs = require("node:fs");
const vm = require("node:vm");
const assert = require("node:assert/strict");
const source = fs.readFileSync("website/app.js", "utf8");
const body = source.slice(
  source.indexOf("  async function load() {"),
  source.indexOf("  function applyTheme(value) {"),
);
const nodes = new Map();
const get = (id) => {
  if (!nodes.has(id)) nodes.set(id, { hidden: false });
  return nodes.get(id);
};
let requests = 0,
  release,
  fail = true,
  renders = 0;
const payload = {
  schema: "flight-recorder-app-v1",
  cases: Array.from({ length: 384 }, (_, id) => ({ id: String(id) })),
  validation: { status: "passed" },
};
const context = vm.createContext({
  Map,
  Error,
  $: get,
  aggregates() {},
  render() {
    renders++;
  },
  fetch: async () => {
    requests++;
    await new Promise((resolve) => (release = resolve));
    return { ok: !fail, status: 503, json: async () => payload };
  },
});
vm.runInContext(
  "let pending=null,data,lookup;\n" + body + "\nglobalThis.load=load;",
  context,
);
(async () => {
  const first = context.load();
  const same = context.load();
  assert.equal(requests, 1);
  release();
  await Promise.all([first, same]);
  assert.equal(get("load-error").hidden, false);
  assert.equal(get("loaded").hidden, true);
  assert.equal(renders, 0);
  fail = false;
  const retry = context.load();
  assert.equal(requests, 2);
  release();
  await retry;
  assert.equal(get("load-error").hidden, true);
  assert.equal(get("loaded").hidden, false);
  assert.equal(renders, 1);
  console.log(
    "Authored loader fixture passed: one in-flight request, visible 503, fresh successful retry",
  );
})().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
