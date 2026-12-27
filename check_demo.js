// Optional cross-check for the bundled HTML solver. Run from the project root.
const fs = require("node:fs");
const vm = require("node:vm");
const assert = require("node:assert/strict");
const {execFileSync} = require("node:child_process");
const html = fs.readFileSync("ShiftFair.html", "utf8");
const source = html.split("<script>")[1].split("</script>")[0];
const fields = {};
for (const [,id] of html.matchAll(/ id="([^"]+)"/g)) {
  fields[id] = {value:"",style:{},classList:{add() {}}};
}
fields.preset.value="8";
fields.cap.value="5";
fields.policy.value="flow";
const context = {document:{getElementById:id=>fields[id]}};
vm.runInNewContext(source,context,{timeout:3000});
assert.equal(fields.filled.textContent, "38 / 38");
fields.preset.value = "7";
fields.preset.onchange();
assert.equal(fields.gaps.textContent, 3);
assert.match(fields.rows.innerHTML,/2 open/);
fields.cap.value = "0";
fields.cap.oninput();
assert.equal(fields.csv.disabled,true);
fields.reset.onclick();
assert.equal(fields.csv.disabled,false);
fields.test.onclick();
assert.equal(fields.checks.textContent.match(/PASS/g).length,5);

const cases=[];
for (const n of [2,7,8,16]){
  for(let cap=1;cap<=7;cap++) cases.push(context.fixture(n,cap));
}
cases.push(...JSON.parse(fs.readFileSync("evidence/mtr/run/inputs.json","utf8")));
const expected=JSON.parse(execFileSync(process.argv[2]||"python",["-c",[
  "import json, sys",
  "from planner import greedy, optimise, check_input",
  "from audit import inspect",
  "print(json.dumps([inspect(check_input(c), fn(c)) for c in json.load(sys.stdin) for fn in (greedy,optimise)]))"
].join("\n")],{input:JSON.stringify(cases),encoding:"utf8",maxBuffer:5*1024*1024}));
let count=0;
for(const data of cases){
  for(const policy of ["greedy","flow"]){
    const result=JSON.parse(JSON.stringify(context.solve(data,policy)));
    assert.deepEqual(result,expected[count++]);
  }
}
console.log("Node",process.version,"|",count,"HTML solver reports match Python including every shift and load.");
console.log("28 preset/cap combinations + 60 seeded weeks, both policies. Five built-in checks passed.");
console.log("Simulated controls checked for the full week, shortage, invalid cap and reset. No browser rendering in this check.");
