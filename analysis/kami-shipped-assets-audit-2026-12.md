# KAMI-Audit der ausgelieferten Icons und Illustrationen

| Feld | Wert |
|---|---|
| Datum | 2026-12-09 |
| Gegenstand | `exports/icons/` (4 Dateien), `exports/illustrations/` (53 Dateien) |
| Quelle | `kamerplanter` @ `548cb76d5` |
| Maßstab | `characters/kami/KAMI-CHARACTER-REFERENCE.md` v1.3 (§2 Anatomie, §3 Palette, §5 Größen, §7 SVG-Regeln, §8 Verbotsliste) |
| Vorgänger | [`kami-illustration-audit-2026-07.md`](kami-illustration-audit-2026-07.md) (Bestand und Lücken, keine Bildqualität) |

## 1. Methode

1. **Technisch:** Jede SVG wurde geparst: Abmessungen, `viewBox`, Generator-Kommentar, Anzahl der Pfade, Füllfarben, Text, Verläufe und eingebettete Rasterbilder. Danach wurde sie mit `cairosvg` auf 512 px gerendert, um Transparenz und Farbe zu messen. Die dominante Topf- und Blattfarbe wurde pro Bild gegen §3.1 gemessen.
2. **Visuell:** Jedes Bild wurde auf Schachbrett-Hintergrund angesehen, die auffälligen Bilder zusätzlich vergrößert. Geprüft wurden Anatomie (§2), Arme (Stil A: dunkelgrüner Strich mit Kugelhand), Gesicht, Komposition (§6) und die Verbotsliste (§8).
3. **Einbindung:** Die Einbindung in `kamerplanter` wurde nachgelesen. Alle Illustrationen werden als URL über `<img src>` eingebunden (`assets/brand/illustrations/index.ts`, `components/common/ErrorIllustration.tsx`).

Nicht geprüft: das Verhalten im Dark Mode, die Lesbarkeit unter 128 px und die tatsächliche Darstellung im Browser.

## 2. Ergebnis in Kürze

- **Keine Datei erfüllt die Referenz v1.3 vollständig.** Die Bilder stammen aus der Zeit vor der verbindlichen Referenz. Sie verwenden vier verschiedene KAMI-Stile, und keiner davon nutzt die Palette oder den Arm-Stil A.
- **Technisch sauber in Bezug auf die Verbotsliste:** kein Text, keine Verläufe, keine eingebetteten Rasterbilder. Die Illustrationen haben echte Transparenz.
- **SVG-Budget überall überschritten:** 69 bis 1302 Pfade bei einem Ziel von < 100. Zusammen 8,6 MB für 53 Illustrationen.
- **Unbrauchbar ohne Neu-Generierung (Schwere „hoch"):** 8 Illustrationen, vor allem der Willkommens-Hero, der auf der Startseite steht.
- **Inhaltlicher Fehler:** `error-500.svg` und `error-502.svg` sind byte-identisch.

| Schwere | Anzahl | Bedeutung |
|---|---|---|
| hoch | 8 | Anatomie- oder Kompositionsfehler, die sichtbar stören; neu generieren |
| mittel | 16 | Fehlender Mund oder Arm oder Stilbruch; beim nächsten Durchgang ersetzen |
| gering | 33 | Nur Palette, Wangen, Schatten oder Pfadanzahl; als Bestand tragbar |

## 3. Querschnittsbefunde (technisch)

| # | Befund | Betroffen | Regel |
|---|---|---|---|
| T-1 | Keine `viewBox`, nur `width`/`height` | alle 54 SVGs | Hygiene; die Skalierung per CSS hängt am Browser. Für feste Pixelgrößen unkritisch, beim Austausch nachholen |
| T-2 | Pfadanzahl 69–1302, Median ≈ 170 | alle SVGs | §7: Bild < 100, KAMI < 25 |
| T-3 | 56–1267 verschiedene Füllfarben, keine davon exakt aus §3.1 (Ausnahme: 1–2 zufällige Treffer in den 512-px-Dateien) | alle SVGs | §7: max. 8–10 Farben; §3.1 |
| T-4 | Uneinheitliche Leinwand: 1024×1024 (32), 512×512 (12), 1200×896 (Fehler-Set), 514×614 (Logo) | alle | Einheitliches Format je Motivgruppe fehlt |
| T-5 | Fehler-Set ohne Generator-Kommentar, stark fragmentierte Pfade (316–1302) | `errors/` | Andere Vektorisierung als VTracer, schwerste Dateien |
| T-6 | Dateigröße 64–350 KB pro Illustration, 8,6 MB gesamt | alle | Ziel nach Bereinigung: < 30 KB |
| T-7 | PWA-Icons RGB ohne Alpha, Hintergrund `#f5f5f5` | `icon-kami-192/512*.png` | Zulässig für PWA. Das maskierbare Icon liegt in der Sicherheitszone (Inhaltsradius 0,377 < 0,40) |
| T-8 | Ausgefranste Umrisse (doppelte, versetzte Outline-Kanten) | 12 Dateien im 512-px-Format | §7 Outline-Konsistenz, „keine Ausfransung" |
| T-9 | `error-500.svg` = `error-502.svg` (SHA-256 identisch) | `errors/` | 502 (Bad Gateway) braucht ein eigenes Motiv |

## 4. Querschnittsbefunde (Charakter)

### 4.1 Vier KAMI-Stile im Bestand

| Stil | Dateien | Topf (gemessen) | Merkmale |
|---|---|---|---|
| **M – Markenzeichen** | Logo, 3 PWA-Icons | `#a86c54`–`#c06c54` | Zwei Blätter, Gesicht auf dem Topf, dünne Arme. Kommt der Referenz am nächsten |
| **F – Feature/Phase 1024** | 15 Features, 16 Phasen, `dashboard-welcome` (32) | `#e4843c`–`#fc903c` (Orange) | Gestreifter Topf, rote Wangen, gelbgrüne Blätter mit variabler Anzahl, Zweig-Arme mit Fingern, Bodenschatten |
| **R – Raue 512er** | `environment`, `ki-assistent`, `ki-diagnose`, `ki-recognition`, `post-harvest`, `propagation`, `ueberwinterung`, `willkommen`, `celebration`, `dashboard-empty`, `empty`, `loading` | `#d87830`–`#f07830` | Ausgefranste Outlines, **11 von 12 ohne Mund**, Arme wachsen oft aus Stiel oder Erde |
| **E – Fehler-Set** | 9 × `error-*` | `#9c603c`–`#b46c54` (Braun) | Zwei hängende Blätter, ausdrucksstarke Gesichter, Arme seitlich am Topf mit Fingern, Bodenlinie |

### 4.2 Abweichungen von der Referenz, die alle Stile betreffen

| # | Befund | Referenz |
|---|---|---|
| C-1 | **Topffarbe:** Kein Bild nutzt `#8d6e63`. Die Features und Phasen sind kräftig orange, das Fehler-Set und das Markenzeichen terrakotta-braun | §3.1 |
| C-2 | **Blattfarbe:** überwiegend gelbgrün (`#84c03c`–`#90cc3c`) statt `#66bb6a` | §3.1 |
| C-3 | **Arme:** Kein Bild hat Stil A (Strich `#1b5e20` mit Kugelhand). Stattdessen Zweig-Arme mit 2–3 Fingern, Fäustlinge oder gar keine Arme | §2.2, §11 |
| C-4 | **Blätter:** In Stil F und R oft 3–8 Blätter an langem, verzweigtem Stiel statt zwei Blättern. Bei den Phasen ist das inhaltlich gewollt (Wachstum), bei Features und Zuständen nicht | §2, §2.1 |
| C-5 | **Rote Wangen** (Rouge-Kreise), nicht in der Palette | §3.1 |
| C-6 | **Bodenschatten** als graue oder grüne Ellipse; bei `germination` fast schwarz und hart | §8 (keine harten Schlagschatten) |
| C-7 | **Fehlender Mund** in 11 Dateien von Stil R | §2, §4 |

Positiv: In allen 57 Bildern sitzt das Gesicht auf dem Topf, nicht auf den Blättern. Der häufigste Generierungsfehler laut §2 kommt im Bestand nicht vor.

## 5. Befunde pro Bild

Schwere: **H** hoch, **M** mittel, **G** gering. Die Querschnittsbefunde T-1 bis T-3 und C-1, C-2, C-5 gelten zusätzlich für jedes Bild und sind nicht wiederholt.

### 5.1 Icons

| Datei | Schwere | Befund |
|---|---|---|
| `logo-kami.svg` | G | Markenzeichen korrekt (Gesicht auf dem Topf, zwei Blätter, winkender Arm). Arme dünn mit Fingern. 394 Pfade, 188 KB für ein Logo |
| `icon-kami-192.png` | G | Sauber, gut lesbar. Arme als dünne Bögen unter Augenhöhe. Fester Hintergrund |
| `icon-kami-512.png` | G | Wie 192. Inhaltsradius 0,418, als `purpose: any` unkritisch |
| `icon-kami-512-maskable.png` | G | Inhalt innerhalb der Sicherheitszone |

### 5.2 Features (22)

| Datei | Stil | Schwere | Befund |
|---|---|---|---|
| `feature-kami-aquaponik.svg` | F | G | Gut lesbar, kurze Arme, Aquarium daneben |
| `feature-kami-calendar.svg` | F | M | Keine Arme; Kalender leer bis auf Farbpunkte; vier Blätter |
| `feature-kami-care.svg` | F | M | Nur ein Arm sichtbar, Gießkanne schwebt ohne Halt, Glocke frei im Raum |
| `feature-kami-dashboard.svg` | F | G | Keine Arme; Staffelei mit Diagramm. Laut Audit 2026-07 (G-16) ein toter Export |
| `feature-kami-environment.svg` | R | **H** | Kein Mund, kleine Augen tief und seitlich versetzt, Topf als flache Schale, ein Arm wächst aus der Erde; das Gerät daneben ist nicht als Klimasensor erkennbar |
| `feature-kami-fertilizer.svg` | F | **H** | Arme als Stummel am Topfboden, wirken wie Füße; Reagenzglas steckt in der Erde; zweite Pflanze ohne Gesicht daneben |
| `feature-kami-glossar.svg` | F | G | Zweig-Arme, leere Sprechblase, Buch, Glühbirne; grüner Bodenfleck |
| `feature-kami-harvest.svg` | F | G | Topf zylindrisch ohne Rand; grüne Finger-Arme; Korb und Glitzer passend |
| `feature-kami-inventree.svg` | F | G | Gut lesbar, winkende Arme, Kiste mit Sack |
| `feature-kami-ipm.svg` | F | M | Wappenschild überdeckt Rand und Stiel; Schraubenschlüssel ohne erkennbare Hand; Käfer gut |
| `feature-kami-ki-assistent.svg` | R | M | Kein Mund; Arme in Ordnung; ausgefranste Outline |
| `feature-kami-ki-diagnose.svg` | R | **H** | Kein Mund, Gesicht ganz unten; Arme wachsen aus der Erde am Stiel hoch; weißer Restfleck hinter der Lupe |
| `feature-kami-ki-recognition.svg` | R | M | Kein Mund, ein Auge zwinkert; Arme setzen am Stiel an |
| `feature-kami-locations.svg` | F | G | KAMI klein im Gewächshaus-Zelt, Zelt-Inneres deckend weiß; mit 69 Pfaden die schlankste Datei |
| `feature-kami-masterdata.svg` | F | M | Nur ein Arm als Stummel; großes Buch dominiert |
| `feature-kami-planting-runs.svg` | F | G | Gut lesbar; kleine Töpfe im Hintergrund |
| `feature-kami-plants.svg` | F | G | Topf als breite Schale; zweite Pflanze (Sukkulente) ohne Gesicht, inhaltlich passend |
| `feature-kami-post-harvest.svg` | R | **H** | Trockenstange stößt oben an den Bildrand (kein Rand); Strich-Reste unter dem Motiv; kein Mund; 724 Pfade |
| `feature-kami-propagation.svg` | R | M | Kein Mund; nur ein Arm; Steckling im Glas gut |
| `feature-kami-tanks.svg` | F | G | Gut lesbar, Arme hoch, Tank mit Wasser |
| `feature-kami-tasks.svg` | F | G | Hält Checkliste mit Fingerhand |
| `feature-kami-ueberwinterung.svg` | R | **H** | Topf im Vliessack, Gesicht halb verdeckt, kein Mund; gestrichelte Ellipse als Vektorisierungsrest; 618 Pfade |

### 5.3 Onboarding (1)

| Datei | Stil | Schwere | Befund |
|---|---|---|---|
| `illustration-kami-willkommen.svg` | R | **H** | Augen mit Querlinie wirken wie eine Sonnenbrille; kein Mund; drei Blätter an langem Stiel; ausgefranst. Als Hero auf der Startseite das sichtbarste Bild (Audit 2026-07, G-03) |

### 5.4 Wachstumsphasen (16)

Einheitlicher Stil F. Mehrere Blätter, Blüten und Früchte sind hier inhaltlich gewollt.

| Datei | Schwere | Befund |
|---|---|---|
| `timeline-kami-phase-climbing.svg` | G | Rankstab, Ranken, Zweig-Arme |
| `timeline-kami-phase-curing.svg` | G | Glas mit Knospen; grüner Bodenfleck |
| `timeline-kami-phase-dormancy.svg` | G | Mütze über der Pflanze, kahle Zweige; liest sich gut als Ruhephase |
| `timeline-kami-phase-drying.svg` | G | Arme sehr klein; Trockenbündel daneben |
| `timeline-kami-phase-flowering.svg` | M | Arme kaum sichtbar; violette Blüten verdecken die Blätter teilweise |
| `timeline-kami-phase-flushing.svg` | G | Wassertropfen unter dem Topf; gut |
| `timeline-kami-phase-germination.svg` | **H** | Fast schwarzer, harter Bodenschatten (§8) |
| `timeline-kami-phase-harvest.svg` | G | Früchte, fröhliches Gesicht, Arme hoch |
| `timeline-kami-phase-juvenile.svg` | G | Große Augen, Arme hoch |
| `timeline-kami-phase-leaf-phase.svg` | G | Zwei große Blätter, Sonne |
| `timeline-kami-phase-mature.svg` | G | Monstera-Blätter |
| `timeline-kami-phase-ripening.svg` | G | Orangefarbene Früchte |
| `timeline-kami-phase-seedling.svg` | G | Arme braun statt grün |
| `timeline-kami-phase-senescence.svg` | G | Welkes Blatt und Laub am Boden, Gesicht neutral |
| `timeline-kami-phase-short-day-induction.svg` | M | Dunkle Haube auf dem Stiel ist nicht deutbar (Lampe? Mütze?); Mond und Sterne passend |
| `timeline-kami-phase-vegetative.svg` | G | Buschig, Augen als dunkelgrüne Ovale |

### 5.5 Zustände (5)

| Datei | Stil | Schwere | Befund |
|---|---|---|---|
| `state-kami-celebration.svg` | R | M | Kein Mund, der Feier-Ausdruck fehlt; Arm wächst aus dem Stiel, die Hand ist ein brauner Klumpen |
| `state-kami-dashboard-empty.svg` | R | M | Kein Mund; neutrales Gesicht |
| `state-kami-dashboard-welcome.svg` | F | G | Bester Zustand im Bestand: geschlossene Lachaugen, offener Mund, Arme hoch |
| `state-kami-empty.svg` | R | M | Kein Mund; Fragezeichen gut; Arme braun; grüner Bodenfleck |
| `state-kami-loading.svg` | R | M | Hand wächst aus dem Stiel und verdeckt ein Auge; Wellenmund wirkt besorgt statt wartend |

### 5.6 Fehlerseiten (9)

Einheitlicher Stil E. Die Gesichter tragen die Stimmung gut (§4). Hauptprobleme sind die Pfadanzahl und die Finger-Arme.

| Datei | Schwere | Befund |
|---|---|---|
| `error-400.svg` | G | Nachdenklich, zerknittertes Blatt mit Fragezeichen; Topf gekippt |
| `error-401.svg` | G | Besorgt vor verschlossener Tür |
| `error-403.svg` | M | Träne, Verbotsschild; 1287 Pfade |
| `error-404.svg` | G | Lupe, verstreute Fragezeichen |
| `error-408.svg` | G | Schläfrig, Sanduhr |
| `error-429.svg` | M | Panisch, Briefflut; 1229 Pfade |
| `error-500.svg` | G | Traurig, beschädigter Server |
| `error-502.svg` | **H** | Identisch mit `error-500.svg` (T-9) |
| `error-503.svg` | M | Bauhelm, Schraubenschlüssel. Der Ausdruck wirkt wütend statt konzentriert; 1302 Pfade |

## 6. Empfehlungen

1. **Neu generieren (Schwere H):** `illustration-kami-willkommen`, `feature-kami-environment`, `feature-kami-ki-diagnose`, `feature-kami-post-harvest`, `feature-kami-ueberwinterung`. Für diese fünf gibt es bereits Render-Jobs in `prompts/_generation-manifest.yaml` (Ziel `sources/illustrations/…`). Die freigegebenen Referenzbilder aus `characters/kami/reference/` sind die Grundlage.
2. **Neue Jobs anlegen:** `feature-kami-fertilizer`, `timeline-kami-phase-germination` und ein eigenes `error-502` haben noch keinen Render-Job.
3. **Stil R vollständig ersetzen:** Alle 12 rauen 512er (davon 11 ohne Mund) über die vorhandenen Jobs neu rendern, auch die mit Schwere M. Für `ki-assistent`, `ki-recognition`, `propagation` und die vier rauen Zustände liegen die Jobs bereits vor.
4. **Palette entscheiden:** Die orange Topffarbe von Stil F prägt 32 Bilder. Die Referenz schreibt `#8d6e63` vor. Mischbestände sehen uneinheitlich aus, sobald neue Bilder dazukommen. Entweder wird der gesamte Stil F schrittweise ersetzt, oder die Palette in §3.1 wird bewusst angepasst.
5. **Export-Hygiene beim Austausch:** `viewBox` setzen, Farben auf die Palette quantisieren (≤ 10), Pfade auf < 100 bringen. Das verkleinert die Dateien um etwa eine Größenordnung.
6. **Fehler-Set:** Die Motive sind gut. Es reicht, die Arme auf Stil A umzustellen und neu zu vektorisieren, wenn T-2 und T-6 angegangen werden.

---

## Nachtrag 2026-12-10: Fehler-Set ersetzt

Die neun `error-*`-Bilder sind durch eine neue Vektorserie ersetzt (`scripts/kami/errors.py`,
Master unter `sources/illustrations/errors/`, Kopie in `exports/illustrations/errors/`). Sie
baut auf dem Grundbild `characters/kami/reference/base/kami-base.svg` auf und erledigt damit
T-5 (fragmentierte Pfade, jetzt 11–17 KB je Datei) und T-9 (502 hat ein eigenes Motiv). Die
Stil-Abweichungen von Gruppe E (Braun statt Terracotta, Finger, Bodenlinie) entfallen ebenfalls.

## Nachtrag 2026-12-10: Feature-Set ersetzt

Die 22 `feature-kami-*`-Bilder sind ebenfalls durch Vektorkompositionen ersetzt
(`scripts/kami/features.py`, Master unter `sources/illustrations/features/`, Kopie in
`exports/illustrations/features/`). Die Stil-Mischung der Gruppen M/F/R innerhalb der Features,
die orangen Toepfe und die Wangenroete entfallen; alle Motive nutzen dasselbe KAMI-Grundbild.
Die FLUX-Jobs fuer Features (G-06 und `feature-fertilizer-light`) sind aus dem Manifest entfernt.

## Nachtrag 2026-12-10: Phasen-Set ersetzt

Die 16 `timeline-kami-phase-*`-Bilder sind durch Vektorkompositionen ersetzt
(`scripts/kami/phases.py`, Master unter `sources/illustrations/phases/`, Kopie in
`exports/illustrations/phases/`). Je Phase ersetzt die Phasenpflanze Stiel und Blaetter des
Grundbilds; Topf, Gesicht und Arme sind in allen 16 Bildern identisch. Die FLUX-Jobs
`phase-drying-light`, `phase-curing-light` und `phase-germination-light` sind entfernt.

## Nachtrag 2026-12-10: States und Onboarding ersetzt

Die fuenf `state-kami-*`-Bilder und `illustration-kami-willkommen.svg` sind ebenfalls durch
Vektorkompositionen ersetzt (`scripts/kami/states.py`). Damit sind alle 53 ausgelieferten
Illustrationen neu aufgebaut. Ein FLUX-Durchgang fuer diese sechs Motive (2026-12-10) wurde
verworfen: weiche Verlaeufe (§8), lachsfarbene statt Terracotta-Toepfe, bei `dashboard-empty`
eine bepflanzte statt leere Anzuchtschale und ein fehlender Arm. Die zugehoerigen FLUX-Jobs sind
aus dem Manifest entfernt.

## Nachtrag 2026-12-10: eine Ablage statt zwei

`sources/illustrations/` ist entfernt. Die Skripte `errors.py`, `features.py`, `phases.py` und
`states.py` schreiben direkt nach `exports/illustrations/`. Die Angaben "Master unter
`sources/illustrations/…`, Kopie in `exports/…`" in den Nachtraegen oben gelten damit nicht mehr.

## Nachtrag 2026-12-11: Fehlerbilder im 3D-Look

Die neun Fehlerbilder sind neu erzeugt, jetzt auf Basis von `kami-base-3d.svg`: mehr Konturen
und Farbstufen, halbtransparente Licht- und Schattenverlaeufe, Kontaktschatten; die Requisiten
tragen dieselbe Auflage. Bewusste Ausnahme von Referenz §8. Groesse je Datei 21–29 KB statt 11–17 KB.

Am selben Tag folgten Features, Phasen, States und Onboarding: Alle 53 Illustrationen nutzen jetzt
den 3D-Look (20–37 KB je Datei). Stehende Requisiten haben Kontaktschatten; die Pflanzen der
Phasen tragen dieselbe Lichtauflage. Damit sieht die Serie wieder einheitlich aus.
