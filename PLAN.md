# Sound Groot – Plan

Eine DAW (Programm zum Musikmachen und Aufnehmen) mit einer Bedienung nach dem Vorbild von Logic Pro.
Zuerst als Windows-Programm, später auch als Web-App fürs iPhone.

## Technik

| Baustein | Wahl | Warum |
|---|---|---|
| Audio-Engine | Web Audio API (JavaScript) | Läuft identisch in der Windows-App, in Chrome/Edge und in Safari auf dem iPhone |
| Windows-Programm | Electron | Verpackt dieselbe App als `Klangwerk.exe`, erlaubt Mikrofon und MIDI ohne Rückfrage |
| iPhone | dieselbe App als Web-App (PWA) | Kein zweiter Code. Einschränkung: Safari kann kein Web-MIDI |
| Plug-ins | Web Audio Modules 2.0 (WAM), offener Web-Standard | Laufen in der Windows-App, im Browser und auf dem iPhone gleich |
| Plug-ins (später) | VST3 über ein natives Node-Add-on | Nur in der Windows-Version möglich |

Leitregel: Alles, was nur unter Windows geht (VST3, Dateisystem, ASIO), kommt hinter eine Schnittstelle, damit die Web-Version ohne diese Teile weiter läuft.

## Version 0.1 (fertig)

- Steuerleiste mit Abspielen, Stopp, Aufnahme, Cycle, Metronom, Takt-Anzeige und Tempo
- Arrangement mit Spuren: Software-Instrument, Drummer, Audio
- Regionen verschieben, in der Länge ändern, zwischen Spuren ziehen, duplizieren
- 7 eingebaute Synth-Sounds: E-Piano, Synth-Bass, Pad, Lead, Pluck, Orgel, Strings
- Drumkit aus Synthese (Kick, Snare, Clap, Hi-Hats, Tom, Rimshot, Cowbell)
- Step-Sequencer mit Pattern-Vorlagen (Pop, Rock, House, Hip-Hop, Trap, Funk, Reggaeton, Fill)
- Piano Roll: Noten setzen, verschieben, Länge ändern, quantisieren, transponieren
- Musical Typing (Computertastatur als Klavier, wie in Logic)
- MIDI-Keyboard per USB: spielt und nimmt auf der ausgewählten Spur auf
- Audio-Aufnahme vom Mikrofon oder Audio-Interface, Eingang wählbar
- Audiodateien importieren (Button oder Drag & Drop)
- Lautstärke, Panorama, Mute, Solo pro Spur, Master-Pegel
- Rückgängig, automatisches Speichern des Projekts

## Version 0.2 (fertig)

- Datei-Menü: Neu, Öffnen, Speichern (Strg+S), Speichern unter. Projektdatei `.klangwerk` enthält auch alle Aufnahmen
- Aufnahmen und Importe überstehen einen Neustart (Browser-Speicher)
- Export des ganzen Songs als WAV (16 Bit, 44,1 kHz) oder MP3 (192 kbit/s), schneller als Echtzeit
- Instrument-Bibliothek mit 32 Sounds in 6 Kategorien: Tasten, Bass, Lead, Flächen, Streicher & Bläser, Gezupft & Glocken
- 5 Drumkits: Standard, 808, Akustik, Elektro, Lo-Fi
- Kanal-EQ pro Spur wie in Logic: 6 Bänder (Low Cut, Tiefen, 2× Mitten, Höhen, High Cut), Kurve mit der Maus ziehen, Mausrad für die Bandbreite, Live-Spektrum, 9 Vorlagen

Bekannte Grenzen:
- Aufnahme-Latenz wird noch nicht ausgeglichen
- Im Claude-Artefakt werden Exporte als .zip geliefert (dort sind nur bestimmte Dateitypen erlaubt)

## Version 0.3 (fertig)

- Neuer Bereich „Klang & Effekte“ pro Spur (Button „FX“ im Spurkopf)
- Kompressor pro Spur mit Pegelreduktions-Anzeige und 5 Vorlagen
- Gemeinsamer Hall (Raumgröße einstellbar) und tempo-synchrones Delay, jede Spur mit eigenem Send-Regler
- Klangregler für Instrumente: Helligkeit, Einschwingen, Ausklingen, Oktave
- 57 Instrumente in 9 Kategorien, neu u. a. Gitarren per Saiten-Simulation (Akustik, Nylon, E-Gitarre clean/verzerrt, Banjo), Kontrabass, Slap- und Wobble-Bass, Trompete, Saxophon, Klarinette, Oboe, Cello, Sitar, Koto, Steel Drum, Panflöte, Chiptune
- Sanfter Begrenzer am Master gegen Übersteuern

## Version 0.4 (fertig)

- Piano Roll mit Werkzeugen Zeichnen, Auswählen (Rechteck, Shift+Klick, Strg+A) und Löschen
- Am Touchscreen scrollt Wischen, nur Tippen setzt eine Note; am Rand ziehen ändert die Länge
- Länge und Anschlag der ausgewählten Noten oben einstellbar, dazu eine Anschlag-Spur unter dem Editor
- Triolen: Raster 1/4-, 1/8- und 1/16-Triolen, Button „In Triole teilen“, im Drum-Pattern lässt sich jeder Schlag einzeln auf Triolen umschalten
- Drum-Editor pro Instrument (Kick, Snare …): Tonhöhe ±12 Halbtöne und Anschlag für jeden einzelnen Schlag
- Editor-Höhe mit dem Griff verstellbar

## Version 0.5 (fertig)

- Neues Design: ruhiges Dark-Theme, einheitliche Regler und Icons, weiche Übergänge und Animationen
- Steuerleiste neu geordnet (Transport und Anzeige in der Mitte), passt sich an kleine Fenster und das Handy an
- Bibliothek als Seitenleiste (Taste I): Sounds mit Suche und Kategorien, Drumkits, Pattern per Klick; Pfeiltasten blättern durch die Sounds
- Mixer (Taste M): Kanalzüge mit Klang, EQ-Vorschau, Hall/Delay-Send, Panorama, Fader mit Pegelanzeige, Mute/Solo, dazu die Effekt-Busse und der Master
- Pegelanzeige in jedem Spurkopf
- Zoomen mit Strg + Mausrad oder zwei Fingern um die Stelle unter dem Zeiger, auch im Piano Roll und Drum-Editor (Buttons − / +)
- Beim Abspielen gleitet die Ansicht weich mit

## Version 0.6 (fertig)

- Automation wie in Logic: Taste „A“ im Spurkopf öffnet eine Spur darunter für Lautstärke, Panorama, Filter (Höhen), Hall-Send und Delay-Send. Klick setzt Punkte, Ziehen mit der Maus zeichnet eine Kurve, Punkte lassen sich verschieben, Doppelklick löscht. Regler in Spurkopf und Mixer laufen beim Abspielen mit
- Regionen bearbeiten: am linken Rand den Anfang kürzen, mit B oder „Teilen“ an der Abspielposition schneiden, Alt+Klick schneidet an der Mausposition (für Audio, Instrumente und Drums)
- Audio: Ein- und Ausblenden über die Griffe an der Region oder im Editor, Pegel pro Region, Normalisieren, Umkehren
- Marker-Leiste unter dem Lineal für Intro, Strophe, Refrain: Klick springt hin, Shift+Klick setzt den Cycle auf den Teil, Ziehen verschiebt, Doppelklick auf den Namen benennt um; „,“ und „.“ springen zum vorigen/nächsten Marker
- Kopieren, Ausschneiden, Einfügen (Strg+C/X/V) an der Abspielposition, auch auf eine andere Spur
- Drum-Bibliothek: jedes Instrument einzeln aus jedem Kit wählbar (z. B. Kick aus Trap, Snare aus 808), auch im Drum-Editor unter „Klang aus“; Suche nach Kit oder Instrument
- Neue Sounds:
  - 17 Instrumente (jetzt 74): Wurlitzer, Spielzeug-Klavier, Lo-Fi Keys, FM-Bass, Moog-Bass, Mundharmonika, Pfeifen, Shimmer-Pad, Chor (Ooh), Synth-Brass, Violine, 12-saitige Gitarre, Ukulele, Mandoline, Glockenspiel, Röhrenglocken, Riser
  - 6 neue Drumkits (jetzt 11): 909, Trap, Jazz (Besen), Boom Bap, Industrial, Percussion
  - 4 neue Drum-Instrumente (jetzt 12): Crash, Ride, Shaker, Conga
  - 5 neue Pattern: Jazz-Swing, Shuffle, Bossa Nova, Afrobeat, Drum & Bass

## Version 0.7 (fertig)

- Sampler: Instrumente aus echten Aufnahmen. Etwa alle drei Halbtöne liegt ein Sample, dazwischen wird umgestimmt; Bläser, Streicher und Orgeln halten lange Töne per Schleife. Leiser angeschlagene Noten klingen auch dunkler
- Eigenes Sample: in der Bibliothek „Eigenes Sample laden …“ macht aus jeder Audiodatei ein spielbares Instrument. Der Grundton wird erkannt und lässt sich unter Klang & Effekte ändern, dazu „Ton halten (Schleife)“. Das Sample wird im Projekt mitgespeichert
- Samples werden erst geladen, wenn eine Spur sie nutzt; der Export wartet darauf
- Fehler behoben: Klang & Effekte (wie schon der EQ) wechseln jetzt mit, wenn man eine andere Spur antippt. Jeder Klick in einen Spurkopf wählt die Spur aus, auch auf Name, Instrument und Regler
- Fehler behoben: Doppelklick in eine Spur öffnet die neue Region jetzt immer im Editor (vorher blieb z. B. Klang & Effekte offen); am Touchscreen klappt Doppeltippen
- Regionen löschen: Knopf „Region löschen“ oben im Editor (neben dem Namen), weiterhin auch mit Entf
- Verschieben: Die Region folgt beim Ziehen Finger bzw. Maus, auch auf eine andere Spur; die Zielspur leuchtet auf, auf einer unpassenden Spur wird die Region blass
- Neue Sounds: 20 echte Instrumente (jetzt 94 Klänge): Konzertflügel, Westerngitarre, Konzertgitarre, E-Gitarre (Jazz), E-Bass, Kontrabass, Cello, Geige, Konzertharfe, Querflöte, Klarinette, Saxophon, Fagott, Trompete, Posaune, Waldhorn, Tuba, Pfeifenorgel, Harmonium, Xylophon
- Quelle der Samples: [tonejs-instruments](https://github.com/nbrosowsky/tonejs-instruments) von Nicholas Brosowsky, CC-BY 3.0. `node scripts/fetch-samples.js` lädt und verkleinert sie neu (braucht curl und ffmpeg)

## Version 0.8 (fertig)

- Neue Aufnahme-Engine: Das Mikrofon wird direkt im Audio-Graphen mitgeschnitten, dadurch hat jedes Sample eine feste Zeit und die Aufnahme sitzt genau auf dem Raster
- Vorzähler: Aus, 1 oder 2 Takte (unter Geräte, wird im Projekt gespeichert), mit großer Anzeige und Klicks auch ohne Metronom
- Latenzausgleich: automatisch aus der Ausgabelatenz geschätzt, als eigener Wert einstellbar oder per „Latenz messen“ (drei Klicks über die Lautsprecher, das Mikrofon hört mit). Gilt pro Gerät. MIDI-Noten werden um die Ausgabelatenz früher eingetragen
- Takes im Cycle: Mit eingeschaltetem Cycle entsteht pro Durchgang ein Take (Audio und MIDI). Die Region zeigt „Take 2/3“, im Editor wählst du den Take aus oder behältst nur einen
- Neue Sounds: 7 echte Drumcomputer als Samples (jetzt 18 Kits): TR-808, LinnDrum LM-2, Casio RZ-1, Roland CR-8000, MFB-512, Yamaha MR-10, Casio SK-1. Einzelne Klänge daraus lassen sich wie gewohnt mit anderen Kits mischen; fehlende Instrumente ergänzt ein passendes Synth-Kit
- Quelle der Drum-Samples: [smpldsnds/drum-machines](https://github.com/smpldsnds/drum-machines), gemeinfrei. `node scripts/fetch-drums.js` lädt sie neu

## Version 0.85 (fertig): Sampler mit MPC-Pads

- Audiodatei auf die Arrangierfläche ziehen: linke Hälfte = normale Audiospur, rechte Hälfte = neue Sampler-Spur. Auf eine bestehende Sampler-Spur gezogen, kommt die Datei als weiteres Sample dazu. Auch per „+ Spur → Sampler (MPC-Pads)“, über die Bibliothek oder mit „Im Sampler öffnen“ aus einer Audio-Region
- Chops: Die Datei wird automatisch an den Anschlägen geschnitten (Empfindlichkeit wählbar) oder gleichmäßig in 4/8/16/32 Teile bzw. nach Schlägen (bei bekanntem Tempo). Mit der Schere (oder Alt-Klick) an jeder Stelle teilen, Ränder ziehen, Chops verschieben, auf freier Fläche einen neuen Chop aufziehen, zoomen (Strg+Mausrad)
- Jeder Chop einzeln: Name, Tonhöhe (±24 Halbtöne, wie an der MPC wird höher auch schneller), Feinstimmung, Pegel, Ein- und Ausblenden, Filter, Rückwärts, Modus (ganz abspielen, nur solange gedrückt, Schleife), Duplizieren, Löschen
- Reihenfolge: Chips unten per Ziehen neu ordnen, „Auf Pads verteilen“ legt sie in dieser Reihenfolge auf die Pads, „Als Region einfügen“ setzt sie hintereinander als Noten in den Song
- 16 Pads (4×4) wie an der MPC: antippen, mit der Tastatur (1–4, Q–R, A–F, Y–V; mit Umschalt bleiben die normalen Kürzel), per MIDI-Keyboard oder Pad-Controller ab Note 36 (die übliche Pad-Belegung). Chips auf ein Pad ziehen, Pads untereinander tauschen, Rechtsklick leert ein Pad. „Chops schneiden sich ab“ (Mono/Choke) und „Volle Lautstärke“ einstellbar
- Aufnahme: Pads einspielen wie Noten (Shift+R, mit Vorzähler und Takes). Die Pad-Region öffnet sich im Piano-Roll mit 16 Pad-Zeilen statt Tasten, mit Velocity und allen Werkzeugen
- Alles wird mitgespeichert (Projektdatei und automatisch im Browser), Export und Rückgängig funktionieren wie gewohnt
- Neue Sounds: 12 Loops zum Choppen (Funk-, Boom-Bap- und Shuffle-Break, Cajón, Conga & Bongos, Soul-Piano, Vibraphon, Kalimba, Marimba, Harfe, Orgel, Saxophon), 10 echte Instrumente (jetzt 104 Klänge): Vibraphon, Marimba, Kalimba, Balafon, Tenorsaxophon, Mundharmonika, Okarina, Cembalo, Renaissance-Orgel, Keltische Harfe, und 2 akustische Kits (jetzt 20 Kits): Akustik-Set und Percussion (Cajón, Shaker, Tamburin, Congas, Claves, Agogo, Triangel)
- Quelle: [Versilian Community Sample Library](https://github.com/sgossner/VCSL), CC0 (gemeinfrei). `node scripts/fetch-vcsl.js` lädt die Aufnahmen und baut daraus Instrumente, Kits und Loops

## Version 0.9 (fertig): Sound Groot und Web-App fürs iPhone

- Neuer Name **Sound Groot** mit Bonsai-Logo (Krone aus Pegelbalken in Prismafarben), Ladebildschirm im Browser und eigenes Startfenster unter Windows. Projektdateien heißen jetzt `.soundgroot`, alte `.klangwerk`-Dateien öffnen weiter. Gespeicherte Songs und Einstellungen bleiben erhalten
- Web-App (PWA): Auf dem iPhone in Safari „Teilen → Zum Home-Bildschirm“, dann startet Sound Groot im Vollbild mit eigenem Icon (Hinweis kommt beim ersten Besuch). In Chrome und Edge über „Datei → Als App installieren“
- Offline: App und alle bereits genutzten Sounds sind gespeichert. „Datei → Alle Sounds offline speichern“ lädt den Rest (ca. 21 MB). Nach einem Update fragt die App, ob sie neu laden soll; nur geänderte Sounds werden neu geladen
- Bildschirm-Keyboard (Knopf oben rechts): zum Spielen ohne MIDI-Keyboard, etwa auf dem iPhone. Mehrere Finger gleichzeitig, über die Tasten gleiten, weiter unten angeschlagen klingt lauter, Oktave wechseln, „Halten“ lässt Töne weiterklingen. Auf Drum-Spuren 12 Pads, auf Sampler-Spuren die 16 MPC-Pads. Spielt und nimmt auf wie ein MIDI-Keyboard
- iPhone-Feinschliff: Ränder für Notch und Home-Leiste, kein Zoomen der ganzen Seite, kein Hineinzoomen beim Tippen in Felder, Handy quer zeigt Arrangement und Keyboard ohne Editor
- Veröffentlichung: `.github/workflows/pages.yml` stellt die Web-App bei jedem Merge auf main über GitHub Pages bereit
- Neue Sounds: 10 echte Instrumente (jetzt 114 Klänge): FM-E-Piano und Clavi-Synth (Yamaha TX81Z), Klavier (Upright), Kirchenorgel, Glockenspiel, Röhrenglocken, Handglocken, Đàn Tranh (Zither), Blockflöte, Mbira; 2 neue Kits (jetzt 22): Welt-Percussion (Darbuka, Rahmentrommel, Schlitztrommel, Cabasa, Guiro …) und Orchester (Große Trommel, Pauken, Gong, Becken, Röhrenglocke, Ratsche …). Quelle: VCSL, CC0. `node scripts/fetch-vcsl.js instruments <ids>` baut einzelne neu

## Version 0.95 (fertig): Externe Plugins (WAM 2.0)

- Plugin-Host für **Web Audio Modules 2.0**, den offenen Plugin-Standard fürs Web. Läuft in der Windows-App, im Browser und auf dem iPhone
- Effekt-Plugins als **Inserts** pro Spur (Tab „Klang & Effekte“): beliebig viele hintereinander, nach dem Kompressor und vor dem Lautstärkeregler. Ein/Aus, Reihenfolge mit ↑ ↓, entfernen mit ×
- **Instrument-Plugins**: auf einer Instrument-Spur unter „Instrument-Plugin“ oder in der Bibliothek unter „Plugin-Instrumente“ wählen. Noten aus Regionen, MIDI-Keyboard, Computertastatur und Bildschirm-Keyboard spielen dann das Plugin
- **Plugin-Fenster**: Klick auf den Plugin-Namen öffnet die Oberfläche, die das Plugin mitbringt. Verschiebbar, am Handy scrollbar
- Einstellungen der Plugins werden im Projekt gespeichert (auch in `.soundgroot`-Dateien) und beim Export (WAV/MP3) mitgerendert
- **Eigene Plugins per Link**: „Eigenes Plugin per Link“ nimmt die Adresse eines WAM-Plugins (Ordner oder `index.js`), z. B. aus der Sammlung auf webaudiomodules.com. Die Liste eigener Plugins wird pro Gerät gemerkt
- Mitgeliefert (laufen offline): Synth-101 (Analog-Synth nach SH-101), Spectrum: Modal (Physical Modelling), Simple Delay, Simple Distortion, Simple EQ. Quelle: [burns-audio-wam](https://github.com/boourns/burns-audio-wam) von Tom Burns, MIT. `node scripts/fetch-plugins.js` lädt sie und das WAM-SDK neu

## Version 1.0 (fertig): Groove, Mixer-Ausbau, Undo-Verlauf, Time-Stretch

- **Quantisieren und Groove** (Piano Roll, Knopf „Quantisieren“ und ▾ daneben, Taste Q): Raster, Stärke in %, Swing (50–75 %), Notenlängen mitquantisieren. „Humanize“ verschiebt Timing und Anschlag leicht zufällig. Optional wird nach einer MIDI-Aufnahme automatisch quantisiert. Alles lässt sich mit Strg+Z zurücknehmen
- **Swing und Humanize für Drums**: zwei Regler im Step-Sequencer, wirken beim Abspielen und im Export
- **Sampler-Chops im Raster**: Auto-Chop „Auf 16tel“ setzt die Schnitte genau ins Raster des Loop-Tempos
- **Gruppen-Busse**: „+ Gruppe“ im Mixer, dann pro Spur unten „→ Gruppe“ wählen. Jede Gruppe hat Fader, Pan, Mute/Solo und einen „Glue“-Kompressor
- **Sidechain-Kompression**: im Kompressor eine Auslöser-Spur wählen (z. B. Kick), Preset „Pumpen (Sidechain)“, optional nur die Bässe des Auslösers. Anzeige der Pegelreduktion
- **LUFS-Lautheit** (EBU R128): kurzfristig und gesamt am Master-Kanal und oben im Display, nach dem Export im Hinweis. Ziel für Streaming: etwa −14 LUFS
- **Undo-Verlauf**: Knopf mit der Uhr oben zeigt alle Bearbeitungsschritte mit Namen, ein Klick springt zu jedem Schritt. Wiederholen mit Strg+Umschalt+Z oder Strg+Y
- **Autosave und Absturz-Wiederherstellung**: jede Änderung wird sofort gespeichert, alle zwei Minuten entsteht zusätzlich eine Sicherung (bis zu 20). Nach einem Absturz meldet sich die App und bietet ältere Sicherungen an
- **Time-Stretch**: Audio-Regionen passen sich ohne Tonhöhenänderung ans Songtempo an („Tempo folgen“, Original-BPM erkennen) oder werden frei gedehnt (50–200 %, auch per Alt+Ziehen am rechten Rand). Loops aus der Bibliothek lassen sich als Audio-Region ins Songtempo legen. Läuft im Hintergrund (WSOLA)
- Neue Sounds: 6 echte Instrumente: Flügel (Kawai), Strumstick, Psalter gestrichen und gezupft, Saxello, Kalimba (Tansania); neues Kit „Studio-Set 2 (echt)“ mit weiteren Kicks, Snares, Toms, Becken und Bremstrommel; 8 neue Loops (House-Groove, Halftime-Break, Bossa, Reggae One-Drop, House-Piano, Folk-Strumming, Saxello-Linie, Psalter-Fläche). Quelle: VCSL, CC0

## Version 1.1 (fertig): Taktarten, lange Drum-Patterns, Malen im Drum-Editor

- **Taktart des Songs** oben im Display (Feld „Taktart“): 2/4, 3/4, 4/4, 5/4, 6/4, 7/4, 3/8, 5/8, 6/8, 7/8, 9/8, 12/8. Lineal, Raster, Metronom (Betonung auf der Eins), Vorzähler, Positionsanzeige, Marker, Cycle und das Einrasten richten sich danach. Beim Umstellen bleibt alles im selben Takt, Drum-Patterns werden Takt für Takt umgebaut. Mit Strg+Z zurück
- **Drum-Patterns mit 1 bis 16 Takten** (Feld „Länge“ im Step-Sequencer). Beim Verlängern wird das bisherige Pattern wiederholt, danach lassen sich die Takte einzeln abwandeln. Im Raster stehen Takt und Zählzeit (z. B. 2.3), Takte sind sichtbar abgesetzt
- **Malen durch Ziehen**: im Step-Sequencer mit gedrückter Maus (oder dem Finger) über eine Reihe ziehen belegt alle Felder auf dem Weg, auf einem gesetzten Feld begonnen löscht das Ziehen. Im Drum-Editor eines Instruments malt Ziehen die Schläge in der Tonhöhe, in der man begonnen hat, mit dem Werkzeug „Löschen“ wird gelöscht
- 8 neue Patterns für andere Taktarten: Walzer, Ballade 3/4, Jazz-Walzer, 6/8 Ballade, 6/8 Marsch, 12/8 Blues, 5/4 Groove, 7/8 Groove. Patterns in der Taktart des Songs stehen in der Liste oben
- Neue Sounds: 8 echte Instrumente (DX-Piano TX81Z, Nyunga Nyunga, Klavier Knight, Bassblockflöte, chromatische Mundharmonika, Vibraphon weich, Röhren-Glockenspiel, Cembalo mit Lautenzug); Kit „Marsch-Set (echt)“ mit Marschtrommel, Tenortrommeln, Triangel und Schellenbaum; 8 Loops in anderen Taktarten (Walzer-Drums, Walzer-Klavier, Glockenspiel-Walzer, Ballade 6/8, Marsch 6/8, Mbira-Arpeggio 6/8, Groove 5/4, Groove 7/8). Quelle: VCSL, CC0

## Version 1.2 (fertig): Mehr Sounds und übersichtlichere Bibliothek

- **Bibliothek nach Instrumentenfamilien**: Synth-Klänge und echte Aufnahmen stehen gemeinsam in 11 Familien (Klavier & Tasten, Orgel & Akkordeon, Gitarre & Zupfinstrumente, Bass, Streicher, Blechbläser, Holzbläser & Flöten, Mallets/Glocken/Pauken, Chor & Flächen, Weltmusik, Lead & Synth). Die Familien starten zugeklappt, die des aktuellen Klangs ist offen; der Klappzustand bleibt gespeichert, ⇕ klappt alle auf oder zu
- **Filter-Leiste**: Alle · ★ Favoriten · Zuletzt · Echt · Synth (bei Drums: Alle · Favoriten · Echt · Synth, bei Loops: Alle · Favoriten · Zuletzt)
- **Favoriten**: Stern an jedem Sound, Kit, einzelnen Drum-Sound und Loop. Gilt für alle Songs
- **Vorhören ohne Auswählen**: ▶ an jedem Eintrag spielt den Sound bzw. das Kit an, Loops laufen einmal im Originaltempo (nochmal klicken stoppt)
- Suche zeigt die Anzahl der Sounds und findet auch Familien („bläser“, „echt“, „synth“) und bei Loops die Taktart („6/8“)
- Drumkits getrennt in „Synth-Kits“ und „Echte Kits (Samples)“
- Neue Sounds: **49 echte Instrumente** aus dem FluidR3-GM-Soundfont (CC-BY 3.0): E-Piano (Rhodes-Art), Honky-Tonk, Clavinet, Celesta, Spieluhr, Hackbrett, Hammond- und Rock-Orgel, Akkordeon, Bandoneon, E-Gitarre clean/gedämpft/Crunch/verzerrt, Banjo, Akustik-, Fretless-, Slap-, Plektrum- und Synth-Bass, Bratsche, Streicher-Ensemble, Tremolo, Pizzicato, Synth-Streicher, Chor Aah/Ooh, Bläsersatz, gedämpfte Trompete, Alt- und Baritonsax, Oboe, Englischhorn, Piccolo, Panflöte, Shakuhachi, Pauken, Orchester-Hit, Steel Drum, Sitar, Koto, Shamisen, Dudelsack, Fiddle, Shehnai, drei Pads und Kristall; 2 neue Drumcomputer-Kits: Sequential Circuits Drumtraks und 808 Mini (gemeinfrei)

## Version 1.3 (fertig): MPC Beats und andere DAWs anbinden

- **MIDI-Dateien importieren**: .mid ins Arrangement ziehen oder unter Datei → „MIDI-Datei importieren …“. Jede MIDI-Spur wird eine eigene Spur, Kanal 10 wird ein Drum-Pattern, Instrumente bekommen über das General-MIDI-Programm einen passenden Klang. Auf eine bestehende Spur gezogen kommen die passenden Noten dorthin (Drums auf Drum- und Sampler-Spuren), der Rest auf neue Spuren. Triolen und der Swing aus MPC Beats werden erkannt (Swing-Regler der Region). Hat die Datei ein anderes Tempo oder eine andere Taktart, fragt Sound Groot, ob der Song sie übernehmen soll
- **MIDI-Dateien exportieren**: Datei → „Song als MIDI exportieren“ (alle Instrument-, Drum- und Sampler-Spuren) und „Als MIDI“ oben im Editor für eine einzelne Region. Drums und Pads liegen auf Kanal 10 mit General-MIDI-Noten, so dass MPC Beats und andere DAWs sie richtig zuordnen
- **Ordner-Browser** in der Bibliothek (Filter „Ordner“): Sample-Ordner durchblättern, ▶ vorhören, per Klick laden oder auf eine Spur ziehen, Suche über alle Unterordner. In der Windows-App werden die installierten MPC-Expansions (C:\ProgramData\Akai\MPC\Expansions) automatisch gefunden, weitere Ordner per „Ordner hinzufügen …“. Im Browser (Chrome/Edge) über „Ordner wählen …“
- **MPC-Programme (.xpm)**: Drum-Programme werden zur Sampler-Spur mit allen 16 Pads (Stimmung, Lautstärke, Rückwärts, One-Shot, MIDI-Notenbelegung der MPC), jede belegte Bank wird eine eigene Spur. Keygroup-Programme werden zum spielbaren Instrument mit allen Samples über die Tastatur verteilt (inkl. Schleifen)
- Sampler: kurze Einzelklänge (unter 1,5 s) landen ungeschnitten auf einem Pad; MIDI-Pads folgen der Notenbelegung eines MPC-Kits
- Mehr General-MIDI-Drumnoten werden erkannt (Bongos, Timbales, Agogo, Claves, Woodblock, Guiro, Tamburin)
- Neue Sounds: 9 echte Instrumente aus dem FluidR3-GM-Soundfont (CC-BY 3.0): E-Flügel, Perkussive Orgel, Gitarren-Flageolett, Flasche (geblasen), Glöckchen, Agogo, Taiko-Trommel, Holzblock, Synth-Chor. Damit hat jedes General-MIDI-Programm einen passenden Klang
- Nicht möglich: MPC Beats direkt fernsteuern oder seine eingebauten AIR-Plugins nutzen. MPC-Sounds bleiben auf deinem PC und werden nicht in Sound Groot eingebaut (Lizenz)

## Version 1.4 (fertig): VST3-Plugins in der Windows-App

- **VST3-Plugins** (Effekte und Instrumente) laufen in der Windows-App in denselben Plätzen wie die Web-Plugins: Spur wählen → „Klang & Effekte“ → „Einfügen“ (Effekte) bzw. „Instrument-Plugin“. In den Listen stehen sie unter „VST3 auf diesem PC“
- **Suche**: beim Start werden `C:\Programme\Gemeinsame Dateien\VST3` und `%LOCALAPPDATA%\Programs\Common\VST3` durchsucht, weitere Ordner per „Ordner hinzufügen …“. Nur neue oder geänderte Plugins werden neu geprüft; was sich nicht laden lässt, steht mit Grund in der Liste
- **Eigene Fenster**: „Oberfläche öffnen“ zeigt die Original-Oberfläche des Plugins in einem eigenen Windows-Fenster (mit Größenänderung und hoher Auflösung, wenn das Plugin das kann)
- **Abgeschirmt**: jedes Plugin läuft in einem eigenen Prozess (`sg-vst3host.exe`). Stürzt eins ab, läuft Sound Groot weiter, das Plugin wird überbrückt und lässt sich per Klick neu starten
- **Zustand** (alle Einstellungen und Presets im Plugin) wird im Projekt gespeichert und beim Öffnen und beim Export wiederhergestellt. Liegt ein Plugin auf einem anderen PC woanders, wird es über seine Kennung trotzdem gefunden
- **Latenzausgleich**: Der Weg zum Plugin hat einen kleinen Puffer (meist 10–30 ms). Instrument-Plugins bekommen ihre Noten um genau diesen Puffer früher, bei Effekt-Plugins werden alle anderen Spuren (und das Metronom) gleich verzögert, so bleibt alles sample-genau zusammen. Bei Aussetzern wird der Puffer automatisch größer („Puffer verkleinern“ setzt ihn zurück)
- **Export** (WAV/MP3) rendert mit allen VST3-Plugins schneller als Echtzeit, sample-genau wie beim Abspielen
- Tempo, Taktart und Abspielposition gehen an die Plugins (für Tempo-synchrone Delays, Arpeggiatoren usw.)
- **MPC Beats als Plugin**: ist MPC Beats als VST3 installiert, steht es in der Instrument-Liste und spielt die Noten einer Spur
- Grenzen: nur 64-Bit-VST3 (kein VST2, keine 32-Bit-Plugins), nur der Haupt-Stereo-Ein- und -Ausgang (kein Sidechain-Eingang, keine Mehrfach-Ausgänge), im Browser und auf dem iPhone gibt es kein VST3
- Technik: Host in C++ mit dem Steinberg VST3 SDK (seit Version 3.8 MIT-Lizenz), Quelle in `native/vst3host`, gebaut mit `npm run build:vst3host` (MinGW) oder per GitHub-Action unter Windows (MSVC, mit Tests)
- Neue Sounds: **19 Synth-Klänge** aus dem FluidR3-GM-Soundfont (CC-BY 3.0): Lead Square, Lead Sägezahn, Calliope, Chiff-Lead, Charang, Voice-Lead, Quinten-Lead, Bass-Lead, Synth-Bass 2, Synth-Bläser, E-Piano DX, Polysynth, Pad gestrichen, Pad metallisch, Pad Sweep, Atmosphäre, Brightness, Echoes, Sci-Fi. Damit klingen auch die Lead-, Pad- und Effekt-Programme aus MIDI-Dateien echt

## Version 1.5 (fertig): Export, Einfrieren, Comping, Plugin-Automation, Einstellungen

- **Export-Dialog** (Datei → „Exportieren …“, Strg+E): ganzer Song, Cycle-Bereich oder **Stems** (jede Spur einzeln, mit Effekten und Mix, gleich lang, als ZIP). Formate: WAV 16/24/32-Bit-Float, **FLAC** 16/24 Bit (verlustfrei), MP3 320/192 kbit/s. **Normalisieren** auf −1 dBTP Spitze oder auf **−14 LUFS** (Streaming) mit True-Peak-Limiter, damit die Spitze unter −1 dBTP bleibt
- **CPU-Anzeige** in der Transportleiste (Rechenlast der Audio-Engine, in der Windows-App mit den VST3-Prozessen). Tooltip schlägt Einfrieren vor, wenn es knapp wird
- **Spur einfrieren** (❄ im Spurkopf): Instrument, Plugins (auch VST3) und Effekte einmal berechnen, danach spielt die Spur als Audio und die Plugins werden entladen. Nach einer Änderung wird ❄ gelb und die Spur spielt wieder live, Klick friert neu ein. Eingefrorenes Audio liegt im Projekt-Speicher und wird beim Öffnen bei Bedarf neu berechnet
- **Comping**: Aufnahmen im Cycle-Modus erzeugen Takes. Im Editor erscheint darüber der Take-Ordner, mit der Maus über einen Take ziehen wählt diesen Abschnitt aus, die Auswahl aus mehreren Takes wird zur fertigen Spur (mit kurzen Überblendungen). Klick auf einen Take-Namen nimmt den ganzen Take
- **Plugin-Automation**: Im Automations-Menü einer Spur stehen alle Parameter der eingesetzten Plugins (Web-Plugins und VST3). Die Kurve wird sample-genau abgespielt und exportiert, die Plugin-Oberfläche folgt
- **Einstellungen** (Zahnrad oben rechts, F1 oder ?): Übersicht aller **Tastenkürzel** nach Bereichen mit Suche, dazu Allgemeines (Einführung neu starten) und Export-Standard
- **Einführung beim ersten Start**: kurze Tour durch Transport, Spuren, Bibliothek, Editor, Mixer und Einstellungen (jederzeit überspringbar, in den Einstellungen neu startbar)
- Korrektur: Der LUFS-Messer (seit 1.0) zeigte rund 1,6 LU zu wenig an (Hochpass-Güte der K-Gewichtung falsch angegeben). Jetzt stimmt er mit ffmpeg überein
- Neue Sounds: **13 Instrumente** aus dem FluidR3-GM-Soundfont (CC-BY 3.0): Jazz-Gitarre, Fingerbass, Slap-Bass 2, Sopransaxofon, Pfeifen, Streicher 2, Synth-Streicher 2, Synth-Bläser 2, Pad Chor, Regen, Soundtrack, Goblins, Melodic Tom

## Version 1.6 (fertig): Taktartwechsel, Drums live einspielen, Bedienung nach GarageBand-Art

- **Taktartwechsel mitten im Song**: Abspielposition auf den Takt setzen und oben in der Anzeige auf die Taktart klicken, oder Rechtsklick ins Lineal. Ab diesem Takt gilt die neue Taktart, im Lineal steht ein Schild (Klick ändert oder entfernt den Wechsel). Lineal, Taktstriche, Metronom, Vorzähler, Positionsanzeige, Einrasten und der Piano Roll folgen dem Wechsel. Alles dahinter bleibt im selben Takt, Drum-Patterns werden am Wechsel geteilt und umgebaut. MIDI-Export und -Import behalten die Wechsel
- **Drums live einspielen**: Drum-Spur wählen, R drücken, spielen (Tasten A bis #, Bildschirm-Pads, MIDI-Keyboard). Jeder Schlag landet auf dem nächsten Platz im Pattern, mit Anschlagstärke. Im Cycle füllt sich das Pattern Runde für Runde, ohne Cycle wächst es Takt für Takt mit (bis 16 Takte)
- **Menüs per Rechtsklick, am Touchscreen lange drücken**: auf Regionen (Öffnen, Ausschneiden, Kopieren, Duplizieren, Teilen, Umbenennen, Cycle, Löschen), in leeren Spuren, auf Spurköpfen (Umbenennen, Duplizieren, Farbe, Automation, Einfrieren, Reihenfolge, Löschen), auf Noten im Piano Roll (Duplizieren, Oktave, Länge, Anschlag), auf Feldern im Drum-Pattern (Anschlag, Reihe füllen oder leeren), auf Markern und im Lineal. Am Handy erscheinen die Menüs als Blatt von unten
- **Leiste neu geordnet** wie in GarageBand: links Bibliothek, Schnellhilfe, Klang & Effekte und Editor, in der Mitte Transport (mit Takt vor/zurück) und Anzeige, daneben Cycle, Vorzähler und Metronom, rechts Mixer, Keyboard und Master-Lautstärke
- **Editor ein- und ausblenden** (Knopf mit dem Stift, Taste N, Doppelklick auf eine Region). Eingeklappt gehört der ganze Platz dem Arrangement; am Handy startet er eingeklappt
- **Neue Spur** über das Plus oberhalb der Spuren, mit Auswahl-Kacheln und Erklärung. **Neues Projekt** aus Vorlagen: Leer, Songwriter, Hip-Hop, Elektronisch, Klavier, Aufnahme, Demo-Song
- **Spurkopf**: großes Symbol in der Spurfarbe (daran ziehen sortiert die Spuren um), Klangname über die ganze Breite, Symbole statt Buchstaben für Einfrieren und Automation. Spuren lassen sich duplizieren und einfärben
- **Schnellhilfe** (Fragezeichen): erklärt alles, worüber die Maus fährt
- **Anzeige**: Klick auf die Position wechselt zwischen Takt und Zeit; Projektname anklicken zum Umbenennen
- **Piano Roll**: zwei Takte hinter dem Regionsende bleiben bemalbar, eine Note dort verlängert die Region
- Neue Tasten: N (Editor), V (Klang & Effekte), Pfeil links/rechts (Takt zurück/vor), Pfeil hoch/runter (Spur wählen), Pos1 (Anfang)
- **Handy**: Leiste in zwei schlanken Zeilen (quer in einer), Spurname bleibt lesbar, selten gebrauchte Knöpfe stehen im Menü; Doppeltippen auf eine Region öffnet den Editor
- Der leere Editor zeigt Startkarten statt einer Textwand; die Anleitung steht in den Einstellungen unter „Anleitung“
- Behobene Fehler:
  - Tempo ändern während des Abspielens spielte die Noten der nächsten 0,12 Sekunden doppelt
  - Marker rasteten beim Ziehen immer auf 4 Viertel, auch in 3/4 oder 6/8
  - Die Einstellungen zeigten Version 1.5.0 statt der echten Versionsnummer (kommt jetzt beim Bauen aus `package.json`)
  - „1 Takte“ im Editor; Ziehen im Lineal blieb nach einem abgebrochenen Fingerzeig hängen
  - Beim MIDI-Export bekamen 808-Bass und Riser unpassende GM-Programme
- Neue Sounds: **11 Klänge** aus dem FluidR3-GM-Soundfont (CC-BY 3.0): Heller Flügel, Synth-Tom, Becken rückwärts, Meeresrauschen, Vogelzwitschern, Applaus, Hubschrauber, Telefon, Schuss, Atemgeräusch, Gitarren-Griffgeräusch. Neue Familie „Geräusche & Effekte“. Damit hat jedes der 128 General-MIDI-Programme einen eigenen Klang (231 Klänge insgesamt)
- Grenzen: Ein Drum-Pattern hat genau eine Taktart; aus MIDI-Dateien importierte Drums werden an Taktartwechseln nicht automatisch geteilt. Tempowechsel im Song gibt es noch nicht

## Version 1.7 (fertig): VST-Plugins laden (auch .dll), 13 eigene Effekte, Sidechain mit einem Klick

- **Ältere VST-Plugins (.dll, „VST2“) laufen jetzt** in der Windows-App, zusätzlich zu VST3. Viele freie Plugins und z. B. MPC Beats gibt es nur in diesem Format. Voraussetzung: 64 Bit. Instrumente und Effekte, eigene Fenster, Zustand im Projekt, Automation, Export und Absturzschutz funktionieren wie bei VST3
- **Plugins finden**: Gesucht wird zusätzlich in den üblichen VST2-Ordnern (`Programme\VSTPlugins`, `Programme\Steinberg\VSTPlugins`, `Gemeinsame Dateien\VST2` …). Neu: „Plugin-Datei hinzufügen …“ für eine einzelne .vst3 oder .dll, und Plugin-Dateien oder Ordner lassen sich aus dem Explorer in „Klang & Effekte“ ziehen. Ob eine .dll überhaupt ein Plugin ist, liest Sound Groot am Dateikopf ab, ohne sie auszuführen
- **Klare Meldungen statt „nichts gefunden“**: Fehlt der Plugin-Host in der Installation, sagt die App das und wo er erwartet wird. Nicht ladbare Plugins stehen mit Grund in der Liste (32 Bit, fehlende DLL, Absturz beim Laden). Zeitüberschreitungen (jetzt 60 statt 30 Sekunden) werden beim nächsten Start noch einmal versucht. Im Browser steht ein Hinweis, warum VST dort nicht geht
- **Der Plugin-Host liegt jetzt im Projekt** (`native/bin/sg-vst3host.exe`), damit jeder Windows-Build ihn enthält. Die neue GitHub-Action „Windows-App“ baut bei jedem Merge auf main den Host mit MSVC, testet ihn (VST3 und VST2) und veröffentlicht die fertige App als Release `v<Version>`
- **13 eigene Effekt-Plugins** („Sound Groot“ in der Liste „Einfügen“): Limiter, Plattenhall, Chorus, Flanger, Phaser, Tremolo & Auto-Pan, Auto-Wah, Bandsättigung, Bitcrusher, Lo-Fi (Vinyl), Stereo-Breite, Noise Gate, Transienten. Sie laufen ohne Internet in der Windows-App, im Browser und auf dem iPhone, sind automatisierbar und werden mitexportiert
- **Sidechain mit zwei Klicks**: Rechtsklick auf den Spurkopf → „Sidechain (Pumpen) einrichten …“ → Auslöser-Spur wählen. (Die Sidechain-Kompression selbst gibt es seit 1.0 im Kompressor jeder Spur.)
- 10 neue Drum-Patterns: Disco, Motown, Techno, Breakbeat, Halftime, Dembow, Samba, Lo-Fi, Two-Step, Soul
- Korrektur: In der Windows-App rutschte die Master-Lautstärke mit eingeschalteter CPU-Anzeige in eine zweite Zeile
- Neue Sounds: **9 echte Instrumente** aus der VCSL (CC0): Flügel (Steinway), Konzertharfe, Glasharfe (Weingläser), Sopran- und Tenor-Blockflöte, Mbira (tief), Cembalo französisch und italienisch, kleine Okarina. **3 neue Drum-Kits** (gemeinfrei): TR-808 tief & lang, TR-808 kurz & knackig, LinnDrum 2. Jetzt 240 Klänge und 29 Kits
- Grenzen: nur 64-Bit-Plugins; Sammel-Plugins mit mehreren Effekten in einer .dll (z. B. Waves-Shell) und Plugins mit Kopierschutz-Dongle können scheitern. VST-Plugins bekommen weiterhin nur den Haupt-Stereo-Eingang (kein eigener Sidechain-Eingang im Plugin)
- Technik: VST2 wird über eine eigene Beschreibung der Binärschnittstelle angesprochen (`native/vst3host/vst2abi.h`), ohne Code aus dem alten Steinberg-SDK

## Version 1.7.1 (fertig): Fehlerbehebungen aus dem Komplett-Test

Kompletter Test der App (Bedienung am PC und am Handy, Zufallsbedienung mit über 15.000 Schritten, Export in allen Formaten, samplegenaue Zeitmessung, Electron-App mit VST-Plugins). Gefunden und behoben:

- **Erster Schlag im Export zu leise**: Die Kompressoren von Spur und Summe regeln direkt nach dem Anlegen etwa 60 ms lang herunter. Im Export (und beim Einfrieren) war der allererste Ton dadurch rund 20 dB leiser. Jetzt läuft vor dem Song ein unhörbarer Vorlauf, der wieder abgeschnitten wird
- **Export begann 12 ms zu spät**: Die Vorausschau der beiden Kompressoren (je 6 ms) stand als Stille am Anfang der Datei. Der Export beginnt jetzt genau auf dem Schlag (auf das Sample genau gemessen, auch mit Swing, Taktartwechsel und VST-Plugins)
- **Spuren in einer Gruppe klangen 6 ms später** als die übrigen (zusätzlicher Gruppen-Kompressor). Der Latenzausgleich rechnet das jetzt mit ein; Metronom-Klick und Aufnahme-Ausgleich berücksichtigen den Weg ebenfalls
- Absturz, wenn während Export oder Einfrieren „Abspielen“ gedrückt wurde: Die Bedienung ist währenddessen gesperrt
- Tempo ändern ließ sich nicht rückgängig machen
- Nach „Projekt öffnen“, Rückgängig, Vorlage oder Sicherung blieben Master-Lautstärke und Hall/Delay auf dem alten Stand
- Beschädigte oder fremde Projektdateien konnten die App in einen kaputten Zustand bringen: Sie werden jetzt geprüft und repariert oder mit klarer Meldung abgelehnt
- Im Mixer verschwand nach „+ Gruppe“ oder „Gruppe auflösen“ die Reiterleiste des Editors
- Drums live aufnehmen mit Cycle: Ein Schlag knapp vor dem Sprung landete am Ende statt auf der Eins
- Pfeiltasten sprangen im Song, obwohl gerade ein Schieberegler bedient wurde
- Offline (iPhone/PWA): Eigene Effekte, die vorher nie benutzt wurden, ließen sich ohne Internet nicht laden
- Wortlaut: „1 Schläge“, „1 Spuren“ usw.
- Nicht prüfbar in dieser Umgebung: echter Windows-PC (getestet unter Wine), Plugins von Drittherstellern (getestet mit eigenen Test-Plugins), echtes iPhone (getestet im emulierten Browser)

## Version 1.8 (fertig): Tempowechsel im Song und Studio-Klänge

- **Tempowechsel mitten im Song (Tempo-Spur)**: Rechtsklick ins Lineal → „Tempowechsel hier setzen …“, oder „Tempo ▾“ in der Anzeige (dort auch ±1/±5/±10 BPM, alle Wechsel auf einen Blick, „Alle entfernen“). Die Wechsel stehen als Schilder im Lineal, lassen sich mit der Maus oder dem Finger verschieben (rastet auf Zählzeiten, mit Umschalt auf 16tel) und per Klick ändern oder entfernen
- Das Tempo-Feld zeigt das Tempo an der Abspielposition und läuft beim Abspielen mit; eingetippt ändert es den Abschnitt, in dem die Abspielposition steht
- Alles hält sich an die Tempo-Karte: Wiedergabe, Metronom, Vorzähler, Export und Stems (samplegenau gemessen), Einfrieren, Aufnahme (Audio, MIDI, Drums), Automation, Delay im Takt, VST-Plugins bekommen Tempo und Position an jedem Wechsel, Positionsanzeige in Minuten
- Audio, das dem Songtempo folgt, wird an jedem Tempowechsel neu gedehnt (Tonhöhe bleibt); anderes Audio spielt unverändert
- Taktartwechsel nehmen Tempowechsel mit (sie bleiben im selben Takt). Rückgängig/Wiederholen, Projektdatei, Sicherungen
- MIDI: Tempowechsel werden beim Import übernommen (wenn die Datei am Songanfang landet) und beim Export geschrieben
- **Neue Klang-Engine für Studio-Klänge**: Stereo, mehrere Anschlagstärken (leise gespielt klingt wirklich anders, nicht nur leiser) und bei Drums wechselnde Aufnahmen pro Schlag (kein „Maschinengewehr“ bei schnellen Hi-Hats). Die Pegel zwischen den Stärken bleiben wie aufgenommen
- **18 neue Studio-Klänge** (zusammen rund 55 MB; geladen wird nur, was ein Song benutzt):
  - Konzertflügel (Yamaha C5, Salamander, 4 Anschlagstärken, alle kleinen Terzen gesampelt)
  - Jazz-Kit Boston (Virtuosity Drums: Nah-, Overhead- und Raummikrofone gemischt, 4 Stärken × 3 Varianten) und Rock-Kit (Karoryfer Big Rusty Drums)
  - Kontrabass gezupft, E-Bass (Fender Jazz Bass), Jazzgitarre (Gretsch), Altsaxofon, Baritonsaxofon von 1926
  - Orchester (VSCO 2): Streicher-Ensemble aus Celli, Bratschen und Geigen, Streicher Pizzicato, Waldhorn, Trompete, Posaune, Querflöte, Klarinette, Oboe, Fagott, Konzertharfe
- Neue Vorlagen „Jazz-Combo“ und „Orchester“; „Songwriter“ und „Klavier“ nutzen jetzt die Studio-Klänge. In der Bibliothek stehen die Studio-Kits ganz oben
- Lint-Warnungen aufgeräumt (0 Fehler, 0 Warnungen)
- Korrektur: Eine Projektdatei mit unvollständigen Effekt- oder EQ-Einstellungen ließ den Export und die Wiedergabe abstürzen; fehlende Werte werden jetzt beim Öffnen ergänzt
- Neue Tests: `tests/tempo.js` (Tempowechsel samplegenau, Lineal, Abspielen, MIDI, gedehntes Audio), `tests/sounds.js` (Lautheit und Anschlagstufen jedes Klangs), `tests/templates.js` (alle Vorlagen)
- Grenzen: Tempowechsel springen (keine allmählichen Übergänge/Rampen). Audio, das nicht dem Songtempo folgt, behält seine Länge in Sekunden; nach einem Tempowechsel kann es deshalb früher enden oder abgeschnitten werden (wie bisher bei einer Tempoänderung)

## Version 1.9 (fertig): Alle bestehenden Klänge in besserer Qualität

- **101 General-MIDI-Klänge** (E-Pianos, Orgeln, Gitarren, Bässe, Streicher, Bläser, Flächen, Leads, Effekte …) werden jetzt direkt aus der Original-Soundfont FluidR3_GM gerendert (verlustfrei, `fluidsynth`, ohne Hall/Chorus) statt aus MP3s mit 36 kbit/s, die bisher noch einmal auf 56 kbit/s mono umkodiert wurden. 44 davon sind jetzt echt Stereo; Tasten, Gitarren, Bässe, Mallets und Bläser haben zwei Anschlagstufen (mezzo/forte); gesampelt alle 3 Halbtöne (Flächen und Leads alle 4) statt alle 4
- **tonejs-Instrumente** (Flügel, Cello, Geige, Horn …) aus den WAV-Originalen statt aus MP3, doppelt so viele Töne (alle 2 Halbtöne, soweit vorhanden), 96 statt 64 kbit/s
- **VCSL-Instrumente** (Kawai- und Steinway-Flügel, Cembalo, Marimba, Vibraphon, Harfe, Orgeln …) in Stereo mit 128 kbit/s und doppelt so vielen Tönen; **VCSL-Kits** in Stereo mit 160 kbit/s
- **Drumcomputer** (TR-808, LinnDrum, RZ-1 …) mit 128 statt 96 kbit/s
- **Synth-Flächen**: Klänge mit gegeneinander verstimmten Oszillatoren (Pad, Streicher, Chor, Supersaw, Honky-Tonk …) klingen jetzt in Stereo; Bässe bleiben mono
- **Gleiche Lautstärke wie vorher**: Jeder Klang wurde alt gegen neu gemessen (LUFS) und angeglichen, bestehende Songs klingen also besser, aber nicht lauter oder leiser
- Alle Klänge zusammen jetzt rund 207 MB (vorher 114 MB). Geladen wird weiterhin nur, was ein Song benutzt; „Alle Sounds offline speichern“ und die Windows-Zip werden entsprechend größer
- Erzeugt mit `node scripts/fetch-hq.js gm | tonejs | vcsl | vcslkits` und `node scripts/fetch-drums.js`

## Version 2.0 (fertig): Klänge gestimmt, gleichmäßig und 34 neue Studioklänge

- **Jeder Ton gemessen und gestimmt**: Von 3.320 messbaren Tönen lagen 424 mehr als 15 Cent neben der Tonhöhe. `scripts/tune-samples.py` misst jeden Ton (Messfehler an künstlichen Tönen unter 1 Cent) und schreibt die Korrektur in die Datei, ohne das Audio neu zu kodieren. Klaviere behalten ihre natürliche Spreizung
- **Gleichmäßige Lautstärke**: Sprünge zwischen Nachbartönen (bis 17 dB) sind ausgeglichen, die Anschlagstufen gehen ohne Loch ineinander über
- **Lange Töne pumpen nicht mehr**: Die Schleife sucht sich die Stelle mit derselben Wellenform und endet, bevor der Spieler aufhört. Tuba: Einbruch von 36 auf 1 dB, Altsaxofon: 2,7 auf 0,3 dB
- **Behobene Fehler aus 1.8**: einzelne Töne von Fagott, Klarinette, Oboe und Streichern lagen auf der falschen Taste; fehlte eine Anschlagstufe an einem Ton, sprang die Lautstärke
- **30 neue Instrumente**: Wurlitzer-E-Piano, Pianet, E-Flügel CP80, FM-Piano, Klavier, leises Klavier, Akkordeon, klassische Gitarre, Westerngitarre, E-Gitarre clean und verzerrt, Ukulele, Banjo, Leier, E-Bass mit Plektrum, weicher E-Bass, Solovioline, Solocello, Cello gezupft, Kontrabass gestrichen, Streicher kurz und Tremolo, Tuba, Sopran- und Tenorsaxofon, Erhu, Steeldrum, Handpan, Pauken, Männerstimme. Das Baritonsaxofon kommt aus einer besseren Quelle
- **4 neue Drumkits**: Pop-Kit, trockenes Studio-Kit, Metal-Kit, Körper-Percussion (je vier Anschlagstärken mit drei Varianten)
- Neue Vorlage „Soul-Band“
- Neuer Test `tests/tuning.js` (Stimmung, Gleichmäßigkeit und Schleifen im fertigen Export); `tests/run-all.sh` läuft jetzt auf vier Spuren gleichzeitig
- Grenzen: gemessen, nicht angehört. Alle Klänge zusammen rund 315 MB (vorher 207); geladen wird nur, was ein Song benutzt

## Grundsatz

Jedes Update bringt auch neue Sounds mit.

## Fahrplan

1. **Als Nächstes**: allmähliche Tempoübergänge (Rampen), Regionen loopen durch Ziehen an der oberen rechten Ecke, mehrere Regionen gleichzeitig auswählen, Test auf einem echten iPhone (bisher nur im emulierten Browser geprüft)

## Starten

- Windows: `SoundGroot-2.0.0-win.zip` entpacken (von der Seite „Releases“ auf GitHub), `Sound Groot.exe` starten
- iPhone/Browser: https://erikos47.github.io/Klangwerk/ öffnen, dann „Zum Home-Bildschirm“
- Entwicklung: `npm install`, dann `npm start`
- Windows-Build: `npm run dist:win`
