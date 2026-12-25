#!/usr/bin/env bash
# Kompletter Browser-Regressionslauf. Vorher: npm run build. Jeder Block muss mit „keine Fehler“ enden.
# Vier Spuren gleichzeitig; Tests, die dieselben Zwischendateien in out/ benutzen (lat, mute, swing), stehen in derselben Spur.
cd "$(dirname "$0")"; mkdir -p out; rm -f out/lauf-*.txt
one() { echo "== $1"; case $1 in pwa) timeout 300 node pwa.js 2>&1 | tail -6;; phone) timeout 300 node t.js 390 844 - phone.js touch 2>&1 | tail -8;; fuzz1) timeout 300 node fuzz.js 81 900 | tail -1;; fuzz2) timeout 300 node fuzz.js 82 700 390 844 touch | tail -1;; *) timeout 300 node t.js 1440 900 - $1.js 2>&1 | tail -12;; esac; }
lane() { local n=$1; shift; for t in "$@"; do one $t; done > out/lauf-$n.txt 2>&1; }
lane 1 lat mute swing phone fuzz1 & lane 2 tempo export undo tuning & lane 3 timing file freeze rec sig fuzz2 & lane 4 audio sidechain pwa templates & wait
cat out/lauf-?.txt; rm -f out/lauf-?.txt
