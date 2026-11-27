---
title: Theme and Fonts
tags: [design, theme, fonts]
status: evergreen
difficulty: beginner
date: 2026-11-05
cssclasses: [lab-note]
---

# 🎨 Theme, Fonts and Reading Comfort

The look is a **calibrated instrument**: graphite surfaces, cyan traces, amber for the thing about to bite. Calm enough to read for an hour.

## Theme

Keep **AnuPpuccin** — already installed. It gives Style Settings colour control and does not fight the snippet. **Minimal** is the fallback if AnuPpuccin updates break.

| Setting | Value |
|---|---|
| Base theme | Dark (System for daytime) |
| Accent | `#0e7490` |
| Text / interface font | Inter |
| Monospace | JetBrains Mono |
| Base size | 17 px |
| Line width | 46 rem (snippet) |
| Inline title | on |

> [!tip] Install fonts first
> Inter and JetBrains Mono are on Google Fonts. Without them Obsidian falls back to the system stack — readable, less precise.

## Why

Inter's tall x-height survives dense register tables. JetBrains Mono separates `0/O` and `1/l`, which matters when a pin number is the whole answer.

```mermaid
flowchart LR
    A[Inter 17px] --> B[prose + headings]
    C[JetBrains Mono] --> D[code + registers]
    B --> E[46rem measure]
    D --> E
```

> [!warning] Do not shrink below 16 px
> The vault is table-heavy. Smaller type turns a datasheet excerpt into fog.

## Style Settings

`Settings → Style Settings → AnuPpuccin`: set accent to `#0e7490`, callout radius 12 px, disable heavy shadows. Leave layout to the snippet.

## Key Takeaways

- AnuPpuccin plus the snippet.
- Inter for prose, JetBrains Mono for code.
- 17 px, 46 rem.
- Install fonts before switching.
- Style Settings for colour, snippet for structure.

> [!question] Self-test
> 1. Which theme?
> 2. Which font for registers?
> 3. What line width?
> 4. Where do colour tweaks go?
> 5. Why not below 16 px?
