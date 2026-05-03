# XCut

**Blender 4.2+** &nbsp;|&nbsp; by Vincent Ilagan

Blender has had Copy. Blender has had Paste. Blender has been missing Cut since 2.49. This addon fixes that one thing that makes you go insane every time you reorganize your scene.

---

## The Problem

You open the Outliner. You want to move an object from one collection to another. You instinctively press **Ctrl+X**. Nothing happens. Or worse — Blender asks if you want to nuke your entire workspace back to factory settings.

Classic.

---

## What XCut Does

| Editor | Ctrl+X |
|---|---|
| **Outliner** | Cuts selected objects/collections → `Ctrl+V` *moves* them to whatever collection you click |
| **Dopesheet** | Cuts selected keyframes → paste with `Ctrl+V` like a normal human |
| **Graph Editor** | Same thing |
| **NLA Editor** | Cuts NLA strips |
| **Video Sequence Editor** | Cuts strips |
| **3D Viewport (Object Mode)** | Cuts selected objects to clipboard → `Ctrl+V` to paste |

---

## Is This Safe? Will It Break My Shortcuts?

Yes, it's safe. Here's the full picture:

| Editor | Ctrl+X before XCut | Ctrl+X after XCut |
|---|---|---|
| Object Mode | Nothing (it was free) | Cut ✅ |
| Edit Mode | Dissolve | Still Dissolve ✅ |
| Outliner | Nothing | Cut ✅ |
| Dopesheet / Graph / NLA / VSE | Nothing | Cut ✅ |
| Vertex Paint / Sculpt | Set vertex colors | Still set vertex colors ✅ |
| Node Editor | Dissolve node | Still dissolve node ✅ |
| Text Editor | Cut text | Still cut text ✅ |

XCut only registers in the editors where Ctrl+X was doing nothing. Everything else is untouched.

---

## Shortcuts

| | Windows / Linux | macOS |
|---|---|---|
| Cut | `Ctrl+X` | `Cmd+X` |
| Paste | `Ctrl+V` | `Cmd+V` |

Paste in the Outliner is XCut's custom paste that actually *moves* the item. Everywhere else it's Blender's built-in paste — XCut just handles the cut part.

---

## Outliner Usage

1. Select objects or collections in the Outliner
2. `Ctrl+X`
3. Click the destination collection
4. `Ctrl+V`

That's it. That's the whole addon.

> **Note:** Pasting a collection into itself is blocked. We're not doing that.

---

## Installation

1. Download or clone this repo
2. Blender → **Edit → Preferences → Get Extensions → Install from Disk**
3. Point it at the folder with `blender_manifest.toml` in it
4. Enable **XCut**

---

## License

GPL-3.0-or-later
