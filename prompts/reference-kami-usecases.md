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

### U1 Usecase Giessen

> **Job:** `ref-usecase-watering` | **Emotion:** Happy (§4.2) | **Ablage:** `characters/kami/reference/usecase/ref-usecase-watering.png`

**Pose:** Graue Gaertnerschuerze um den unteren Topf; haelt Giesskanne, drei Wassertropfen; Armhaltung aus Referenz `ref-pose-point`

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Usecase WATERING: Kami waters: a small watering can tilted forward in Kami's hand, three
water drops falling from the spout. Kami has a Happy expression: leaves pointing straight
upward, large round dot eyes with white highlight glints, small curved upward smile.

Outfit: a simple gray gardening apron #bdbdbd tied around the lower half of the pot, below
the face. Watering can #4fc3f7, water drops #4fc3f7.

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

### U2 Usecase Umtopfen und Anzucht

> **Job:** `ref-usecase-repotting` | **Emotion:** Konzentriert/Fokussiert (§4.2) | **Ablage:** `characters/kami/reference/usecase/ref-usecase-repotting.png`

**Pose:** Graue Gaertnerschuerze um den unteren Topf; Handschaufel mit etwas Erde; Armhaltung aus Referenz `ref-pose-point`

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Usecase REPOTTING: a small hand trowel with a little scoop of soil in Kami's hand, ready to
plant. Kami has a Focused determined expression: leaves upright and slightly tilted forward,
eyes narrowed with concentration, mouth as a tight determined line or with tiny tongue tip
showing.

Outfit: a simple gray gardening apron #bdbdbd around the lower pot, below the face. Trowel
blade #9e9e9e, handle #795548, soil #795548.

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

## Technik

### U3 Usecase Naehrloesung mischen

> **Job:** `ref-usecase-mixing` | **Emotion:** Konzentriert/Fokussiert (§4.2) | **Ablage:** `characters/kami/reference/usecase/ref-usecase-mixing.png`

**Pose:** Schutzbrille mit KLAREN Glaesern (Augen sichtbar); Messbecher mit Naehrloesung; Armhaltung aus Referenz `ref-pose-point`

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Usecase MIXING NUTRIENT SOLUTION: a measuring beaker filled with nutrient solution in Kami's
hand, beside the pot. Kami has a Focused determined expression: leaves upright and slightly
tilted forward, eyes narrowed with concentration, mouth as a tight determined line or with
tiny tongue tip showing.

Outfit: safety goggles, indigo #5c6bc0 frame, clear lenses, eyes visible through them. Plain
beaker #bdbdbd with nutrient solution #4dd0e1.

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

### U5 Usecase KI-Diagnose

> **Job:** `ref-usecase-diagnosis` | **Emotion:** Neugierig/Suchend (§4.2) | **Ablage:** `characters/kami/reference/usecase/ref-usecase-diagnosis.png`

**Pose:** Indigo-Fliege unter dem Topfrand (Kittel/Schuerze erzeugen Menschenarme bzw. verdecken den Mund); Lupe an der Kugelhand, loses Blatt mit Fleck; Armhaltung aus Referenz `ref-pose-point`

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Usecase DIAGNOSIS: the handle of a magnifying glass sits exactly on the round ball hand at
the end of Kami's outstretched arm, beside the pot at eye level; behind the glass floats a
separate small loose leaf #66bb6a with one orange spot #ed6c02. Kami has a Curious searching
expression: leaves tilted slightly forward and sideways, one eye slightly larger than the
other with curiosity, small "oh" mouth or gentle smile.

Outfit: a small indigo bow tie #5c6bc0 on the pot just below the rim, above the eyes.
Magnifying glass handle #9e9e9e, clear glass.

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

### U6 Usecase Labor und Analyse

> **Job:** `ref-usecase-lab` | **Emotion:** Stolz/Zufrieden (§4.2) | **Ablage:** `characters/kami/reference/usecase/ref-usecase-lab.png`

**Pose:** Weisser Laborkittel mit Indigo-Kragen; Reagenzglas hochgehalten, leeres Klemmbrett; Armhaltung aus Referenz `ref-pose-hop`

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Usecase LAB ANALYSIS: a test tube in one of Kami's hands and a small clipboard in the other.
Kami has a Proud content expression: leaves perked upward, eyes slightly narrowed with
confidence, broad satisfied smile.

Outfit: a white lab coat #fafafa wrapped around the pot below the face, indigo collar
#5c6bc0 at the pot rim. Test tube with liquid #4dd0e1, clipboard #bdbdbd with a blank page.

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

## Ernte & Saison

### U7 Usecase Ernte

> **Job:** `ref-usecase-harvest` | **Emotion:** Triumphierend/Feiernd (§4.2) | **Ablage:** `characters/kami/reference/usecase/ref-usecase-harvest.png`

**Pose:** Orangefarbenes Halstuch unter dem Topfrand; Erntekorb mit Fruechten, Gartenschere; Armhaltung aus Referenz `ref-pose-hop`

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Usecase HARVEST: a small basket full of round fruits in one of Kami's hands and garden
shears in the other. Kami has a Triumphant celebrating expression: leaves standing straight
and tall, eyes sparkling with star-shaped white highlights, big confident victory grin.

Outfit: an orange bandana #ffa726 tied just below the pot rim, above the eyes. Basket
#795548, fruits #ffa726, shears #9e9e9e. Two small sparkle stars #fff9c4.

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

### U9 Usecase Sommer

> **Job:** `ref-usecase-summer` | **Emotion:** Gluecklich/Begeistert (§4.2) | **Ablage:** `characters/kami/reference/usecase/ref-usecase-summer.png`

**Pose:** Sonnenhut in der Hand (wie ein Faecher), Sonnenbrille mit klaren Glaesern; Sonnenakzent; Armhaltung aus Referenz `ref-pose-point`

```
A cute comic-style mascot character reference image for a plant management app, square 1:1 format.

Usecase SUMMER: Kami enjoys the sun; the brim of a small straw sun hat #ffb74d sits exactly
on the round ball hand at the end of Kami's outstretched arm, beside the pot at eye level.
Kami has a Joyful delighted expression: leaves spread outward energetically, eyes closed in
happy anime-style crescents (^^), wide open bright smile.

Small orange sunglasses #ffb74d with clear lenses on the face, eyes visible. A simple sun
shape #ffb74d in a top corner.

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

## Nachbearbeitung / Freigabe

1. `task kami:generate -- --only '^ref-turnaround-front$'` → Review → freigegebenes PNG nach
   `characters/kami/reference/turnaround/ref-turnaround-front.png` kopieren.
2. Danach die restlichen Jobs dieses Dokuments generieren (vorher meldet `render.py` sie als
   `WAIT`), reviewen, freigegebene PNGs unter den angegebenen Ablagepfad legen.
3. Keine Vektorisierung: Referenzbilder bleiben PNG-Master (Eingabe fuer `--ref-image`).
