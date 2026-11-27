---
title: Colour Palettes
tags: [design, palette, accessibility]
status: evergreen
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note, palette]
---

# 🎨 Light and Dark Palettes

An oscilloscope palette: graphite, cyan trace, amber cursor. Both modes clear WCAG AA on body text.

## Dark

| Token | Hex | Use |
|---|---|---|
| `--lab-bg` | `#0c1113` | page |
| `--lab-surface` | `#131a1d` | cards |
| `--lab-ink` | `#e4edf0` | body |
| `--lab-muted` | `#93a3a8` | captions |
| `--lab-accent` | `#22b8cf` | links, trace |
| `--lab-warn` | `#f59f00` | warnings, cursor |
| `--lab-border` | `#233034` | hairlines |

## Light

| Token | Hex | Use |
|---|---|---|
| `--lab-bg` | `#f6f8f8` | page |
| `--lab-surface` | `#ffffff` | cards |
| `--lab-ink` | `#101b1e` | body |
| `--lab-muted` | `#586a6f` | captions |
| `--lab-accent` | `#0e7490` | links, trace |
| `--lab-warn` | `#b45309` | warnings, cursor |
| `--lab-border` | `#d8e2e4` | hairlines |

```mermaid
flowchart LR
    A[bg] --> B[surface]
    B --> C[border]
    A --> D[ink]
    D --> E[accent]
    E --> F[warn]
```

> [!warning] Contrast
> Body ink ≥ 7:1 on background, accent ≥ 4.5:1 on surface. Never amber text on cyan.

> [!tip] Colour-blind safety
> Severity is always spelled: `PASS`, `WARN`, `FAIL`, `SKIP`. Hue is the second signal.

> [!example] Apply
> Put the tokens in `:root` and `body.theme-dark`; `.palette` renders swatches.

## Key Takeaways

- Graphite, cyan, amber.
- AA in both modes.
- Severity always has a word.
- Tokens live in `:root` / `.theme-dark`.
- No amber on cyan.

> [!question] Self-test
> 1. What does cyan signal?
> 2. Body contrast minimum?
> 3. Why words with colour?
> 4. Where do dark tokens live?
> 5. Which pairing is banned?
