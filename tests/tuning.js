// Stimmung, Gleichmäßigkeit und Schleifen der Klänge im fertigen Export prüfen (also so, wie man es hört).
// SG_SOUNDS="s_hq-piano s_cello" SG_RANGE="40-84" node t.js 1440 900 - tuning.js
const fs = require('fs'), D = __dirname + '/out/';
function wav(f) { const b = fs.readFileSync(f); let o = 12, ch = 2, d = null; while (o < b.length - 8) { const id = b.toString('ascii', o, o + 4), n = b.readUInt32LE(o + 4); if (id === 'fmt ') ch = b.readUInt16LE(o + 10); if (id === 'data') { d = b.subarray(o + 8, o + 8 + n); break; } o += 8 + n + (n & 1); } const N = d.length / 4 / ch, x = new Float32Array(N); for (let i = 0; i < N; i++) for (let c = 0; c < ch; c++) x[i] += d.readFloatLE((i * ch + c) * 4) / ch; return x; }
// Abweichung vom Sollton in Cent: Autokorrelation nahe der Soll-Periode, über mehrere Perioden
function cent(x, a, m) {
  const sr = 44100, T = sr / (440 * 2 ** ((m - 69) / 12)), W = Math.round(Math.max(3000, T * 10)), k = Math.max(1, Math.min(6, Math.floor(6000 / T))), L = T * k, w = Math.ceil(L * .035) + 2; let best = 0, bi = 0; const v = [];
  for (let l = Math.floor(L - w); l <= L + w; l++) { let s = 0, e1 = 0, e2 = 0; for (let i = a; i < a + W; i++) { const p = x[i], q = x[i + l] || 0; s += p * q; e1 += p * p; e2 += q * q; } v.push(s / Math.sqrt(e1 * e2 + 1e-12)); if (v.at(-1) > best) { best = v.at(-1); bi = v.length - 1; } }
  if (best < .5 || !bi || bi === v.length - 1) return null; const p = v[bi - 1], q = v[bi], r = v[bi + 1]; return 1200 * Math.log2(L / (Math.floor(L - w) + bi + .5 * (p - r) / (p - 2 * q + r)));
}
module.exports = async p => {
  const load = async P => { fs.writeFileSync(D + 'tun' + process.pid + '.soundgroot.json', JSON.stringify({ format: 'klangwerk', project: P, audio: {} })); await p.locator('#projIn').setInputFiles(D + 'tun' + process.pid + '.soundgroot.json'); await p.waitForTimeout(700); };
  const id0 = 'tun' + process.pid; const exp = async () => { await p.keyboard.press('Control+e'); await p.waitForTimeout(200); await p.locator('#xFmt').selectOption('wav32'); await p.locator('#xNorm').selectOption('off'); const dl = p.waitForEvent('download', { timeout: 120000 }); await p.locator('#xGo').click(); await (await dl).saveAs(D + id0 + '.wav'); const x = wav(D + id0 + '.wav'); fs.unlinkSync(D + id0 + '.wav'); await p.waitForTimeout(200); return x; };
  await p.click('#bFile'); await p.click('[data-file="new"]'); await p.click('[data-tpl="leer"]'); await p.waitForTimeout(300);
  const base = await p.evaluate(() => JSON.parse(localStorage.getItem('klangwerk.project')));
  const [lo, hi] = (process.env.SG_RANGE || '45-81').split('-').map(Number), sr = 44100;
  for (const id of (process.env.SG_SOUNDS || 's_hq-piano s_cello s_hq-clarinet').split(/[ ,]+/).filter(Boolean)) {
    const P = JSON.parse(JSON.stringify(base)); P.bpm = 120; const t = P.tracks.find(t => t.type === 'synth'); t.preset = id; t.ins = []; P.tracks = [t];
    const notes = []; for (let m = lo; m <= hi; m++) notes.push({ p: m, s: (m - lo) * 2, l: 1.6, v: .7 });
    const s0 = notes.length * 2 + 2; notes.push({ p: Math.round((lo + hi) / 2), s: s0, l: 20, v: .7 }); t.regions = [{ id: 'r', name: 'n', start: 0, len: s0 + 24, notes }]; await load(P); const x = await exp();
    const c = [], L = []; for (let m = lo; m <= hi; m++) { const a = (m - lo) * sr; const q = cent(x, a + 9000, m); if (q != null) c.push(Math.abs(q)); let e = 0; for (let i = a; i < a + .6 * sr; i++) e += x[i] ** 2; L.push(10 * Math.log10(e / (.6 * sr) + 1e-9)); }
    let j = 0, big = 0; for (let i = 1; i < L.length; i++) { const d = Math.abs(L[i] - L[i - 1]); j = Math.max(j, d); if (d > 3) big++; }
    // langer Ton: Pegelschwankung in 100-ms-Fenstern zwischen 1,5 und 9 s
    const r = []; for (let k = 15; k < 90; k++) { let e = 0; const a = Math.round((s0 / 2 + k / 10) * sr); for (let i = a; i < a + 4410; i++) e += x[i] ** 2; r.push(10 * Math.log10(e / 4410 + 1e-9)); } let rip = 0; for (let i = 1; i < r.length; i++) rip = Math.max(rip, Math.abs(r[i] - r[i - 1]));
    c.sort((a, b) => a - b); console.log(`${id.padEnd(20)} Stimmung: Mitte ${(c[c.length >> 1] ?? 0).toFixed(1)}c, 95 % unter ${(c[Math.floor(c.length * .95)] ?? 0).toFixed(1)}c, max ${(c.at(-1) ?? 0).toFixed(0)}c (${c.length}/${hi - lo + 1}) | Sprung max ${j.toFixed(1)} dB, ${big}× über 3 dB | langer Ton: Sprung ${rip.toFixed(1)} dB, Ende ${(r.at(-1) - r[0]).toFixed(0)} dB`);
  }
};
