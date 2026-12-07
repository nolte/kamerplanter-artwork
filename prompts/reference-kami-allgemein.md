# Grafik-Prompts: Kami Referenzbilder — Allgemeine Darstellung

> **Typ:** reference (Model-Sheet, Serie) — 30 Motive
> **Erstellt:** 2026-12-06
> **Varianten:** Light (Referenzbilder sind variantenneutral; Dark = Outline-Swap #c8e6c9)
> **Format:** PNG 1024×1024, einfarbig weisser Hintergrund (Referenz-Master, keine Vektorisierung)
> **Generator:** Cloudflare `flux-2-klein-4b` mit `--ref-image` (Manifest-Feld `ref_images:`)
> **Norm:** `characters/kami/KAMI-CHARACTER-REFERENCE.md` §2, §3, §4.2, §5, **§11 Referenzbild-Set**

---

## Kontext

Kanonische Darstellung von Kami in unterschiedlichen Positionen. Das Set ergaenzt die
textuelle Charakter-Referenz um ein visuelles Model-Sheet und dient als `--ref-image`-Eingabe
fuer spaetere Generierungen (siehe Referenz §11). Alle Motive zeigen Kami **allein**, ohne
Requisiten (Ausnahme: neutrale Kiste in P3) und ohne Kostuem — Ausstattung fuer Usecases steht
in `reference-kami-usecases.md`.

Kami hat **keine Beine**: Fortbewegung wird als Huepfen (P4) oder Kippeln (P7) dargestellt.

---

## Gemeinsamer Stil-Block

```
STIL: Flat-Vector Comic, professional, Character-Model-Sheet; Outlines 2.5px aussen /
1.5px innen, dunkelgruen #1b5e20; flaechige Farben, keine Gradienten; Quadrat 1:1,
Padding 12%; einfarbig weisser Hintergrund; Kami allein (keine Szene).

KAMI-FARBEN (immer identisch):
- Blaetter #66bb6a (Highlight #98ee99, Schatten #2e7d32), Stiel #43a047
- Topf #8d6e63 (Streifen #a1887f, Schatten #6d4c41), Erde #795548
- Augen schwarz mit weissem Glanzpunkt, Mund #1b5e20

REFERENZ-KETTE (§11.3):
- T1 Turnaround frontal  <- brand/logo@2x.png
- alle anderen Motive    <- brand/logo@2x.png + T1 (freigegeben)
```

---

## 0. Basis ohne Arme

Neutrale Referenz OHNE Arme (§11.3): Eingabe fuer alle Motive, deren Arme posiert werden (Aktionsposen, Emotionen, Usecases), damit das Modell keine haengenden Referenz-Arme kopiert.

### B0 Basis ohne Arme

> **Job:** `ref-base-armless` | **Emotion:** Happy (§4.2) | **Ablage:** `characters/kami/reference/base/ref-base-armless.png`

**Pose:** Frontal, symmetrisch, OHNE Arme und Haende; Gesicht auf dem Topf

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Character base reference, FRONT VIEW WITHOUT ARMS: a terracotta flower pot with a face,
standing upright and symmetric facing the viewer. Two round black eyes with white glints and
a small smile sit on the upper front of the pot body, below the rim. The pot sides are
smooth with nothing attached. Two plain green leaves on a thin stem grow out of the soil.
Kami has a Happy expression: leaves pointing straight upward, large round dot eyes with
white highlight glints, small curved upward smile.

Anatomy check: NO arms and NO hands at all, the pot sides are smooth and plain. No legs, no
feet. Only two leaves. Nothing below the pot, no ground, no cast shadow.

Kami: leaves #66bb6a (highlight #98ee99, shadow #2e7d32), stem #43a047, pot #8d6e63
(stripe #a1887f, shadow #6d4c41), soil #795548. Eyes black with white highlight glints,
mouth #1b5e20.

Outlines: dark green #1b5e20, 2.5px outer, 1.5px inner, rounded line caps.
Character only, centered on a plain flat white background, square 1:1, padding 12%.

Style: flat vector character model sheet, solid colors, soft inner shading, clean shapes,
every element at least 3px. Same design and proportions as the reference image.

Avoid: text, numbers, letters, gradients, photorealism, 3D rendering, black outlines,
hard drop shadows, complex backgrounds, elements smaller than 3px, anti-aliasing artifacts.
```

---

## A. Turnaround (Ansichten)

Neutraler Happy-Ausdruck, Arme locker. Gleiche Groesse und Grundlinie in allen fuenf Ansichten.

### T1 Turnaround frontal

> **Job:** `ref-turnaround-front` | **Emotion:** Happy (§4.2) | **Ablage:** `characters/kami/reference/turnaround/ref-turnaround-front.png`

**Pose:** Frontalansicht, symmetrisch, Arme locker seitlich

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Character turnaround, FRONT VIEW: Kami stands upright and perfectly symmetric, facing the
viewer directly. Kami has a Happy expression: leaves pointing straight upward, large round
dot eyes with white highlight glints, small curved upward smile. Arms relaxed at sides.

Arm style, same in every image: EXACTLY TWO arms, each one thick dark-green #1b5e20 stroke
ending in a small round ball hand. NO fingers, NO mittens, no filled tubes. Arms grow from
the pot sides at eye level; only the stem grows from the soil. The reference has no arms on
purpose: add exactly these two. Only two leaves. No legs, feet, ground, shadow or blush.

Kami: leaves #66bb6a (highlight #98ee99, shadow #2e7d32), stem #43a047, pot #8d6e63
(stripe #a1887f, shadow #6d4c41), soil #795548. Eyes black with white highlight glints,
mouth #1b5e20.

Outlines: dark green #1b5e20, 2.5px outer, 1.5px inner, rounded line caps.
Character only, centered on a plain flat white background, square 1:1, padding 12%.

Style: flat vector character model sheet, solid colors, soft inner shading, clean shapes,
every element at least 3px. Same design and proportions as the reference image.

Avoid: text, numbers, letters, gradients, photorealism, 3D rendering, black outlines,
hard drop shadows, complex backgrounds, elements smaller than 3px, anti-aliasing artifacts.
```

### T2 Turnaround Dreiviertel links

> **Job:** `ref-turnaround-three-quarter-left` | **Emotion:** Happy (§4.2) | **Ablage:** `characters/kami/reference/turnaround/ref-turnaround-three-quarter-left.png`

**Pose:** 3/4-Ansicht nach links gedreht (45°), ferner Arm teilweise verdeckt

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Character turnaround, THREE-QUARTER VIEW: Kami is turned 45 degrees toward the viewer's
left; the face on the pot shifts toward the left side of the pot and the far arm is partly
hidden behind the pot. Kami has a Happy expression: leaves pointing straight upward, large
round dot eyes with white highlight glints, small curved upward smile. Arms relaxed at
sides.

Arm style, same in every image: EXACTLY TWO arms, each one thick dark-green #1b5e20 stroke
ending in a small round ball hand. NO fingers, NO mittens, no filled tubes. Arms grow from
the pot sides at eye level; only the stem grows from the soil. The reference has no arms on
purpose: add exactly these two. Only two leaves. No legs, feet, ground, shadow or blush.

Kami: leaves #66bb6a (highlight #98ee99, shadow #2e7d32), stem #43a047, pot #8d6e63
(stripe #a1887f, shadow #6d4c41), soil #795548. Eyes black with white highlight glints,
mouth #1b5e20.

Outlines: dark green #1b5e20, 2.5px outer, 1.5px inner, rounded line caps.
Character only, centered on a plain flat white background, square 1:1, padding 12%.

Style: flat vector character model sheet, solid colors, soft inner shading, clean shapes,
every element at least 3px. Same design and proportions as the reference image.

Avoid: text, numbers, letters, gradients, photorealism, 3D rendering, black outlines,
hard drop shadows, complex backgrounds, elements smaller than 3px, anti-aliasing artifacts.
```

### T3 Turnaround Dreiviertel rechts

> **Job:** `ref-turnaround-three-quarter-right` | **Emotion:** Happy (§4.2) | **Ablage:** `characters/kami/reference/turnaround/ref-turnaround-three-quarter-right.png`

**Pose:** 3/4-Ansicht nach rechts gedreht (45°), ferner Arm teilweise verdeckt

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Character turnaround, THREE-QUARTER VIEW: Kami is turned 45 degrees toward the viewer's
right; the face on the pot shifts toward the right side of the pot and the far arm is partly
hidden behind the pot. Kami has a Happy expression: leaves pointing straight upward, large
round dot eyes with white highlight glints, small curved upward smile. Arms relaxed at
sides.

Arm style, same in every image: EXACTLY TWO arms, each one thick dark-green #1b5e20 stroke
ending in a small round ball hand. NO fingers, NO mittens, no filled tubes. Arms grow from
the pot sides at eye level; only the stem grows from the soil. The reference has no arms on
purpose: add exactly these two. Only two leaves. No legs, feet, ground, shadow or blush.

Kami: leaves #66bb6a (highlight #98ee99, shadow #2e7d32), stem #43a047, pot #8d6e63
(stripe #a1887f, shadow #6d4c41), soil #795548. Eyes black with white highlight glints,
mouth #1b5e20.

Outlines: dark green #1b5e20, 2.5px outer, 1.5px inner, rounded line caps.
Character only, centered on a plain flat white background, square 1:1, padding 12%.

Style: flat vector character model sheet, solid colors, soft inner shading, clean shapes,
every element at least 3px. Same design and proportions as the reference image.

Avoid: text, numbers, letters, gradients, photorealism, 3D rendering, black outlines,
hard drop shadows, complex backgrounds, elements smaller than 3px, anti-aliasing artifacts.
```

### T4 Turnaround Profil

> **Job:** `ref-turnaround-profile` | **Emotion:** Happy (§4.2) | **Ablage:** `characters/kami/reference/turnaround/ref-turnaround-profile.png`

**Pose:** Seitenprofil nach links, ein Auge + Laecheln am vorderen Topfrand, ein Arm sichtbar

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Character turnaround, SIDE PROFILE facing left: the pot is seen from the side as a tapered
trapezoid, one eye and the smile sit near the front edge of the pot, one arm is visible, the
two leaves overlap in side view. Kami has a Happy expression: leaves pointing straight
upward, large round dot eyes with white highlight glints, small curved upward smile. Arms
relaxed at sides.

Arm style, same in every image: EXACTLY TWO arms, each one thick dark-green #1b5e20 stroke
ending in a small round ball hand. NO fingers, NO mittens, no filled tubes. Arms grow from
the pot sides at eye level; only the stem grows from the soil. The reference has no arms on
purpose: add exactly these two. Only two leaves. No legs, feet, ground, shadow or blush.

Kami: leaves #66bb6a (highlight #98ee99, shadow #2e7d32), stem #43a047, pot #8d6e63
(stripe #a1887f, shadow #6d4c41), soil #795548. Eyes black with white highlight glints,
mouth #1b5e20.

Outlines: dark green #1b5e20, 2.5px outer, 1.5px inner, rounded line caps.
Character only, centered on a plain flat white background, square 1:1, padding 12%.

Style: flat vector character model sheet, solid colors, soft inner shading, clean shapes,
every element at least 3px. Same design and proportions as the reference image.

Avoid: text, numbers, letters, gradients, photorealism, 3D rendering, black outlines,
hard drop shadows, complex backgrounds, elements smaller than 3px, anti-aliasing artifacts.
```

### T5 Turnaround Rueckansicht

> **Job:** `ref-turnaround-back` | **Emotion:** Happy (§4.2) | **Ablage:** `characters/kami/reference/turnaround/ref-turnaround-back.png`

**Pose:** Rueckansicht: Topfrueckseite mit Streifenbaendern, KEIN Gesicht sichtbar, beide Arme seitlich

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Character turnaround, BACK VIEW seen from directly behind: the back of the pot with its
broad stripe bands and no face visible, both leaves seen from behind, both thin arms visible
at the pot sides. Kami has a Happy expression: leaves pointing straight upward, large round
dot eyes with white highlight glints, small curved upward smile. Arms relaxed at sides.

Arm style, same in every image: EXACTLY TWO arms, each one thick dark-green #1b5e20 stroke
ending in a small round ball hand. NO fingers, NO mittens, no filled tubes. Arms grow from
the pot sides at eye level; only the stem grows from the soil. The reference has no arms on
purpose: add exactly these two. Only two leaves. No legs, feet, ground, shadow or blush.

Kami: leaves #66bb6a (highlight #98ee99, shadow #2e7d32), stem #43a047, pot #8d6e63
(stripe #a1887f, shadow #6d4c41), soil #795548. Eyes black with white highlight glints,
mouth #1b5e20.

Outlines: dark green #1b5e20, 2.5px outer, 1.5px inner, rounded line caps.
Character only, centered on a plain flat white background, square 1:1, padding 12%.

Style: flat vector character model sheet, solid colors, soft inner shading, clean shapes,
every element at least 3px. Same design and proportions as the reference image.

Avoid: text, numbers, letters, gradients, photorealism, 3D rendering, black outlines,
hard drop shadows, complex backgrounds, elements smaller than 3px, anti-aliasing artifacts.
```

---

## B. Aktionsposen

Aktionsposen werden **nicht generiert, sondern gezeichnet**: `scripts/kami/arms.py` setzt
auf das freigegebene Basisbild B0 (ohne Arme) genau zwei Arme im Stil aus §2.2 (dicker
dunkelgruener Strich mit runder Kugelhand). Grund: FLUX hat in sechs Runden jedes Mal
einen anderen Arm-Stil gemalt (dicke Schlaeuche, Faeustlinge, Menschenhaende) und die Arme
armtragender Referenzen verdoppelt. Gesicht = Basisbild (Happy).

Koordinaten je Arm: Kontrollpunkte einer Bezier-Kurve ab dem Armansatz (Topfseite auf
Augenhoehe), in Einheiten der Topfhoehe; `x` nach aussen (je Seite gespiegelt), `y` nach oben.

### P0 Aktionspose Ruhe

> **Job:** `ref-pose-rest` | **Typ:** gezeichnet (`compose:`) | **Ablage:** `characters/kami/reference/pose/ref-pose-rest.png`

**Pose:** Beide Arm-Linien haengen locker seitlich am Topf (neutrale Referenz mit Armen)

```yaml
left:  [[0.1, -0.12], [0.13, -0.32]]
right: [[0.1, -0.12], [0.13, -0.32]]
```

### P1 Aktionspose Winken

> **Job:** `ref-pose-wave` | **Typ:** gezeichnet (`compose:`) | **Ablage:** `characters/kami/reference/pose/ref-pose-wave.png`

**Pose:** Arm-Linie rechts im Bild schraeg nach aussen-oben gebogen (Winken), Ende neben dem Topfrand; Arm-Linie links haengt locker

```yaml
left:  [[0.1, -0.12], [0.13, -0.32]]
right: [[0.22, 0.02], [0.3, 0.3], [0.24, 0.5]]
```

### P2 Aktionspose Zeigen

> **Job:** `ref-pose-point` | **Typ:** gezeichnet (`compose:`) | **Ablage:** `characters/kami/reference/pose/ref-pose-point.png`

**Pose:** Arm-Linie rechts im Bild waagerecht seitlich ausgestreckt, zeigt auf leeren Raum; Arm-Linie links haengt locker

```yaml
left:  [[0.1, -0.12], [0.13, -0.32]]
right: [[0.18, 0.02], [0.4, 0.03]]
```

### P3 Aktionspose Tragen

> **Job:** `ref-pose-carry` | **Typ:** gezeichnet (`compose:`) | **Zusatz:** Requisit `crate` | **Ablage:** `characters/kami/reference/pose/ref-pose-carry.png`

**Pose:** Beide Arm-Linien biegen sich nach vorn und halten eine kleine Holzkiste vor dem unteren Topf (Gesicht frei)

```yaml
left:  [[0.1, -0.04], [0.05, -0.16], [-0.04, -0.16]]
right: [[0.1, -0.04], [0.05, -0.16], [-0.04, -0.16]]
```

### P4 Aktionspose Huepfen

> **Job:** `ref-pose-hop` | **Typ:** gezeichnet (`compose:`) | **Ablage:** `characters/kami/reference/pose/ref-pose-hop.png`

**Pose:** Freude: beide Arm-Linien V-foermig schraeg nach oben, Enden neben dem Topfrand

```yaml
left:  [[0.18, 0.08], [0.26, 0.38]]
right: [[0.18, 0.08], [0.26, 0.38]]
```

### P5 Aktionspose Strecken

> **Job:** `ref-pose-stretch` | **Typ:** gezeichnet (`compose:`) | **Ablage:** `characters/kami/reference/pose/ref-pose-stretch.png`

**Pose:** T-Pose: beide Arm-Linien waagerecht zur Seite gestreckt, auf Augenhoehe

```yaml
left:  [[0.2, 0.02], [0.42, 0.04]]
right: [[0.2, 0.02], [0.42, 0.04]]
```

### P6 Aktionspose Verbeugen

> **Job:** `ref-pose-bow` | **Typ:** gezeichnet (`compose:`) | **Ablage:** `characters/kami/reference/pose/ref-pose-bow.png`

**Pose:** Hoefliche Geste: beide Arm-Linien kurz nach vorn gebogen, Enden treffen sich vor dem unteren Topf unter dem Mund; Gesicht sichtbar

```yaml
left:  [[0.08, -0.12], [-0.15, -0.24], [-0.38, -0.2]]
right: [[0.08, -0.12], [-0.15, -0.24], [-0.38, -0.2]]
```

### P7 Aktionspose Kippeln

> **Job:** `ref-pose-waddle` | **Typ:** gezeichnet (`compose:`) | **Zusatz:** ganze Figur um 15° gedreht | **Ablage:** `characters/kami/reference/pose/ref-pose-waddle.png`

**Pose:** Ganze Figur ~15° nach links im Bild gekippt, eine Bodenkante angehoben; Arm-Linien gegenlaeufig (eine vorn-oben, eine hinten-unten)

```yaml
left:  [[0.15, -0.05], [0.28, 0.18]]
right: [[0.1, -0.12], [0.13, -0.32]]
```

---

## C. Emotionsblatt

Alle 13 Emotionen aus §4.2, frontal, Fragment **wortgleich** inkl. Armhaltung.

### E01 Emotion Happy

> **Job:** `ref-emotion-happy` | **Emotion:** Happy (§4.2) | **Ablage:** `characters/kami/reference/emotion/ref-emotion-happy.png`

**Pose:** Frontal, Ausdruck nach §4.2 Happy; Armhaltung aus Referenz `ref-pose-rest`

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Emotion sheet entry, FRONT VIEW: Kami stands upright facing the viewer. Kami has a Happy
expression: leaves pointing straight upward, large round dot eyes with white highlight
glints, small curved upward smile.

Keep Kami's two arms exactly as in the reference image, same style and same position. The
hands are plain round balls, no fingers. No other arms or hands. Only two leaves. No legs,
feet, ground or shadow.

Kami: leaves #66bb6a (highlight #98ee99, shadow #2e7d32), stem #43a047, pot #8d6e63
(stripe #a1887f, shadow #6d4c41), soil #795548. Eyes black with white highlight glints,
mouth #1b5e20.

Outlines: dark green #1b5e20, 2.5px outer, 1.5px inner, rounded line caps.
Character only, centered on a plain flat white background, square 1:1, padding 12%.

Style: flat vector character model sheet, solid colors, soft inner shading, clean shapes,
every element at least 3px. Same design and proportions as the reference image.

Avoid: text, numbers, letters, gradients, photorealism, 3D rendering, black outlines,
hard drop shadows, complex backgrounds, elements smaller than 3px, anti-aliasing artifacts.
```

### E02 Emotion Stolz/Zufrieden

> **Job:** `ref-emotion-proud` | **Emotion:** Stolz/Zufrieden (§4.2) | **Ablage:** `characters/kami/reference/emotion/ref-emotion-proud.png`

**Pose:** Frontal, Ausdruck nach §4.2 Stolz/Zufrieden; Armhaltung aus Referenz `ref-pose-wave`

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Emotion sheet entry, FRONT VIEW: Kami stands upright facing the viewer. Kami has a Proud
content expression: leaves perked upward, eyes slightly narrowed with confidence, broad
satisfied smile.

Keep Kami's two arms exactly as in the reference image, same style and same position. The
hands are plain round balls, no fingers. No other arms or hands. Only two leaves. No legs,
feet, ground or shadow.

Kami: leaves #66bb6a (highlight #98ee99, shadow #2e7d32), stem #43a047, pot #8d6e63
(stripe #a1887f, shadow #6d4c41), soil #795548. Eyes black with white highlight glints,
mouth #1b5e20.

Outlines: dark green #1b5e20, 2.5px outer, 1.5px inner, rounded line caps.
Character only, centered on a plain flat white background, square 1:1, padding 12%.

Style: flat vector character model sheet, solid colors, soft inner shading, clean shapes,
every element at least 3px. Same design and proportions as the reference image.

Avoid: text, numbers, letters, gradients, photorealism, 3D rendering, black outlines,
hard drop shadows, complex backgrounds, elements smaller than 3px, anti-aliasing artifacts.
```

### E03 Emotion Gluecklich/Begeistert

> **Job:** `ref-emotion-joyful` | **Emotion:** Gluecklich/Begeistert (§4.2) | **Ablage:** `characters/kami/reference/emotion/ref-emotion-joyful.png`

**Pose:** Frontal, Ausdruck nach §4.2 Gluecklich/Begeistert; Armhaltung aus Referenz `ref-pose-stretch`

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Emotion sheet entry, FRONT VIEW: Kami stands upright facing the viewer. Kami has a Joyful
delighted expression: leaves spread outward energetically, eyes closed in happy anime-style
crescents (^^), wide open bright smile.

Keep Kami's two arms exactly as in the reference image, same style and same position. The
hands are plain round balls, no fingers. No other arms or hands. Only two leaves. No legs,
feet, ground or shadow.

Kami: leaves #66bb6a (highlight #98ee99, shadow #2e7d32), stem #43a047, pot #8d6e63
(stripe #a1887f, shadow #6d4c41), soil #795548. Eyes black with white highlight glints,
mouth #1b5e20.

Outlines: dark green #1b5e20, 2.5px outer, 1.5px inner, rounded line caps.
Character only, centered on a plain flat white background, square 1:1, padding 12%.

Style: flat vector character model sheet, solid colors, soft inner shading, clean shapes,
every element at least 3px. Same design and proportions as the reference image.

Avoid: text, numbers, letters, gradients, photorealism, 3D rendering, black outlines,
hard drop shadows, complex backgrounds, elements smaller than 3px, anti-aliasing artifacts.
```

### E04 Emotion Triumphierend/Feiernd

> **Job:** `ref-emotion-triumphant` | **Emotion:** Triumphierend/Feiernd (§4.2) | **Ablage:** `characters/kami/reference/emotion/ref-emotion-triumphant.png`

**Pose:** Frontal, Ausdruck nach §4.2 Triumphierend/Feiernd; Armhaltung aus Referenz `ref-pose-hop`

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Emotion sheet entry, FRONT VIEW: Kami stands upright facing the viewer. Kami has a
Triumphant celebrating expression: leaves standing straight and tall, eyes sparkling with
star-shaped white highlights, big confident victory grin.

Keep Kami's two arms exactly as in the reference image, same style and same position. The
hands are plain round balls, no fingers. No other arms or hands. Only two leaves. No legs,
feet, ground or shadow.

Kami: leaves #66bb6a (highlight #98ee99, shadow #2e7d32), stem #43a047, pot #8d6e63
(stripe #a1887f, shadow #6d4c41), soil #795548. Eyes black with white highlight glints,
mouth #1b5e20.

Outlines: dark green #1b5e20, 2.5px outer, 1.5px inner, rounded line caps.
Character only, centered on a plain flat white background, square 1:1, padding 12%.

Style: flat vector character model sheet, solid colors, soft inner shading, clean shapes,
every element at least 3px. Same design and proportions as the reference image.

Avoid: text, numbers, letters, gradients, photorealism, 3D rendering, black outlines,
hard drop shadows, complex backgrounds, elements smaller than 3px, anti-aliasing artifacts.
```

### E05 Emotion Besorgt/Unsicher

> **Job:** `ref-emotion-worried` | **Emotion:** Besorgt/Unsicher (§4.2) | **Ablage:** `characters/kami/reference/emotion/ref-emotion-worried.png`

**Pose:** Frontal, Ausdruck nach §4.2 Besorgt/Unsicher; Armhaltung aus Referenz `ref-pose-wave`

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Emotion sheet entry, FRONT VIEW: Kami stands upright facing the viewer. Kami has a Worried
uncertain expression: eyebrows raised and tilted up in the middle like a worried puppy, NOT
angry, big round eyes glancing to the side, mouth a small wavy line, leaves tilted slightly
inward. One small sweat drop #4fc3f7 beside the pot.

Keep Kami's two arms exactly as in the reference image, same style and same position. The
hands are plain round balls, no fingers. No other arms or hands. Only two leaves. No legs,
feet, ground or shadow.

Kami: leaves #66bb6a (highlight #98ee99, shadow #2e7d32), stem #43a047, pot #8d6e63
(stripe #a1887f, shadow #6d4c41), soil #795548. Eyes black with white highlight glints,
mouth #1b5e20.

Outlines: dark green #1b5e20, 2.5px outer, 1.5px inner, rounded line caps.
Character only, centered on a plain flat white background, square 1:1, padding 12%.

Style: flat vector character model sheet, solid colors, soft inner shading, clean shapes,
every element at least 3px. Same design and proportions as the reference image.

Avoid: text, numbers, letters, gradients, photorealism, 3D rendering, black outlines,
hard drop shadows, complex backgrounds, elements smaller than 3px, anti-aliasing artifacts.
```

### E06 Emotion Skeptisch/Nachdenklich

> **Job:** `ref-emotion-skeptical` | **Emotion:** Skeptisch/Nachdenklich (§4.2) | **Ablage:** `characters/kami/reference/emotion/ref-emotion-skeptical.png`

**Pose:** Frontal, Ausdruck nach §4.2 Skeptisch/Nachdenklich; Armhaltung aus Referenz `ref-pose-wave`

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Emotion sheet entry, FRONT VIEW: Kami stands upright facing the viewer. Kami has a Skeptical
thinking expression: leaves asymmetric (one perked up, one at neutral angle), eyes open and
alert with one slightly higher than the other, mouth as a small diagonal line.

Keep Kami's two arms exactly as in the reference image, same style and same position. The
hands are plain round balls, no fingers. No other arms or hands. Only two leaves. No legs,
feet, ground or shadow.

Kami: leaves #66bb6a (highlight #98ee99, shadow #2e7d32), stem #43a047, pot #8d6e63
(stripe #a1887f, shadow #6d4c41), soil #795548. Eyes black with white highlight glints,
mouth #1b5e20.

Outlines: dark green #1b5e20, 2.5px outer, 1.5px inner, rounded line caps.
Character only, centered on a plain flat white background, square 1:1, padding 12%.

Style: flat vector character model sheet, solid colors, soft inner shading, clean shapes,
every element at least 3px. Same design and proportions as the reference image.

Avoid: text, numbers, letters, gradients, photorealism, 3D rendering, black outlines,
hard drop shadows, complex backgrounds, elements smaller than 3px, anti-aliasing artifacts.
```

### E07 Emotion Panisch/Erschrocken

> **Job:** `ref-emotion-panicked` | **Emotion:** Panisch/Erschrocken (§4.2) | **Ablage:** `characters/kami/reference/emotion/ref-emotion-panicked.png`

**Pose:** Frontal, Ausdruck nach §4.2 Panisch/Erschrocken; Armhaltung aus Referenz `ref-pose-hop`

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Emotion sheet entry, FRONT VIEW: Kami stands upright facing the viewer. Kami has a Panicked
alarmed expression: eyes wide and large with shock, mouth a small open circle, the two
leaves bent outward, smooth whole leaves with clean edges. Two tiny sweat drops #4fc3f7
beside the pot rim.

Keep Kami's two arms exactly as in the reference image, same style and same position. The
hands are plain round balls, no fingers. No other arms or hands. Only two leaves. No legs,
feet, ground or shadow.

Kami: leaves #66bb6a (highlight #98ee99, shadow #2e7d32), stem #43a047, pot #8d6e63
(stripe #a1887f, shadow #6d4c41), soil #795548. Eyes black with white highlight glints,
mouth #1b5e20.

Outlines: dark green #1b5e20, 2.5px outer, 1.5px inner, rounded line caps.
Character only, centered on a plain flat white background, square 1:1, padding 12%.

Style: flat vector character model sheet, solid colors, soft inner shading, clean shapes,
every element at least 3px. Same design and proportions as the reference image.

Avoid: text, numbers, letters, gradients, photorealism, 3D rendering, black outlines,
hard drop shadows, complex backgrounds, elements smaller than 3px, anti-aliasing artifacts.
```

### E08 Emotion Traurig/Enttaeuscht

> **Job:** `ref-emotion-sad` | **Emotion:** Traurig/Enttaeuscht (§4.2) | **Ablage:** `characters/kami/reference/emotion/ref-emotion-sad.png`

**Pose:** Frontal, Ausdruck nach §4.2 Traurig/Enttaeuscht; Armhaltung aus Referenz `ref-pose-rest`

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Emotion sheet entry, FRONT VIEW: Kami stands upright facing the viewer. Kami has a Sad
disappointed expression: the two leaves stay as in the reference, only tilted a little
lower; eyebrows slanted sadly, eyes looking down, one small teardrop #4fc3f7 on one cheek,
mouth a clear downward curved frown.

Keep Kami's two arms exactly as in the reference image, same style and same position. The
hands are plain round balls, no fingers. No other arms or hands. Only two leaves. No legs,
feet, ground or shadow.

Kami: leaves #66bb6a (highlight #98ee99, shadow #2e7d32), stem #43a047, pot #8d6e63
(stripe #a1887f, shadow #6d4c41), soil #795548. Eyes black with white highlight glints,
mouth #1b5e20.

Outlines: dark green #1b5e20, 2.5px outer, 1.5px inner, rounded line caps.
Character only, centered on a plain flat white background, square 1:1, padding 12%.

Style: flat vector character model sheet, solid colors, soft inner shading, clean shapes,
every element at least 3px. Same design and proportions as the reference image.

Avoid: text, numbers, letters, gradients, photorealism, 3D rendering, black outlines,
hard drop shadows, complex backgrounds, elements smaller than 3px, anti-aliasing artifacts.
```

### E09 Emotion Konzentriert/Fokussiert

> **Job:** `ref-emotion-focused` | **Emotion:** Konzentriert/Fokussiert (§4.2) | **Ablage:** `characters/kami/reference/emotion/ref-emotion-focused.png`

**Pose:** Frontal, Ausdruck nach §4.2 Konzentriert/Fokussiert; Armhaltung aus Referenz `ref-pose-bow`

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Emotion sheet entry, FRONT VIEW: Kami stands upright facing the viewer. Kami has a Focused
determined expression: leaves upright and slightly tilted forward, eyes narrowed with
concentration, mouth as a tight determined line or with tiny tongue tip showing.

Keep Kami's two arms exactly as in the reference image, same style and same position. The
hands are plain round balls, no fingers. No other arms or hands. Only two leaves. No legs,
feet, ground or shadow.

Kami: leaves #66bb6a (highlight #98ee99, shadow #2e7d32), stem #43a047, pot #8d6e63
(stripe #a1887f, shadow #6d4c41), soil #795548. Eyes black with white highlight glints,
mouth #1b5e20.

Outlines: dark green #1b5e20, 2.5px outer, 1.5px inner, rounded line caps.
Character only, centered on a plain flat white background, square 1:1, padding 12%.

Style: flat vector character model sheet, solid colors, soft inner shading, clean shapes,
every element at least 3px. Same design and proportions as the reference image.

Avoid: text, numbers, letters, gradients, photorealism, 3D rendering, black outlines,
hard drop shadows, complex backgrounds, elements smaller than 3px, anti-aliasing artifacts.
```

### E10 Emotion Neugierig/Suchend

> **Job:** `ref-emotion-curious` | **Emotion:** Neugierig/Suchend (§4.2) | **Ablage:** `characters/kami/reference/emotion/ref-emotion-curious.png`

**Pose:** Frontal, Ausdruck nach §4.2 Neugierig/Suchend; Armhaltung aus Referenz `ref-pose-point`

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Emotion sheet entry, FRONT VIEW: Kami stands upright facing the viewer. Kami has a Curious
searching expression: leaves tilted slightly forward and sideways, one eye slightly larger
than the other with curiosity, small "oh" mouth or gentle smile.

Keep Kami's two arms exactly as in the reference image, same style and same position. The
hands are plain round balls, no fingers. No other arms or hands. Only two leaves. No legs,
feet, ground or shadow.

Kami: leaves #66bb6a (highlight #98ee99, shadow #2e7d32), stem #43a047, pot #8d6e63
(stripe #a1887f, shadow #6d4c41), soil #795548. Eyes black with white highlight glints,
mouth #1b5e20.

Outlines: dark green #1b5e20, 2.5px outer, 1.5px inner, rounded line caps.
Character only, centered on a plain flat white background, square 1:1, padding 12%.

Style: flat vector character model sheet, solid colors, soft inner shading, clean shapes,
every element at least 3px. Same design and proportions as the reference image.

Avoid: text, numbers, letters, gradients, photorealism, 3D rendering, black outlines,
hard drop shadows, complex backgrounds, elements smaller than 3px, anti-aliasing artifacts.
```

### E11 Emotion Einladend/Willkommen

> **Job:** `ref-emotion-welcoming` | **Emotion:** Einladend/Willkommen (§4.2) | **Ablage:** `characters/kami/reference/emotion/ref-emotion-welcoming.png`

**Pose:** Frontal, Ausdruck nach §4.2 Einladend/Willkommen; Armhaltung aus Referenz `ref-pose-wave`

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Emotion sheet entry, FRONT VIEW: Kami stands upright facing the viewer. Kami has a Welcoming
inviting expression: leaves perked upward and lively, large bright wide eyes with highlight
glints, broad warm smile.

Keep Kami's two arms exactly as in the reference image, same style and same position. The
hands are plain round balls, no fingers. No other arms or hands. Only two leaves. No legs,
feet, ground or shadow.

Kami: leaves #66bb6a (highlight #98ee99, shadow #2e7d32), stem #43a047, pot #8d6e63
(stripe #a1887f, shadow #6d4c41), soil #795548. Eyes black with white highlight glints,
mouth #1b5e20.

Outlines: dark green #1b5e20, 2.5px outer, 1.5px inner, rounded line caps.
Character only, centered on a plain flat white background, square 1:1, padding 12%.

Style: flat vector character model sheet, solid colors, soft inner shading, clean shapes,
every element at least 3px. Same design and proportions as the reference image.

Avoid: text, numbers, letters, gradients, photorealism, 3D rendering, black outlines,
hard drop shadows, complex backgrounds, elements smaller than 3px, anti-aliasing artifacts.
```

### E12 Emotion Friedlich/Geniesserisch

> **Job:** `ref-emotion-peaceful` | **Emotion:** Friedlich/Geniesserisch (§4.2) | **Ablage:** `characters/kami/reference/emotion/ref-emotion-peaceful.png`

**Pose:** Frontal, Ausdruck nach §4.2 Friedlich/Geniesserisch; Armhaltung aus Referenz `ref-pose-rest`

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Emotion sheet entry, FRONT VIEW: Kami stands upright facing the viewer. Kami has a Peaceful
serene expression: both eyes CLOSED, drawn as two soft downward-curved lines, rosy calm,
soft gentle smile, leaves relaxed and gently spread outward.

Keep Kami's two arms exactly as in the reference image, same style and same position. The
hands are plain round balls, no fingers. No other arms or hands. Only two leaves. No legs,
feet, ground or shadow.

Kami: leaves #66bb6a (highlight #98ee99, shadow #2e7d32), stem #43a047, pot #8d6e63
(stripe #a1887f, shadow #6d4c41), soil #795548. Eyes black with white highlight glints,
mouth #1b5e20.

Outlines: dark green #1b5e20, 2.5px outer, 1.5px inner, rounded line caps.
Character only, centered on a plain flat white background, square 1:1, padding 12%.

Style: flat vector character model sheet, solid colors, soft inner shading, clean shapes,
every element at least 3px. Same design and proportions as the reference image.

Avoid: text, numbers, letters, gradients, photorealism, 3D rendering, black outlines,
hard drop shadows, complex backgrounds, elements smaller than 3px, anti-aliasing artifacts.
```

### E13 Emotion Energisch/Kraftvoll

> **Job:** `ref-emotion-energetic` | **Emotion:** Energisch/Kraftvoll (§4.2) | **Ablage:** `characters/kami/reference/emotion/ref-emotion-energetic.png`

**Pose:** Frontal, Ausdruck nach §4.2 Energisch/Kraftvoll; Armhaltung aus Referenz `ref-pose-hop`

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Emotion sheet entry, FRONT VIEW: Kami stands upright facing the viewer. Kami has a Energetic
powerful expression: leaves standing upright and taut, eyes wide open and gleaming with
energy, confident broad smile.

Keep Kami's two arms exactly as in the reference image, same style and same position. The
hands are plain round balls, no fingers. No other arms or hands. Only two leaves. No legs,
feet, ground or shadow.

Kami: leaves #66bb6a (highlight #98ee99, shadow #2e7d32), stem #43a047, pot #8d6e63
(stripe #a1887f, shadow #6d4c41), soil #795548. Eyes black with white highlight glints,
mouth #1b5e20.

Outlines: dark green #1b5e20, 2.5px outer, 1.5px inner, rounded line caps.
Character only, centered on a plain flat white background, square 1:1, padding 12%.

Style: flat vector character model sheet, solid colors, soft inner shading, clean shapes,
every element at least 3px. Same design and proportions as the reference image.

Avoid: text, numbers, letters, gradients, photorealism, 3D rendering, black outlines,
hard drop shadows, complex backgrounds, elements smaller than 3px, anti-aliasing artifacts.
```

---

## D. Groessenstufen

Detailstufen aus §5. Generiert wird in 1024px, die Stufe bestimmt den Detailgrad.

### S1 Groessenstufe 512px

> **Job:** `ref-size-512` | **Emotion:** Happy (§4.2) | **Ablage:** `characters/kami/reference/size/ref-size-512.png`

**Pose:** Volle Details: Blatt-Highlights, Topf-Schatten, Dekostreifen, Augen mit Glanzpunkt, Mund, Arme, Erde

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Size level 512px, FULL DETAIL: leaf highlights, pot shading, stripe bands, eyes with glints,
smile, both arms, visible soil. Kami has a Happy expression: leaves pointing straight
upward, large round dot eyes with white highlight glints, small curved upward smile.

Keep Kami's two arms exactly as in the reference image, same style and same position. The
hands are plain round balls, no fingers. No other arms or hands. Only two leaves. No legs,
feet, ground or shadow.

Kami: leaves #66bb6a (highlight #98ee99, shadow #2e7d32), stem #43a047, pot #8d6e63
(stripe #a1887f, shadow #6d4c41), soil #795548. Eyes black with white highlight glints,
mouth #1b5e20.

Outlines: dark green #1b5e20, 2.5px outer, 1.5px inner, rounded line caps.
Character only, centered on a plain flat white background, square 1:1, padding 12%.

Style: flat vector character model sheet, solid colors, soft inner shading, clean shapes,
every element at least 3px. Same design and proportions as the reference image.

Avoid: text, numbers, letters, gradients, photorealism, 3D rendering, black outlines,
hard drop shadows, complex backgrounds, elements smaller than 3px, anti-aliasing artifacts.
```

### S2 Groessenstufe 256px

> **Job:** `ref-size-256` | **Emotion:** Happy (§4.2) | **Ablage:** `characters/kami/reference/size/ref-size-256.png`

**Pose:** Reduziert: ein heller Highlight-Bereich, vereinfachter Schatten, Erde als Linie

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Size level 256px, REDUCED DETAIL: leaf highlight as one single lighter area, simplified pot
shadow, soil as a single line, eyes with glints, smile, both arms. Kami has a Happy
expression: leaves pointing straight upward, large round dot eyes with white highlight
glints, small curved upward smile.

Keep Kami's two arms exactly as in the reference image, same style and same position. The
hands are plain round balls, no fingers. No other arms or hands. Only two leaves. No legs,
feet, ground or shadow.

Kami: leaves #66bb6a (highlight #98ee99, shadow #2e7d32), stem #43a047, pot #8d6e63
(stripe #a1887f, shadow #6d4c41), soil #795548. Eyes black with white highlight glints,
mouth #1b5e20.

Outlines: dark green #1b5e20, 2.5px outer, 1.5px inner, rounded line caps.
Character only, centered on a plain flat white background, square 1:1, padding 12%.

Style: flat vector character model sheet, solid colors, soft inner shading, clean shapes,
every element at least 3px. Same design and proportions as the reference image.

Avoid: text, numbers, letters, gradients, photorealism, 3D rendering, black outlines,
hard drop shadows, complex backgrounds, elements smaller than 3px, anti-aliasing artifacts.
```

### S3 Groessenstufe 128px

> **Job:** `ref-size-128` | **Emotion:** Happy (§4.2) | **Ablage:** `characters/kami/reference/size/ref-size-128.png`

**Pose:** Stark reduziert: Blaetter/Topf einfarbig + ein Streifen, Augen als Punkte, Mund als Linie

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Size level 128px, STRONGLY REDUCED: leaves one flat green #66bb6a, pot one flat #8d6e63 with
one stripe band, eyes as plain dots, mouth as a simple line, short arms. Kami has a Happy
expression: leaves pointing straight upward, large round dot eyes with white highlight
glints, small curved upward smile.

Keep Kami's two arms exactly as in the reference image, same style and same position. The
hands are plain round balls, no fingers. No other arms or hands. Only two leaves. No legs,
feet, ground or shadow.

Kami: leaves #66bb6a (highlight #98ee99, shadow #2e7d32), stem #43a047, pot #8d6e63
(stripe #a1887f, shadow #6d4c41), soil #795548. Eyes black with white highlight glints,
mouth #1b5e20.

Outlines: dark green #1b5e20, 2.5px outer, 1.5px inner, rounded line caps.
Character only, centered on a plain flat white background, square 1:1, padding 12%.

Style: flat vector character model sheet, solid colors, soft inner shading, clean shapes,
every element at least 3px. Same design and proportions as the reference image.

Avoid: text, numbers, letters, gradients, photorealism, 3D rendering, black outlines,
hard drop shadows, complex backgrounds, elements smaller than 3px, anti-aliasing artifacts.
```

### S4 Groessenstufe 64px

> **Job:** `ref-size-64` | **Emotion:** Happy (§4.2) | **Ablage:** `characters/kami/reference/size/ref-size-64.png`

**Pose:** Minimal: Blatt- + Topf-Silhouette, zwei Augenpunkte, KEIN Mund, KEINE Arme

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Size level 64px, MINIMAL app-icon style of a terracotta flower pot with two green leaves on
a stem: bold leaf and pot silhouettes, two eye dots on the pot body, no mouth. Kami has a
simplified friendly look as allowed at this icon size.

Anatomy check: NO arms and NO hands at all, the pot sides are smooth and plain. No legs, no
feet. Only two leaves. Nothing below the pot, no ground, no cast shadow.

Kami: leaves #66bb6a (highlight #98ee99, shadow #2e7d32), stem #43a047, pot #8d6e63
(stripe #a1887f, shadow #6d4c41), soil #795548. Eyes black with white highlight glints,
mouth #1b5e20.

Outlines: dark green #1b5e20, 2.5px outer, 1.5px inner, rounded line caps.
Character only, centered on a plain flat white background, square 1:1, padding 12%.

Style: flat vector character model sheet, solid colors, soft inner shading, clean shapes,
every element at least 3px. Same design and proportions as the reference image.

Avoid: text, numbers, letters, gradients, photorealism, 3D rendering, black outlines,
hard drop shadows, complex backgrounds, elements smaller than 3px, anti-aliasing artifacts.
```

### S5 Groessenstufe 32px

> **Job:** `ref-size-32` | **Emotion:** Happy (§4.2) | **Ablage:** `characters/kami/reference/size/ref-size-32.png`

**Pose:** Nur Grundform: zwei Blaetter + Trapez-Topf, KEINE Gesichtszuege, KEINE Arme

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Size level 32px, BARE SILHOUETTE icon of a terracotta flower pot with two green leaves on a
stem: trapezoid pot and two leaves only, no facial features, no inner details, very bold
outline. Kami has a simplified friendly look as allowed at this icon size.

Anatomy check: NO arms and NO hands at all, the pot sides are smooth and plain. No legs, no
feet. Only two leaves. Nothing below the pot, no ground, no cast shadow.

Kami: leaves #66bb6a (highlight #98ee99, shadow #2e7d32), stem #43a047, pot #8d6e63
(stripe #a1887f, shadow #6d4c41), soil #795548. Eyes black with white highlight glints,
mouth #1b5e20.

Outlines: dark green #1b5e20, 2.5px outer, 1.5px inner, rounded line caps.
Character only, centered on a plain flat white background, square 1:1, padding 12%.

Style: flat vector character model sheet, solid colors, soft inner shading, clean shapes,
every element at least 3px. Same design and proportions as the reference image.

Avoid: text, numbers, letters, gradients, photorealism, 3D rendering, black outlines,
hard drop shadows, complex backgrounds, elements smaller than 3px, anti-aliasing artifacts.
```

---

## Nachbearbeitung / Freigabe

1. `task kami:generate -- --only '^ref-turnaround-front$'` → Review → freigegebenes PNG nach
   `characters/kami/reference/turnaround/ref-turnaround-front.png` kopieren.
2. Danach die restlichen Jobs dieses Dokuments generieren (vorher meldet `render.py` sie als
   `WAIT`), reviewen, freigegebene PNGs unter den angegebenen Ablagepfad legen.
3. Keine Vektorisierung: Referenzbilder bleiben PNG-Master (Eingabe fuer `--ref-image`).
