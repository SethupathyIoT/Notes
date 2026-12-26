---
title: Vault Audit 2026-12-26
tags: [reference, audit, vault, maintenance]
status: reviewed
date: 2026-12-26
---

# Vault Audit 2026-12-26

> [!abstract] Scope
> This is the follow-up to [[Embedded Notes Audit]]. It fixes navigation, progress metadata, duplicate/artifact cleanup and plugin setup. It does **not** repeat the electrical/technical review of the content. Counts are from 2026-12-26.

## Snapshot

| Metric | 2026-11-17 audit | 2026-12-26 |
|---|---|---|
| Markdown notes | 91 | 138 |
| Words / lines | not recorded | 179,993 / 25,985 |
| Unresolved wikilinks | 496 across 145 targets | 458 across 112 targets |
| Notes unreachable from Home | not measured | 0 |
| Enabled plugins not installed | 4 | 0 |
| SVG files | 14 | 66 |

All remaining unresolved links are deliberately planned lesson or project pages. They are mapped in [[Master Syllabus]] and marked (planned) in [[Learning-Path]]. No broken images, broken canvas nodes or odd code fences were found after this pass.

## Fixes applied

### Navigation and links

- Added the `Digital Electronics` alias to [[00 Digital Electronics Index]], so the Home link and the link in [[01 Embedded Fundamentals]] resolve.
- Removed the duplicate `Embedded C Index` alias from [[Master Syllabus]]; [[1.C Topics]] now owns it.
- Added `Ohms Law`, `Ohm's Law` and `Diode` aliases to the matching Digital Electronics notes.
- Fixed the `[[Voltage Divider]]` links in [[04 Resistor]] by pointing the body link at the Ohms Law section and removing the self-reference.
- Cross-linked the two Capacitor notes: [[05 Capacitor]] and the longer book extract [[Capacitor]]. The extract's related links now point to existing notes.
- Cleaned the "book title" links in the Book Notes headings (01, 02, 03, 05, 06) so they are plain text, and pointed the C link in [[01 Embedded Fundamentals]] at [[1.C Topics]].
- Replaced `[[UART vs I2C vs SPI]]` with a heading link into [[Communication Protocols]].
- Replaced the planned-topic wikilinks in [[07 Firmware and System Books]] with plain text and added a callout explaining why.
- Fixed the `1. C Topics` self-link in [[1.C Topics]].

### Navigation and the Digital Electronics course

- Rebuilt [[Digital Electronics Learning Path.canvas]] with 9 valid vault-relative file nodes; all 13 old nodes were broken.
- Added the [[00 - Vault Design Index|Vault Design]] index and linked it from Home.
- Linked [[Study-Plan]] from Home, [[00 - STM32 Projects Index]] from [[01 - STM32 - Overview]], and the daily notes from [[Daily Planning]].
- Added Stage 0 (optional Digital Electronics) to [[Learning-Path]], [[Study-Plan]] and [[Master Syllabus]].
- Added the planned-link legend to [[Learning-Path]] and marked the planned links with (planned).
- Updated the Master Syllabus dashboard (Part 1 done: 2), the progress notes, and the folder-structure section.
- Added a planned-project callout to the STM32 Overview project table.
- Added a planned-notes callout to [[Home]].

### Metadata and cleanup

- Added frontmatter to [[02 Course Syllabus]].
- Added [[Topic Note Template]] to `Templates/`.
- Updated [[Daily Planning]] (no stale "today" page) and listed all daily notes.
- Marked the six written Language Core topics with (written) in [[1.C Topics]].
- Fixed the stale bookmark path and added Digital Electronics and this audit as bookmarks.
- Installed the four enabled-but-missing plugins: Dataview 0.5.68, Banners 1.3.3, Iconize 2.14.7, Homepage 4.6.1.
- Removed the redundant `Capacitor Obsidian Import.zip`, the hidden `.audit-backup-2026-12-19/` folder and 19 leftover Python/fix scripts from the Digital Electronics `_assets` folder.
- Confirmed the remaining 31 files in `_assets` are SVGs used by the note set.

## Remaining limits

- **Planned topics:** 458 unresolved link instances remain. They are future lesson/project pages, not accidental breakage. Creating all of them was out of scope; the indexes label them.
- **Content review:** the 46 notes touched in the December reorganization (mostly the Digital Electronics course) were not re-verified electrically in this pass. Treat the existing "source audit" sections as the previous reviewer's notes and confirm part values against a current datasheet before building.
- **Project code:** the original project source trees are still not in this vault, so the firmware could not be compiled or run here.
- **Unreferenced assets:** about 21 files in `Attachments/` are not linked from any note (older diagrams and two recordings). They were left in place because they may still be wanted.
- **Disabled plugins:** `obsidian-local-rest-api`, `vault-as-mcp` and `obsidian-mind-map` are installed but remain disabled.

## Verification performed

- Wikilink resolution scan (aliases, paths, attachments, canvas files).
- Embedded image check and code-fence balance check.
- Canvas node-to-file check: 9/9 valid.
- Frontmatter parse check: all Markdown notes parse (template placeholders included).
- Reachability scan from [[Home]]: 138/138 notes reachable.
- Plugin directory check: every enabled plugin is installed.

## Related

[[Embedded Notes Audit]] · [[Home]] · [[Master Syllabus]] · [[Learning-Path]]
