#!/usr/bin/env python3
"""Stimmung und Lautstärke der Samplesets (src/samples/*.js, Format 2) messen und als Korrekturwerte in die Datei schreiben.

Aus [midi, obereVelocity, mp3] wird [midi, obereVelocity, mp3, cent, dB]. Das Audio selbst bleibt unangetastet (kein erneutes
Kodieren), die App rechnet die Werte beim Abspielen ein. Beliebig oft wiederholbar: gemessen wird immer das Original.

  python3 scripts/tune-samples.py                alle melodischen Sets
  python3 scripts/tune-samples.py hq-piano cello nur diese     (--dry: nur messen)
Braucht numpy und ffmpeg.
"""
import sys, os, re, json, base64, subprocess
from multiprocessing import Pool
import numpy as np
DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'samples')
SR = 44100
# Geräusche, Effekte und absichtlich verstimmte Klänge: keine Stimmkorrektur
NOTUNE = set('gm-seashore gm-birds gm-telephone gm-helicopter gm-applause gm-gunshot gm-breath gm-fretnoise gm-revcymbal gm-synthdrum gm-taiko gm-woodblock gm-agogo gm-melodic-tom gm-orchhit gm-honky gm-goblins gm-echoes gm-scifi gm-rain gm-fifths gm-charang gm-atmosphere gm-soundtrack'.split())
# Akustische Klaviere sind gespreizt gestimmt (Höhen etwas höher, Tiefen etwas tiefer): diese Spreizung bleibt
STRETCH = re.compile(r'piano|grand|upright|egrand|cp80')

def decode(b64):
    o = subprocess.run(['ffmpeg', '-v', 'error', '-f', 'mp3', '-i', 'pipe:0', '-ac', '1', '-ar', str(SR), '-f', 'f32le', 'pipe:1'], input=base64.b64decode(b64), capture_output=True).stdout
    return np.frombuffer(o, np.float32)

def kweight(n):  # grobe Ohr-Gewichtung (K-Kurve): Tiefbass schwächer, Höhen etwas stärker
    f = np.fft.rfftfreq(n, 1 / SR) + 1e-9
    return (f**2 / (f**2 + 60.0**2)) * (1 + 0.58 * f**2 / (f**2 + 1700.0**2))

def loud(d):
    n = min(len(d), int(.6 * SR)); x = d[:n]
    if n < 2048: x = np.pad(x, (0, 2048 - n))
    X = np.fft.rfft(x) * kweight(len(x))
    return 10 * np.log10(np.sum(np.abs(X)**2) / len(x)**2 * 2 + 1e-12)

def nsdf(x, W):  # normierte Autokorrelation (McLeod)
    n = len(x); F = 1 << int(np.ceil(np.log2(2 * n))); X = np.fft.rfft(x, F); r = np.fft.irfft(X * np.conj(X), F)[:W]
    e = np.concatenate([[0], np.cumsum(x**2)]); tau = np.arange(W)
    m = (e[n - tau] - e[0]) + (e[n] - e[tau])
    return 2 * r / np.maximum(m, 1e-12)

def cents(d, m):
    """Abweichung vom Sollton in Cent, Sicherheit 0..1, Halbton-Verdacht"""
    f0 = 440 * 2**((m - 69) / 12); T = SR / f0; res = []; far = []
    for at in (.08, .16, .28, .42, .6, .85, 1.2):
        W = int(max(3000, min(16000, T * 14))); a = int(at * SR)
        if a + W > len(d): break
        x = d[a:a + W].astype(np.float64); x = x - x.mean(); en = np.sum(x**2)
        if en < 1e-7: continue
        # mehrere Perioden weit messen: genauer und unempfindlich gegen Obertöne
        k = max(1, int(min(6, W / 3 / T))); q = nsdf(x, min(len(x) - 1, int(T * k * 1.2) + 4))
        lo, hi = int(T * 2**(-75 / 1200)), int(np.ceil(T * 2**(75 / 1200))) + 1
        seg = q[lo:hi + 1]
        if len(seg) < 3: lo -= 1; hi += 1; seg = q[lo:hi + 1]
        if not len(seg): continue
        i = lo + int(np.argmax(seg)); p = None
        if 0 < i < len(q) - 1:
            for j in range(1, k + 1):
                c = (p or i) * j if p is None or j > 1 else i
                est = i if j == 1 else p * j
                w = max(2, int(T * .06)); l, h = int(est - w), int(est + w) + 1
                if h >= len(q) or h - l < 2 or l < 0: break
                b = l + int(np.argmax(q[l:h])); 
                if b <= 0 or b >= len(q) - 1: break
                y0, y1, y2 = q[b - 1], q[b], q[b + 1]; den = y0 - 2 * y1 + y2
                pos = b + (.5 * (y0 - y2) / den if abs(den) > 1e-12 else 0)
                if y1 < .45: break
                p = pos / j
        c = 1200 * np.log2(SR / p / f0) if p and p > 0 else None
        if c is not None and abs(c) < 74: res.append((c, float(q[i]), en))
        # klare Tonhöhe ganz woanders? (falsch benannte Quelle)
        best = None
        for s in range(-14, 15):
            t = T * 2**(-s / 12); l, h = int(t * .985), int(np.ceil(t * 1.015)) + 1
            if h < len(q):
                v = float(q[l:h + 1].max())
                if best is None or v > best[1] + .02: best = (s, v)
        if best: far.append((best[0], best[1], float(q[max(1, lo):hi + 1].max())))
    if not res or np.mean([r[1] for r in res]) < .62:
        # Pauken, Glocken, Klangplatten: keine echte Periode. Dann zählt die Spitze des Grundtons im Spektrum.
        x = d[int(.06 * SR):int(.06 * SR) + 65536]; n = 1 << 18
        if len(x) > 8000:
            X = np.abs(np.fft.rfft(x * np.hanning(len(x)), n)); f = SR / n; l, h = int(f0 * 2**(-85 / 1200) / f), int(f0 * 2**(85 / 1200) / f) + 1; i = l + int(np.argmax(X[l:h]))
            if l < i < h - 1 and X[i] > X.max() * .06:
                y0, y1, y2 = np.log(X[i - 1:i + 2] + 1e-12); return float(1200 * np.log2((i + .5 * (y0 - y2) / (y0 - 2 * y1 + y2)) * f / f0)), .9, far
    if not res: return None, 0, far
    c = np.array([r[0] for r in res]); w = np.array([r[1]**4 for r in res]); med = float(c[np.argsort(c)][np.searchsorted(np.cumsum(w[np.argsort(c)]), w.sum() / 2)])
    spread = float(np.median(np.abs(c - med))); q = float(np.average([r[1] for r in res], weights=w))
    return med, q * (1 if spread < 8 else .5 if spread < 18 else .1), far

def job(a):
    m, v, b = a; d = decode(b)
    if len(d) < 2000: return dict(c=None, q=0, L=-60, far=[])
    pk = np.abs(d).max(); on = int(np.argmax(np.abs(d) > pk * .06)); x = d[on:]
    c, q, far = cents(x, m)
    return dict(c=c, q=q, L=loud(x), far=far, sp=spec(x, m))

def spec(d, m):  # Klangbild relativ zum Sollton (Vierteltonraster von -26 bis +50 Halbtönen), zum Vergleich mit Nachbartönen
    x = d[int(.05 * SR):int(.05 * SR) + 32768]; x = np.pad(x, (0, 32768 - len(x))) * np.hanning(32768)
    X = np.abs(np.fft.rfft(x)); f0 = 440 * 2**((m - 69) / 12); out = []
    for s in np.arange(-26, 50, .5):
        l, h = f0 * 2**((s - .25) / 12) / SR * 32768, f0 * 2**((s + .25) / 12) / SR * 32768
        i, j = int(l), max(int(l) + 1, int(np.ceil(h))); out.append(X[i:j].max() if i < len(X) - 1 else 0)
    o = 20 * np.log10(np.array(out) + 1e-6); return np.maximum(o - o.max(), -50) + 50

def stretch(m): return min(14, (m - 72) * .45) if m > 72 else max(-9, (m - 48) * .3) if m < 48 else 0

def main():
    args = [a for a in sys.argv[1:] if not a.startswith('-')]; dry = '--dry' in sys.argv
    files = sorted(f for f in os.listdir(DIR) if f.endswith('.js') and not re.match(r'drums-|loop-', f) and (not args or f[:-3] in args))
    sets = {}
    for f in files:
        t = open(os.path.join(DIR, f)).read(); i = t.index('{'); sets[f[:-3]] = json.loads(t[i:t.rindex(')')])
    jobs = [(k, n, z[0], z[1], z[2]) for k, s in sets.items() if s.get('v') == 2 for n, z in enumerate(s['z'])]
    with Pool(4) as p: R = p.map(job, [(j[2], j[3], j[4]) for j in jobs], chunksize=6)
    by = {}
    for j, r in zip(jobs, R): by.setdefault(j[0], []).append((j[1], j[2], j[3], r))
    for k, rows in by.items():
        z = sets[k]['z']; note = []
        # 1. Falsch benannte Töne: Klangbild passt verschoben deutlich besser zu den Nachbarn
        for n, m, v, r in rows:
            nb = [x[3]['sp'] for x in rows if x[2] == v and 0 < abs(x[1] - m) <= 7 and 'sp' in x[3]]
            if len(nb) < 2 or 'sp' not in r or k in NOTUNE: continue
            T = np.median(nb, axis=0); T = T - T.mean(); sc = {}
            for s in range(-14, 15):
                a = np.roll(r['sp'], -2 * s); a = a[28:-28]; b = T[28:-28]; a = a - a.mean(); sc[s] = float((a * b).sum() / np.sqrt((a * a).sum() * (b * b).sum() + 1e-9))
            s = max(sc, key=sc.get)
            if s and sc[s] > sc[0] + .22 and sc[s] > .6: note.append(f'{m}/{v}: Verschiebung {s:+d} ({sc[0]:.2f}→{sc[s]:.2f})')
        # 2. Stimmung
        cs = []
        for n, m, v, r in rows:
            c = 0
            if k not in NOTUNE and r['c'] is not None and r['q'] > .42:
                c = r['c'] - (stretch(m) if STRETCH.search(k) else 0)
                if abs(c) < 2: c = 0
            z[n] = [m, z[n][1], z[n][2], int(round(c)), 0]; cs.append(c)
        # 3. Lautstärke: Ausreißer an den Verlauf der Nachbartöne angleichen, Abstand der Anschlagstufen auf ein spielbares Maß bringen
        vs = sorted({r[2] for r in rows}); trend = {}; before = []; after = []
        for v in vs:
            L = sorted([(m, r['L'], n) for n, m, vv, r in rows if vv == v]); ms = np.array([x[0] for x in L], float); ys = np.array([x[1] for x in L])
            # Glatter Verlauf (Parabel, Ausreißer zählen weniger): gleicht auch Stufen aus, wo zwei Instrumente aneinanderstoßen
            deg = 2 if len(set(ms)) >= 8 else 1 if len(set(ms)) >= 4 else 0; w = np.ones(len(ms)); x = (ms - ms.mean()) / 12
            for _ in range(8): co = np.polyfit(x, ys, deg, w=w); e = np.abs(ys - np.polyval(co, x)); w = 1 / np.sqrt(np.maximum(1, e / 1.5))
            tr = np.polyval(co, x)
            trend[v] = (ms, tr); 
            for (m, y, n), t in zip(L, tr): z[n][4] = float(np.clip(t - y, -10, 10)); before.append(y)
        off = {vs[-1]: 0.0}
        for lo, hi in zip(vs[-2::-1], vs[:0:-1]):
            gap = float(np.median(np.interp(trend[lo][0], *trend[hi]) - trend[lo][1])) ; ideal = 16 * np.log10(hi / lo); want = float(np.clip(gap, ideal * .85, ideal * 1.5 + 1)); off[lo] = min(12.0, off[hi] + gap - want)  # mehr würde das Rauschen leiser Aufnahmen hervorholen
        for n, m, v, r in rows: z[n][4] += off[v]
        top = [z[n][4] for n, m, v, r in rows if v == vs[-1]]; mean = float(np.mean(top)) if top else 0
        for n, m, v, r in rows: z[n][4] = round(z[n][4] - mean, 1)
        ab = [abs(c) for c in cs]; g = [abs(z[n][4]) for n, *_ in rows]
        uns = sum(1 for _, _, _, r in rows if r['c'] is None or r['q'] <= .42)
        print(f"{k:22} {len(rows):3} Töne | korrigiert max {max(ab):3.0f}c, {sum(a > 10 for a in ab):3} über 10c, unsicher {uns:2} | Pegel max {max(g):4.1f} dB, {sum(x > 3 for x in g):2} über 3 dB{' | ' + '; '.join(note) if note else ''}")
        if not dry: open(os.path.join(DIR, k + '.js'), 'w').write('KW_SMP(' + json.dumps(k) + ',' + json.dumps(sets[k], separators=(',', ':')) + ');\n')
if __name__ == '__main__': main()
