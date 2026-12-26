---
title: Kami character reference
audience: [user, contributor]
content_mode: reference
track: developer-docs
last_updated: 2026-12-26
---

# Kami character reference

A summary of the binding rules for drawing Kami. The authoritative text is the German [`KAMI-CHARACTER-REFERENCE.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/characters/kami/KAMI-CHARACTER-REFERENCE.md); section numbers below refer to it.

<img src="https://raw.githubusercontent.com/nolte/kamerplanter-artwork/develop/characters/kami/reference/base/kami-base.svg" width="220" alt="Kami, the base drawing">

## Identity

Kami is a friendly terracotta flower pot with a face; a seedling with two leaves grows out of it. The guiding theme is "nature meets technology": a modern flat comic style, playful yet professional.

## Anatomy (§2)

| Part | Rule |
|---|---|
| Face | two round eyes with glints and a small smile, **on the pot** |
| Arms | two thick dark-green strokes with a round ball hand, attached to the pot |
| Leaves | plain foliage with a central vein — **never a face on the leaves** |
| Proportions | leaves about 45 %, stem 10–15 %, pot 35–40 % of the total height |
| Construction | simple geometric shapes, below 25 paths per SVG at full detail |

A face on the leaves is the most common generation error.

## Body palette (§3.1)

| Element | Hex |
|---|---|
| Leaves base / highlight / shadow | `#66bb6a` / `#98ee99` / `#2e7d32` |
| Stem | `#43a047` |
| Pot base / decor stripe / shadow | `#8d6e63` / `#a1887f` / `#6d4c41` |
| Soil | `#795548` |

## Outline (§3.2)

| Mode | Hex |
|---|---|
| Light | `#1b5e20` |
| Dark | `#c8e6c9` |

Outlines are always dark or light green. Pure black appears only in the monochrome variant.

## Accent colours (§3.3)

Reserved for props and context, never for Kami's body.

| Role | Hex |
|---|---|
| Water, irrigation | `#4fc3f7` |
| Nutrient solution | `#4dd0e1` |
| Sunlight | `#ffb74d` |
| Warning | `#ed6c02` |
| Error, pests | `#d32f2f` |
| Indigo, technology | `#5c6bc0` |
| Bloom | `#ab47bc` |
| Harvest, gold | `#ffa726` |
| Neutral grey / dark grey | `#bdbdbd` / `#9e9e9e` |
| Warm brown | `#795548` |

## Emotions (§4.2, §10)

Mood is carried by leaf pose, eyes, mouth, and arms.

| Emotion | Typical use |
|---|---|
| Happy | default, profile image, neutral states |
| Proud / content | fill level 60 %, correct values, confirmation |
| Joyful / delighted | fill level 80 %, good progress |
| Triumphant / celebrating | fill level 100 %, harvest, phase change |
| Worried / uncertain | fill level 20 %, unclear status, warning |
| Skeptical / thinking | fill level 40 %, search, analysis |
| Panicked / alarmed | fill level 0 %, critical error |
| Sad / disappointed | error, connection problem, failed action |
| Focused / determined | mixing, precise work |
| Curious / searching | empty lists, empty state, loading |
| Welcoming / inviting | onboarding, login, first use |
| Peaceful / serene | flowering phase, calm scene |
| Energetic / powerful | vegetative phase, optimal state |

## Size levels (§5)

Icons are not scaled down; each size has its own level of detail.

| Size | Detail | Paths |
|---|---|---|
| 512 px and up | full detail | about 25 |
| 256 px | reduced highlights and shadows, soil as a line | about 18 |
| 128 px | single-colour fills, eyes as dots, mouth as a line | about 12 |
| 64 px | silhouettes, two dots for eyes, no mouth, no arms | about 8 |
| 32 px | basic shape only: two leaves and a trapezoid pot | about 5 |

## Avoid list (§8)

- photorealism, 3D rendering, realistic textures
- gradient fills and hard drop shadows
- text, letters, numbers, labels, watermarks
- black outlines
- complex backgrounds or scenery
- generic clip-art or childish cartoon style
- elements thinner than 3 px
- more than 10 distinct colours per image

The composed SVG series use a soft 3D look as a documented exception; see [Compose illustrations](../guides/compose-illustrations.md).

## Reference image set (§11)

Approved master images live under [`characters/kami/reference/`](https://github.com/nolte/kamerplanter-artwork/tree/develop/characters/kami/reference):

| Folder | Content |
|---|---|
| `base/` | hand-drawn vector base and its variants |
| `turnaround/` | views from several sides |
| `pose/` | action poses with drawn arms |
| `emotion/` | one image per emotion |
| `size/` | the five size levels |
| `leaves/` | leaf poses, leaf outlines, wilting stages |
| `usecase/` | outfits and props per use case |

## Sources

- [`characters/kami/KAMI-CHARACTER-REFERENCE.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/characters/kami/KAMI-CHARACTER-REFERENCE.md)
- [`style/design-guide.md`](https://github.com/nolte/kamerplanter-artwork/blob/develop/style/design-guide.md)
