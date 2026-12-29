# Soft Paper Redux

Calm, single-file Obsidian theme forked from [Soft Paper](https://github.com/nickmilo/soft-paper) (v1.6.12, GPL-3.0) with **20 curated palettes**, pure-CSS **OKLCH tone & saturation sliders**, **independent sidebar controls**, a **calm matching sidebar**, a **Note title bar** toggle, and simplified **4-section A–Z Style Settings**.

<p align="center">
  <img src="screenshot.png" width="49%" alt="Soft Paper Redux dark mode" />
  <img src="screenshot-light.png" width="49%" alt="Soft Paper Redux light mode" />
</p>

## What Sets Soft Paper Redux Apart

- **Separate identity**: Installed as `Soft Paper Redux` (`id: soft-paper-redux-settings`), so it coexists side-by-side with upstream `Soft Paper`.
- **Default `Soft Paper Redux` palette**: Teal accent dark mode and warm blue-accent light mode with `New York` (body/headings) + `Fraunces` (UI) defaults, falling back cleanly to `Georgia, serif` and `system-ui, sans-serif` on Windows/Linux. Includes H1–H4 colored bottom dividers, floating status bar, `tag-radius: 2px`, and Full Rainbow 11-color folders.
- **20 curated palettes + Default**: Switched via one flat **Dark theme** dropdown (`7` options) and one flat **Light theme** dropdown (`15` options) under **Appearance** — no nested group pickers.
- **Pure-CSS OKLCH Tone & Color sliders**: Under **Appearance > Tone & Color**, `oklch(from ...)` sliders (zero `filter:`) tune **Brightness**, **Contrast**, **Shadows**, **Highlights**, and **Saturation** across **all** themes (`Soft Paper Redux` + all 20 palettes).
- **Independent sidebar controls**: **Sidebar contrast** and **Sidebar saturation** adjust the frame, Full Rainbow folders, calm sidebar surfaces, and unfocused root files separately from note colors.
- **Calm sidebar & rounded cards**: Accent frame by default (`12px` card radius, `8px` concentric tabs, `overflow: hidden` card clipping, macOS traffic-light clearance before left-sidebar icons). Toggle **Use calm sidebar** under **Sidebar & Folders** to match the sidebar header, inner cards, left ribbon, and vault bar directly to `--background-primary` behind a flush edge-to-edge top tab bar.
- **Note title bar control**: Switch between **Shown** *(default)*, **Auto-hide on hover**, and **Hidden** under **Appearance > Note title bar** (desktop editor panes only).
- **Simple Style Settings (4 sections, A–Z)**: **Appearance** (including **Dark theme**, **Light theme**, and collapsed **Tone & Color**), **Properties**, **Sidebar & Folders**, and **Spacing & Density**.
- **Full Rainbow 11-color folders**: Replaces upstream Soft Paper's 7 repeated mauve slots with an 11-color smooth spectrum (`red -> maroon -> peach -> yellow -> green -> teal -> sky -> sapphire -> blue -> lavender -> mauve`, `0.9` opacity, `5px` radius, `2px` gap, `--ctp-base` ink) across all 20 palettes. `Mocha`, `Macchiato`, and `Frappe` use canonical hues; dark root files stay dark when unfocused; subfolders and nested bookmarks inherit their parent color.
- **WCAG-verified & lightweight**: Single-file `theme.css` (no build step), zero `!important`, zero `:has()`, zero `filter:`, `>= 4.5:1` for text/links/accent ink/folder chips and `>= 4.0:1` for faint text and headings across all 20 curated palettes.

## Install

1. Download `theme.css` and `manifest.json` into `<your-vault>/.obsidian/themes/Soft Paper Redux/`.
2. In Obsidian, open **Settings > Appearance > Themes** and select **Soft Paper Redux**.
3. Install the **Style Settings** community plugin, then open **Settings > Style Settings > Soft Paper Redux > Appearance** and pick a **Dark theme** or **Light theme**.

## Included Palettes (20 Total + Soft Paper Redux Default)

- **Dark theme (7)**: Soft Paper Redux *(default)*, Mocha, Macchiato, Frappe, Rosé Pine, Everforest Dark, Notion Dark
- **Light theme (15)**: Soft Paper Redux *(default)*, Latte, Rosé Pine Dawn, Solarized Light, Everforest Light, Luminescence, Sandy Beaches, Buttercream Diner, Coastal Linen, Glacier Mint, Lavender Postcard, Orchard Breeze, Peach Veranda, Sunlit Parchment, Terracotta Noon

## Attribution

- Upstream theme: [Soft Paper](https://github.com/nickmilo/soft-paper) by Nick Milo (GPL-3.0), based on [AnuPpuccin](https://github.com/AnubisNekhet/AnuPpuccin) by Anubis.
- Additional calm flavor palettes (2 dark, 4 light): [AnuPpuccin](https://github.com/AnuPpuccin/AnuPpuccin) v1.7.0 (GPL-3.0).
- Rex built-in palettes: [rexbones.nvim](https://github.com/zchrysaylor/rexbones.nvim) (MIT, extracting palettes from [Rex](https://www.superlogical.com/rex)).
- Classic terminal palettes: [rex-themes](https://github.com/AlbertoBarrago/rex-themes) by Alberto Barrago (MIT) and [iTerm2-Color-Schemes](https://github.com/mbadolato/iTerm2-Color-Schemes) by Mark Badolato (MIT).
- Companion discovery: [awesome-rex](https://github.com/beejmaxx/awesome-rex) (CC0-1.0).

---

## Upstream Soft Paper README

# Soft Paper
A custom Obsidian theme to feel more reflective. 

I've heavily customized a theme based on the AnuPpuccin theme. After a year with it, I went ahead and forked this for performance reasons (and to keep it updated), because with multiple bases open (or even just in heavily-linked notes), it slowed down more than other themes. That slowdown is no good, and more importantly, I made that theme the standard for Ideaverse Pro, so it has gotten in the way of a fast experience for some people. 

I was determined to keep my Soft Paper visuals, but to make things noticeably faster. And I have been successful!

This theme reduces the code by 86% and is much, much faster. For example, the CPU-expensive tab switching animation is gone. (This alone makes a big difference when you have multiple bases open.) Any option from the previous theme has been completely removed. 

This is solely for Soft Paper lovers. 

<img width="600"  alt="soft-paper-theme" src="https://github.com/user-attachments/assets/fa89e237-79f3-4e54-91f2-8927da899f9b" />

## Rainbow Folders (NEW a/o 2026-05-23)
Yes my friends, the oft-requested Rainbow Folders are now available under Style Settings. The default style is the ACE-colored folders. If you want rainbow-colored folders, you have to toggle on that setting within the Style Settings plugin.

<img width="353" alt="soft-paper-rainbow-folders-light" src="https://github.com/user-attachments/assets/1dcffec1-2c67-422c-9c18-f4afed91a4d6" />

<img width="358" alt="soft-paper-rainbow-folders-dark" src="https://github.com/user-attachments/assets/0ce7ea28-eaf6-4494-9de8-330ca1ce9769" />

## Style Settings
If you install the 3rd-party plugin "Style Settings," I have a few style settings for you to toggle. These are settings I toggle, so I thought you might like them too.

### The "See More" Section

<img width="600" alt="CleanShot 2026-05-23 at 12 53 12" src="https://github.com/user-attachments/assets/4158c9c5-4c03-44cd-b6ec-e534846bf726" />

- **Condense everything**
  - Enables all condensing settings at once
- **Make bases condensed**
  - Tighter vertical spacing in Bases plugin tables
- **Make file explorer condensed**
  - Tighter vertical spacing in the file explorer
- **Make file explorer extra condensed**
  - Even tighter spacing (18px rows, matches sidebar panes)
- **Make sidebar panes condensed**
  - Tighter vertical spacing in Tags, Properties, Backlinks, Outgoing Links, Outline, Bookmarks, and Search panes
- **Make in-note properties minimal**
  - Smaller text, no dividers and no "Properties" title (a small chevron collapses them). Names and values are the same size, as in standard Obsidian.
- **Minimal properties text size**
  - A slider for the text size of minimal properties. The rows and buttons scale with it.
- **Minimal properties spacing**
  - A slider that adds space between properties. At 0 they stay tight.
- **Make body text condensed**
  - Tighter line spacing and paragraph gaps in the editor (keeps font size unchanged)
- **Make settings popup condensed**
  - Tighter spacing in the Settings modal sidebar and main content

### Special Tweaks

<img width="600" alt="CleanShot 2026-05-23 at 12 53 18" src="https://github.com/user-attachments/assets/23080601-d67d-44b7-88b0-5100da810734" />

- **Hide "Add property" button**
  - Remove the "Add property" button below properties
- **Hide scrollbars**
- **Make status bar blue**
  - Toggle the lower-right file details bar between blue and beige
- **Make settings see-through**
  - Settings window at 90% opacity so you can see changes live
- **Rainbow-Colored Folders**
  - Switch from ACE-colored (5 hues) to full 11-color rainbow folders (snippet provided by Joel Anderson)
- **Turn off folder colors**
  - Plain file explorer with no colored folders (overrides ACE and rainbow). Useful if you color folders with a plugin
- **Heading font**
  - Font for headings and note titles. By default Soft Paper uses Source Serif Pro. If you don't have it, headings fall back to Georgia; for the intended look, install [Source Serif 4](https://fonts.google.com/specimen/Source+Serif+4) (free)

---

I especially like toggling the options to make the bases and file explorer compact. Look at the before and after below. 

**Before compact toggles are turned on**

<img width="600"  alt="before-compaction" src="https://github.com/user-attachments/assets/1b3a54c1-f908-465b-a2b7-2d0a2dc3b5f6" />

**After compact toggles are turned on**

<img width="600"  alt="after-compaction" src="https://github.com/user-attachments/assets/f3b7e635-e78a-4cb7-a3c5-669bb2adc002" />

---

## Performance Benchmarks (2026-02-15)

| Metric                     | AnuPpuccin | Soft Paper | Reduction       |
| -------------------------- | ---------- | ---------- | --------------- |
| **File size**              | 350 KB     | 69 KB      | **80% smaller** |
| **Lines**                  | 8,519      | 1,416      | **83% fewer**   |
| **Selectors**              | 1,024      | 223        | **78% fewer**   |
| **Conditional classes**    | 2,211      | **0**      | **100% gone**   |
| **Animations/transitions** | 50         | 7          | **88% fewer**   |
| **Box shadows/filters**    | 31         | 6          | **81% fewer**   |

---

## Roadmap
I won't update often. But here are a few things I might want to develop. 

- Dark mode: The dark mode "works" but is far from optimized.
- Graph view: It's pretty lame. Honestly, switch themes if you want a cool graph screenshot.
  


---

## Credits

Based on [AnuPpuccin](https://github.com/AnubisNekhet/AnuPpuccin) by Anubis. If you enjoy this theme, consider [supporting the original author](https://www.buymeacoffee.com/anubisnekhet).

## License

[GPL-3.0](LICENSE)
