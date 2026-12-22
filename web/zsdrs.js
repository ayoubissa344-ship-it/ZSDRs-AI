// Same features and inference as zsdrs/text.py and zsdrs/ensemble.py.
const DIM = 2048;
export function tokens(text) {
  const map = "٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹";
  const t = text.toLowerCase()
    .replace(/[٠-٩۰-۹]/g, (d) => String(map.indexOf(d) % 10))
    .replace(/٫/g, ".")
    .normalize("NFD")
    .replace(/[\u0300-\u036f\u064b-\u065f\u0670\u0640]/g, "")
    .replace(/ى/g, "ي").replace(/ة/g, "ه");
  return t.match(/[\p{L}\p{N}]+/gu) || [];
}
function fnv1a(value) {
  let h = 2166136261;
  for (const byte of new TextEncoder().encode(value)) h = Math.imul(h ^ byte, 16777619) >>> 0;
  return h;
}
export function features(text) {
  const words = tokens(text);
  const names = words.map((w) => "w:" + w);
  for (let i = 1; i < words.length; i++) names.push(`b:${words[i - 1]} ${words[i]}`);
  for (const w of words) {
    const c = Array.from(` ${w} `);
    for (let i = 0; i + 2 < c.length; i++) names.push("c:" + c[i] + c[i + 1] + c[i + 2]);
  }
  return [...new Set(names.map((n) => fnv1a(n) % DIM))];
}
const sigmoid = (z) => 1 / (1 + Math.exp(-Math.max(-35, Math.min(35, z))));
function predict(m, idx, v) {
  const dot = (w) => idx.reduce((s, i) => s + w[i] * v, 0);
  if (m.kind === "linear") return sigmoid(m.a * (m.b + dot(m.w)) + m.c);
  return sigmoid(m.w1.reduce((s, w, k) => s + Math.max(0, m.b1[k] + dot(w)) * m.w2[k], m.b2));
}
export function scoreText(text) {
  const idx = features(text);
  const out = {};
  for (const task of ["hedging", "evidence", "refusal", "overclaim"]) {
    const p = globalThis.ZSDRS_MODELS.tasks[task].map((m) =>
      predict(m, idx, m.binary || !idx.length ? 1 : 1 / Math.sqrt(idx.length)));
    out[task] = p.reduce((a, b) => a + b, 0) / p.length;
  }
  return out;
}
