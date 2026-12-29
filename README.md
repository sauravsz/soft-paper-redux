# Soft Paper Redux

Fork of [Soft Paper](https://github.com/nickmilo/soft-paper) (v1.6.12) by Nick Milo that adds **40 curated, calm color palettes** inspired by the [Rex terminal](https://www.superlogical.com/rex) built-in themes, [rex-themes](https://github.com/AlbertoBarrago/rex-themes), and [AnuPpuccin](https://github.com/AnuPpuccin/AnuPpuccin), switched inside simplified **Style Settings** sections.

- **Separate theme name & Style Settings ID**: Installed as `Soft Paper Redux` (`id: soft-paper-redux-settings`), so it can coexist side-by-side with upstream `Soft Paper`.
- **Default theme (`Soft Paper Redux`)**: Matches the AnuPpuccin `ctp-mocha-old` (dark, teal accent) and `ctp-rosepine-light` (light, blue accent) setup with custom overrides, `New York` + `Fraunces` fonts, H1–H4 colored dividers, H1–H6 weights/sizes (`anp-h3-green`), `tag-radius: 2px`, floating status bar, accent colorful frame, and AnuPpuccin Full Rainbow 11-color folders.
- **OKLCH Tone & Color sliders**: Under **Themes > Tone & Color**, pure-CSS `oklch(from ...)` sliders (zero `filter:`) control **Brightness**, **Contrast**, **Shadows**, **Highlights**, and **Saturation** for the theme separately from **Sidebar contrast** and **Sidebar saturation** across **all** themes (`Soft Paper Redux` + all 40 palettes).
- **Simple Style Settings (5 sections)**: Organized into **Themes** (`Dark Themes`, `Light Themes`, and `Tone & Color`), **Sidebar & Folders**, **Spacing & Density**, **Properties**, and **Appearance**.
- **Fast & compliant**: Pure single-file `theme.css` (no build step), zero `!important`, zero `:has()`, and no added animations, filters, or wildcard selectors.
- **WCAG-verified palettes**: Every curated palette keeps body text, links, muted text, active tabs, accent-bar icons, headings, and folder chips readable (`>= 4.5:1` for text, links, accent ink, and folder chips; `>= 4.0:1` for faint text and headings).
- **Coordinated UI details**: Selecting a palette updates workspace surfaces, sidebars, tabs, inline title, H1–H6 (including Settings modal headings), links, ACE and 11-color rainbow folders, status bar, vault bar, scrollbars, and code syntax colors. `Silver Point Dark` stays strictly monochrome.
- **Accent colorful frame & AnuPpuccin-style cards**: Active by default for all Rex palettes (outer frame, sidebar headers, left ribbon, vault bar, and toggle buttons consistently use `rgb(var(--ctp-accent))` with contrast-safe icons and vault chevron; inner cards use `8px` radius, `1px` padding, and subtle card shadows). Toggle **Use calm sidebar** under **Sidebar & Folders** to switch to calm `--ctp-crust`/`--ctp-mantle` sidebar chrome.
- **AnuPpuccin Full Rainbow 11-color folders**: Replaces upstream Soft Paper's 7 repeated mauve slots with an 11-color smooth spectrum (`red -> maroon -> peach -> yellow -> green -> teal -> sky -> sapphire -> blue -> lavender -> mauve`, `0.9` opacity, `5px` radius, `2px` gap, `--ctp-base` ink) across all 40 palettes without needing **Soft rainbow folders** enabled. `Catppuccin Mocha`, `Macchiato`, and `Frappe` use canonical Catppuccin hues; dark root files stay dark when unfocused (highlighted on focus). Subfolders and nested bookmarks inherit their parent color.

## Install

1. Download `theme.css` and `manifest.json` into `<your-vault>/.obsidian/themes/Soft Paper Redux/`.
2. In Obsidian, open **Settings > Appearance > Themes** and select **Soft Paper Redux**.
3. Install the **Style Settings** community plugin, then open **Settings > Style Settings > Soft Paper Redux > Themes** and pick an active group and palette.

## Included Palettes (40 Total)

### Dark Palettes (26 + Soft Paper Redux)

| Group | Palettes |
| --- | --- |
| Classic (7) | Catppuccin Mocha *(default)*, Catppuccin Macchiato, Catppuccin Frappe, Nord, One Dark, Rosé Pine, Tokyo Night |
| AnuPpuccin (8) | Biscuit Dark, Coffee Dark, Everforest Dark *(default)*, Flexoki Dark, Kanagawa Dark, Material Gruvbox, Notion Dark, Rosebox |
| Cool & Forest (6) | Abyssal Trench, Basalt Shore, Cobalt Foundry, Juniper Smoke, Misty Forest *(default)*, Moss Cathedral |
| Warm & Neutral (5) | Charcoal Atelier, Roasted Umber *(default)*, Silver Point Dark, Sonoran Dusk, Velvet Dusk |

### Light Palettes (14 + Soft Paper Redux)

| Group | Palettes |
| --- | --- |
| Classic (3) | Catppuccin Latte *(default)*, Rosé Pine Dawn, Solarized Light |
| AnuPpuccin (3) | Everforest Light, Luminescence, Sandy Beaches *(default)* |
| Soft Paper (8) | Buttercream Diner, Coastal Linen *(default)*, Glacier Mint, Lavender Postcard, Orchard Breeze, Peach Veranda, Sunlit Parchment, Terracotta Noon |

## Attribution

- Upstream theme: [Soft Paper](https://github.com/nickmilo/soft-paper) by Nick Milo (GPL-3.0), based on [AnuPpuccin](https://github.com/AnubisNekhet/AnuPpuccin) by Anubis.
- Additional calm flavor palettes (10 dark, 4 light): [AnuPpuccin](https://github.com/AnuPpuccin/AnuPpuccin) v1.7.0 (GPL-3.0).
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
