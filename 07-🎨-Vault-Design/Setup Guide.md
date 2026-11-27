---
title: Setup Guide
tags: [design, setup, step-by-step]
status: evergreen
difficulty: beginner
date: 2026-11-05
cssclasses: [lab-note]
---

# 🚀 Complete Setup, In Order

Fifteen minutes. Each step assumes the previous.

## 1. Theme

`Settings → Appearance` → theme **AnuPpuccin** → base **System**.

## 2. Fonts

Install **Inter** and **JetBrains Mono**, set both, size **17 px**.

## 3. Snippet

`Settings → Appearance → CSS snippets` → confirm **custom** → toggle on.

> [!warning] Missing folder
> Create `<vault>/.obsidian/snippets/` and restart once. Obsidian does not create it.

## 4. Core plugins

Graph, Backlinks, Outgoing links, Outline, Tags, Properties, Canvas, File recovery.

## 5. Community plugins

Dataview → Banners → Iconize → Style Settings → Homepage (`Home`, startup on).

## 6. Graph

Filters and colour groups from [[Graph View]].

## 7. Verify

```mermaid
flowchart TD
    A[Open Home] --> B{Hero + cards?}
    B -->|no| C[Snippet off or path wrong]
    B -->|yes| D{Dataview fills?}
    D -->|no| E[Dataview off or typo]
    D -->|yes| F[✅ done]
```

- [ ] Hero gradient
- [ ] Cards in columns
- [ ] Striped tables
- [ ] Pill tags
- [ ] Dataview rows
- [ ] Graph spine only

> [!success] Done
> Open [[Learning-Path]] and start stage 1.

> [!tip] Phone
> Cards collapse to one column under 700 px. Enable Safe area on iOS.

## Key Takeaways

- Theme, fonts, snippet, plugins, graph, verify.
- Snippets folder must exist.
- Dataview on for tables.
- Verify each visual step.
- Cards collapse on mobile.

> [!question] Self-test
> 1. Which theme?
> 2. What if the folder is missing?
> 3. Which plugin renders tables?
> 4. What does the graph exclude?
> 5. What collapses on mobile?
