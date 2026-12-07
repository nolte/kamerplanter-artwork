# Grafik-Prompts: Kami Referenzbilder — Detailanzeige (Usecases)

> **Typ:** reference (Usecase-Ausstattung, Serie) — 9 Motive
> **Erstellt:** 2026-12-06
> **Varianten:** Light (Referenzbilder sind variantenneutral; Dark = Outline-Swap #c8e6c9)
> **Format:** PNG 1024×1024, einfarbig weisser Hintergrund (Referenz-Master, keine Vektorisierung)
> **Generator:** Cloudflare `flux-2-klein-4b` mit `--ref-image` (Manifest-Feld `ref_images:`)
> **Norm:** `characters/kami/KAMI-CHARACTER-REFERENCE.md` §2, §3, §4.2, §5, **§11 Referenzbild-Set**

---

## Kontext

Kami, hergerichtet fuer konkrete Anwendungsfaelle der App: Kostuem/Ausruestung plus
Handrequisiten. Jedes Motiv ist die verbindliche Vorlage, wie Kami in diesem Kontext
ausgestattet wird — spaetere Feature- und State-Illustrationen uebernehmen die Ausstattung von
hier (per `ref_images:`). Es gelten die **Ausstattungsregeln §11.2** der Charakter-Referenz:
Gesicht und Arme bleiben frei, Blaetter werden nie verdeckt, Kopfbedeckung sitzt schraeg auf
dem Topfrand, Farben nur aus §3.3 (+ Kittel-Weiss #fafafa), keine Schrift auf Requisiten.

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

## Pflege

### U1a Usecase Giessen (ohne Arme)

> **Job:** `ref-usecase-watering-armless` | **Emotion:** Happy (§4.2) | **Ablage:** nur `.render/kami/` (Zwischenstufe fuer die gezeichneten Arme)

**Pose:** Graue Gaertnerschuerze; Giesskanne an der Hand, Tropfen aus der Tuelle; OHNE Arme, Requisiten schweben neben dem Topf

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Usecase WATERING: Kami without arms; a small LIGHT-BLUE watering can #4fc3f7 floats beside
the pot on the viewer's right, with a clear gap to the pot, not touching it, at the height
of the pot body, its handle facing the pot and its spout pointing away, three water drops
#4fc3f7 falling from the spout. Kami has a Happy expression: leaves pointing straight
upward, large round dot eyes with white highlight glints, small curved upward smile.

Outfit: a short gray gardening apron #bdbdbd covering only the bottom third of the pot; the
eyes and the smile stay fully visible above it.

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

### U1 Usecase Giessen

> **Job:** `ref-usecase-watering` | **Typ:** gezeichnet (`compose:`) | **Ablage:** `characters/kami/reference/usecase/ref-usecase-watering.png`

**Pose:** Graue Gaertnerschuerze; Giesskanne an der Hand, Tropfen aus der Tuelle; Arme gezeichnet, Haende greifen die Requisiten

```yaml
left:  [[0.1, -0.12], [0.13, -0.32]]
right: reach
```

### U2a Usecase Umtopfen und Anzucht (ohne Arme)

> **Job:** `ref-usecase-repotting-armless` | **Emotion:** Happy (§4.2) | **Ablage:** nur `.render/kami/` (Zwischenstufe fuer die gezeichneten Arme)

**Pose:** Graue Gaertnerschuerze; Handschaufel mit Erde an der Hand; OHNE Arme, Requisiten schweben neben dem Topf

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Usecase REPOTTING: Kami without arms; a small hand trowel floats beside the pot on the
viewer's right, with a clear gap to the pot, not touching it, at the height of the pot body,
lying horizontally: its wooden handle points toward the pot, its blade points away with a
little scoop of soil on it. Kami has a Happy expression: leaves pointing straight upward,
large round dot eyes with white highlight glints, small curved upward smile.

Outfit: a simple gray gardening apron #bdbdbd around the lower pot, below the face. Trowel
blade #9e9e9e, handle #795548, soil #795548.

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

### U2 Usecase Umtopfen und Anzucht

> **Job:** `ref-usecase-repotting` | **Typ:** gezeichnet (`compose:`) | **Ablage:** `characters/kami/reference/usecase/ref-usecase-repotting.png`

**Pose:** Graue Gaertnerschuerze; Handschaufel mit Erde an der Hand; Arme gezeichnet, Haende greifen die Requisiten

```yaml
left:  [[0.1, -0.12], [0.13, -0.32]]
right: reach
```

---

## Technik

### U3a Usecase Naehrloesung mischen (ohne Arme)

> **Job:** `ref-usecase-mixing-armless` | **Emotion:** Neugierig/Suchend (§4.2) | **Ablage:** nur `.render/kami/` (Zwischenstufe fuer die gezeichneten Arme)

**Pose:** Schutzbrille mit klaren Glaesern; Messbecher mit Naehrloesung an der Hand; OHNE Arme, Requisiten schweben neben dem Topf

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Usecase MIXING NUTRIENT SOLUTION: Kami without arms; a plain glass beaker with nutrient
solution #4dd0e1 floats beside the pot on the viewer's right, with a clear gap to the pot,
not touching it, at the height of the pot body. The beaker is blank: no text, no labels, no
numbers. Kami has a Curious searching expression: leaves tilted slightly forward and
sideways, one eye slightly larger than the other with curiosity, small "oh" mouth or gentle
smile.

Outfit: Kami WEARS safety goggles on its face, indigo #5c6bc0 frame, clear lenses over the
eyes, eyes visible through them; the beaker has nothing on it.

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

### U3 Usecase Naehrloesung mischen

> **Job:** `ref-usecase-mixing` | **Typ:** gezeichnet (`compose:`) | **Ablage:** `characters/kami/reference/usecase/ref-usecase-mixing.png`

**Pose:** Schutzbrille mit klaren Glaesern; Messbecher mit Naehrloesung an der Hand; Arme gezeichnet, Haende greifen die Requisiten

```yaml
left:  [[0.1, -0.12], [0.13, -0.32]]
right: reach
```

### U4 Usecase Messen pH EC

> **Job:** `ref-usecase-measuring` | **Emotion:** Skeptisch/Nachdenklich (§4.2) | **Ablage:** `characters/kami/reference/usecase/ref-usecase-measuring.png`

**Pose:** Werkzeugguertel um den unteren Topf mit Schraubenschluessel; Messstift mit LEEREM Display; Armhaltung aus Referenz `ref-pose-wave`

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Usecase MEASURING pH/EC: a slim measuring pen stuck to the round ball hand of Kami's raised
arm. Kami has a Skeptical thinking expression: leaves asymmetric (one perked up, one at
neutral angle), eyes open and alert with one slightly higher than the other, mouth as a
small diagonal line.

Outfit: a tool belt #795548 around the lower pot with a small wrench #9e9e9e. Measuring pen
#bdbdbd with a blank empty display.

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

## Wissenschaft

### U5a Usecase KI-Diagnose (ohne Arme)

> **Job:** `ref-usecase-diagnosis-armless` | **Emotion:** Neugierig/Suchend (§4.2) | **Ablage:** nur `.render/kami/` (Zwischenstufe fuer die gezeichneten Arme)

**Pose:** Weisse Laborschuerze; Lupe rechts, loses Blatt mit Fleck links an den Haenden; OHNE Arme, Requisiten schweben neben dem Topf

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Usecase DIAGNOSIS: Kami without arms; a magnifying glass floats beside the pot on the
viewer's right, with a clear gap to the pot, not touching it, at the height of the pot body,
its handle facing the pot; a small loose leaf #66bb6a with one orange spot #ed6c02 floats on
the viewer's left, with a clear gap to the pot, not touching it, at the height of the pot
body. Kami has a Curious searching expression: leaves tilted slightly forward and sideways,
one eye slightly larger than the other with curiosity, small "oh" mouth or gentle smile.

Outfit: a white lab apron #fafafa with indigo trim #5c6bc0 around the lower pot, below the
face. Magnifying glass handle #9e9e9e, clear glass.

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

### U5 Usecase KI-Diagnose

> **Job:** `ref-usecase-diagnosis` | **Typ:** gezeichnet (`compose:`) | **Ablage:** `characters/kami/reference/usecase/ref-usecase-diagnosis.png`

**Pose:** Weisse Laborschuerze; Lupe rechts, loses Blatt mit Fleck links an den Haenden; Arme gezeichnet, Haende greifen die Requisiten

```yaml
left:  reach
right: reach
```

### U6a Usecase Labor und Analyse (ohne Arme)

> **Job:** `ref-usecase-lab-armless` | **Emotion:** Happy (§4.2) | **Ablage:** nur `.render/kami/` (Zwischenstufe fuer die gezeichneten Arme)

**Pose:** Weisse Laborschuerze; Reagenzglas links, leeres Klemmbrett rechts an den Haenden; OHNE Arme, Requisiten schweben neben dem Topf

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Usecase LAB ANALYSIS: Kami without arms; a test tube with liquid #4dd0e1 floats upright
beside the pot on the viewer's left and a small clipboard #bdbdbd with a blank page floats
on the viewer's right, both with a clear gap to the pot, not touching it, at the height of
the pot body. Kami has a Happy expression: leaves pointing straight upward, large round dot
eyes with white highlight glints, small curved upward smile.

Outfit: a white lab apron #fafafa with indigo trim #5c6bc0 around the lower pot, below the
face.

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

### U6 Usecase Labor und Analyse

> **Job:** `ref-usecase-lab` | **Typ:** gezeichnet (`compose:`) | **Ablage:** `characters/kami/reference/usecase/ref-usecase-lab.png`

**Pose:** Weisse Laborschuerze; Reagenzglas links, leeres Klemmbrett rechts an den Haenden; Arme gezeichnet, Haende greifen die Requisiten

```yaml
left:  reach
right: reach
```

---

## Ernte & Saison

### U7a Usecase Ernte (ohne Arme)

> **Job:** `ref-usecase-harvest-armless` | **Emotion:** Triumphierend/Feiernd (§4.2) | **Ablage:** nur `.render/kami/` (Zwischenstufe fuer die gezeichneten Arme)

**Pose:** Orangefarbenes Halstuch; Erntekorb links, Gartenschere rechts an den Haenden; OHNE Arme, Requisiten schweben neben dem Topf

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Usecase HARVEST: Kami without arms; the pot is terracotta #8d6e63 as always and holds only
soil and the stem. A separate small basket #795548 full of round orange fruits #ffa726
floats beside the pot on the viewer's left and garden shears #9e9e9e float on the viewer's
right, both with a clear gap to the pot, not touching it, at the height of the pot body.
Kami has a Triumphant celebrating expression: leaves standing straight and tall, eyes
sparkling with star-shaped white highlights, big confident victory grin.

Outfit: an orange bandana #ffa726 tied just below the pot rim, above the eyes.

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

### U7 Usecase Ernte

> **Job:** `ref-usecase-harvest` | **Typ:** gezeichnet (`compose:`) | **Ablage:** `characters/kami/reference/usecase/ref-usecase-harvest.png`

**Pose:** Orangefarbenes Halstuch; Erntekorb links, Gartenschere rechts an den Haenden; Arme gezeichnet, Haende greifen die Requisiten

```yaml
left:  reach
right: reach
```

### U8 Usecase Ueberwinterung

> **Job:** `ref-usecase-winter` | **Emotion:** Friedlich/Geniesserisch (§4.2) | **Ablage:** `characters/kami/reference/usecase/ref-usecase-winter.png`

**Pose:** Schmaler Schal am Topfrand (Augen und Arme frei), Blaetter frei; drei Schneeflocken; Armhaltung aus Referenz `ref-pose-rest`

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Usecase OVERWINTERING: Kami is cozy and warm in the cold. Kami has a Peaceful serene
expression: leaves relaxed and gently spread outward, eyes half-closed in a dreamy content
manner, soft gentle smile.

Outfit: a narrow indigo scarf #5c6bc0 tied around the pot just below the rim, above the
eyes, one short end hanging; face and both arms stay free. Three simple snowflake shapes
#4fc3f7 around Kami.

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

### U9a Usecase Sommer (ohne Arme)

> **Job:** `ref-usecase-summer-armless` | **Emotion:** Gluecklich/Begeistert (§4.2) | **Ablage:** nur `.render/kami/` (Zwischenstufe fuer die gezeichneten Arme)

**Pose:** Sonnenbrille mit klaren Glaesern; Sonnenhut an der Hand, Sonnenakzent; OHNE Arme, Requisiten schweben neben dem Topf

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Usecase SUMMER: Kami without arms; a small straw sun hat #ffb74d floats beside the pot on
the viewer's right, with a clear gap to the pot, not touching it, at the height of the pot
body. A simple sun shape #ffb74d in a top corner. Kami has a Joyful delighted expression:
leaves spread outward energetically, eyes closed in happy anime-style crescents (^^), wide
open bright smile.

Small orange sunglasses #ffb74d with clear lenses on the face, eyes visible.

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

### U9 Usecase Sommer

> **Job:** `ref-usecase-summer` | **Typ:** gezeichnet (`compose:`) | **Ablage:** `characters/kami/reference/usecase/ref-usecase-summer.png`

**Pose:** Sonnenbrille mit klaren Glaesern; Sonnenhut an der Hand, Sonnenakzent; Arme gezeichnet, Haende greifen die Requisiten

```yaml
left:  [[0.1, -0.12], [0.13, -0.32]]
right: reach
```

---

## Nachbearbeitung / Freigabe

1. `task kami:generate -- --only '^ref-turnaround-front$'` → Review → freigegebenes PNG nach
   `characters/kami/reference/turnaround/ref-turnaround-front.png` kopieren.
2. Danach die restlichen Jobs dieses Dokuments generieren (vorher meldet `render.py` sie als
   `WAIT`), reviewen, freigegebene PNGs unter den angegebenen Ablagepfad legen.
3. Keine Vektorisierung: Referenzbilder bleiben PNG-Master (Eingabe fuer `--ref-image`).
