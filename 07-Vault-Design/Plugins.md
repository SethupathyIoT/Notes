---
title: Plugins
tags: [design, plugins, configuration]
status: evergreen
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note]
---

# Plugins and Exact Settings

Five community plugins carry the learning layer. Install from Browse with Restricted mode off, then apply these settings exactly.

> [!info] Current install
> Dataview, Banners, Iconize, Style Settings and Homepage are installed in this vault as of 2026-12-26. Git and Editing Toolbar are also enabled; MCP Connector is enabled for tooling. Iconize's folder is still named `obsidian-icon-folder`; that is its plugin id, not a missing install.

## 1. Dataview

Renders the Home recent-notes table and syllabus indexes.

| Setting | Value |
|---|---|
| JavaScript queries | off |
| Inline queries | on |
| Refresh | 2500 ms |

## 2. Banners

Frontmatter `banner: "![[Attachments/circuit-banner.svg]]"`, height 220, fade on.

## 3. Iconize

| Path | Icon |
|---|---|
| `00-Start-Here` | compass |
| `02-Microcontroller-Architecture/01-Embedded-C` | code-2 |
| `02-Microcontroller-Architecture` | cpu |
| `03-Peripherals-and-Protocols` | cable |
| `04-RTOS-and-Firmware` | timer |
| `06-Reference` | book-open |

## 4. Style Settings

Already installed. Only colour and callout radius — see [[Theme and Fonts]].

## 5. Homepage

| Setting | Value |
|---|---|
| Homepage | `Home` |
| Startup | on |
| When empty | on |

```mermaid
flowchart LR
    H[Homepage] --> D[Dashboard]
    D --> P[Path]
    P --> N[Note]
    N --> M[Measure]
```

> [!warning] Homepage last
> Launching into a half-built dashboard every day is demoralising.

> [!tip] No Dataview?
> The tables degrade to code blocks; the links still work in Reading view.

## Key Takeaways

- Five plugins, fixed settings.
- Dataview reads only.
- Banners use frontmatter.
- Iconize maps top folders.
- Homepage enabled last.

> [!question] Self-test
> 1. Which plugin renders tables?
> 2. What frontmatter key does Banners use?
> 3. Which folder gets the cpu icon?
> 4. Where do colour tweaks go?
> 5. When is Homepage enabled?
