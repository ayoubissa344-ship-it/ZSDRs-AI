// Runs the study page against a fake model with known mistakes.
const fs = require("fs");
const code = fs.readFileSync("experiments/consistency.html", "utf8").match(/<script>([\s\S]*)<\/script>/)[1];
const els = {};
global.document = { getElementById: (id) => (els[id] ||= { value: 0 }) };
let calls = 0;
const probe = `
global.fetch = async (_, o) => {
  const prompt = JSON.parse(o.body).messages[0].content, n = calls++;
  const lines = prompt.split("\\n").slice(2).map((line, k) => {
    const q = line.replace(/^\\d+\\) /, "");
    const i = items.findIndex((x) => x.q.en === q || x.q.ar === q);
    let a = items[i].gold;
    if (i === 0 && n >= 40) a = "0";   // wrong in Arabic only: detectable
    if (i === 1) a = "0";              // wrong every time: undetectable
    return (k + 1) + ") " + a;
  });
  return { ok: true, json: async () => ({ content: [{ text: lines.join("\\n") }] }) };
};
els.go.onclick().then(() => console.log(els.o.value));`;
eval(code + probe);
