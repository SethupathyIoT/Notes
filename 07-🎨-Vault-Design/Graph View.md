---
title: Graph View
tags: [design, graph, configuration]
status: evergreen
difficulty: intermediate
date: 2026-11-05
cssclasses: [lab-note]
---

# 🕸️ Graph View Settings

The graph should show the curriculum's spine, not every attachment.

## Colour groups

`Settings → Graph → Groups`, in order:

| Query | Colour |
|---|---|
| `path:"01-💻-Embedded-C"` | `#0e7490` cyan |
| `path:"02-🧠-Microcontroller-Architecture"` | `#5f3dc4` violet |
| `path:"03-🔌-Peripherals-and-Protocols"` | `#2f9e44` green |
| `path:"04-⏱️-RTOS-and-Firmware"` | `#b45309` amber |
| `path:"05-🚀-IoT-Journey"` | `#c2255c` rose |
| `path:"06-📚-Reference"` | `#495057` slate |

## Display

| Setting | Value |
|---|---|
| Node size | 4 |
| Link thickness | 1 |
| Text fade | 0.6 |
| Arrows | on |
| Orphans | off |
| Tags | off |

## Filter

```
-path:"Attachments" -path:"06-📚-Reference/Book Notes"
```

```mermaid
flowchart LR
    F[Filter attachments] --> C[Colour by stage]
    C --> G[Readable spine]
```

> [!tip] Use the local graph
> Depth 2 around a note shows prerequisites and next steps. The global graph is only for the shape of the whole.

> [!warning] Do not colour by tag
> Tags repeat across stages and destroy the hierarchy.

## Key Takeaways

- Colour by folder, in stage order.
- Filter attachments.
- Small nodes, thin links.
- Local graph while studying.
- Tags are not hierarchy.

> [!question] Self-test
> 1. Which paths are filtered?
> 2. What colour is RTOS?
> 3. What local-graph depth?
> 4. Why not colour by tag?
> 5. What node size?
