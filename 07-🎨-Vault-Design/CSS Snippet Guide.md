---
title: CSS Snippet Guide
tags: [design, css, setup]
status: evergreen
difficulty: advanced
date: 2026-11-05
cssclasses: [lab-note]
---

# 🧱 CSS Snippet — Install and Tune

The snippet is at `.obsidian/snippets/custom.css` and already enabled.

## Enable

1. `Settings → Appearance → CSS snippets`.
2. Refresh if `custom` is missing.
3. Toggle **custom** on.

> [!warning] Exact path
> `<vault>/.obsidian/snippets/custom.css`. Anywhere else is invisible.

## What it styles

| Block | Effect |
|---|---|
| `.vault-hero` | gradient banner, display type |
| `.cards` | surface-card grid |
| `h1`–`h6` | sized, cyan-weighted |
| `.callout` | 12 px radius, soft tint |
| `table` | striped rows, hairline border |
| `a.tag` | pill badge |
| `body` | Inter, 17 px, 46 rem |

```mermaid
flowchart LR
    A[Open snippets folder] --> B[Drop custom.css]
    B --> C[Refresh]
    C --> D[Toggle on]
    D --> E[Verify Home]
```

> [!tip] Cards need Reading view
> The grid targets `.markdown-preview-view`. In Live Preview you get normal prose; switch with `Ctrl/Cmd + E`.

> [!example] Safe edit loop
> One value → reload (`Ctrl/Cmd + R`) → check light and dark → keep a copy.

## Scoping

Rules are scoped to `body`, `.home`, `.cards`, `.lab-note` so the snippet survives being copied to another vault.

## Key Takeaways

- Snippet already enabled.
- Path must be exact.
- Cards render in Reading view.
- One change, then reload.
- Scope every rule.

> [!question] Self-test
> 1. Exact snippet path?
> 2. Which class makes cards?
> 3. Where do cards render?
> 4. How do you reload?
> 5. Why scope rules?
