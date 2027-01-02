# Third-party notices

The code, documentation, slide templates and artwork (SVG drawings, and rendered images in Indigo) in this repository are original work released under the [MIT licence](LICENSE).

The fonts and JavaScript libraries listed below are bundled so that every generated presentation works offline. They are **not** relicensed under MIT: each keeps its own licence, whose full text is in the theme's `licenses/` folder and is also embedded in every presentation built from that theme. All of them allow commercial use, embedding in HTML and PDF, and redistribution with this project. Do not sell the fonts by themselves.

No font has been subset, so new text can use any character the original font contains — except in Steel and Indigo, whose own fonts are subsets with changed internal names, and in the fonts that Warm embeds in a PPTX (see the table). The names used in CSS (`SteelHei`, `WarmCJK`, `PinboardDisplay` …) are aliases only.

## Fonts

| Font | Licence | Used by | Notes |
|---|---|---|---|
| Instrument Sans | SIL OFL 1.1 | Warm, Indigo (player buttons) | Copyright 2022 The Instrument Sans Project Authors; a static subset renamed "Warm Sans" for the PPTX of Warm |
| DM Mono | SIL OFL 1.1 | Warm, Pinboard | Copyright 2020 The DM Mono Project Authors |
| Noto Sans SC | SIL OFL 1.1 | Steel (symbols only), Pinboard, Joinery | Copyright 2014-2021 Adobe; converted to WOFF2 |
| Glow Sans SC Extended (未来荧黑) | SIL OFL 1.1 | Steel | Copyright 2020 Celestial Phineas; a subset converted to WOFF2 |
| D-DIN | SIL OFL 1.1 | Steel (Latin letters and figures) | Copyright 2017 Datto Inc.; a subset renamed "SteelDin" |
| Noto Serif SC | SIL OFL 1.1 | Joinery | Copyright 2012 Google Inc.; converted to WOFF2. Joinery also has subsets of Noto Serif SC and Noto Sans SC renamed "Joinery Serif", "Joinery Serif Strong", "Joinery Serif Num", "Joinery Sans" and "Joinery Sans Semi", with " SC" added in Chinese decks (WOFF) for the PPTX — see `joinery/licenses/PPTX-fonts.txt` |
| Caveat | SIL OFL 1.1 | Warm | Copyright 2014 The Caveat Project Authors; three static subsets renamed "Warm Hand", "Warm Hand Medium" and "Warm Hand Semi" for the PPTX |
| Special Elite | Apache License 2.0 | Warm | Original TTF from Google Fonts; a subset renamed "Warm Type" for the PPTX |
| LXGW WenKai GB | SIL OFL 1.1 | Warm (Chinese template) | Copyright 2022-2026 LXGW; converted to WOFF2 with a changed internal family name so it carries no Reserved Font Name; a subset renamed "Warm Kai" for the PPTX — see `warm/licenses/FONTS-NOTICE.txt` |
| Barlow Condensed | SIL OFL 1.1 | Overprint | Copyright 2017 The Barlow Project Authors |
| Fraunces | SIL OFL 1.1 | Overprint | Copyright 2018 The Fraunces Project Authors |
| Glow Sans SC (Condensed Heavy, Normal Regular) | SIL OFL 1.1 | Overprint | Copyright (c) 2020 Celestial Phineas |
| Noto Serif SC | SIL OFL 1.1 | Indigo | Copyright (c) 2017-2024 Adobe; subset to 8,230 Chinese characters plus Latin and punctuation, renamed "Indigo Song Title 2" and "Indigo Song Text 2" (TTF) — see `indigo-fabric/licenses/NotoSerifSC-OFL.txt` |
| Bodoni Moda | SIL OFL 1.1 | Indigo | Copyright 2020 The Bodoni Moda Project Authors; subset to Latin and punctuation, renamed "Indigo Bodoni 2" and "Indigo Bodoni Text 2" (TTF), with heavier maths signs — see `indigo-fabric/licenses/BodoniModa-OFL.txt` |
| Glow Sans SC Compressed ExtraBold | SIL OFL 1.1 | Pinboard | Copyright (c) 2020 Celestial Phineas; converted from OTF to WOFF2 — see `pinboard/licenses/GlowSansCompressed-NOTICE.txt` |

## JavaScript libraries

| Library | Licence | Used by | Purpose |
|---|---|---|---|
| [pdf-lib](https://github.com/Hopding/pdf-lib) | MIT, Copyright (c) 2019 Andrew Dillon | all themes | assembling the downloaded PDF |
| [html-to-image](https://github.com/bubkoo/html-to-image) | MIT, Copyright (c) 2017-2025 W.Y. | Steel, Warm, Pinboard, Joinery, Indigo | rendering each slide for the PDF |

## Photos

The sample photographs in Indigo come from [Pexels](https://www.pexels.com) under the Pexels License (free to use and modify, attribution not required, not to be sold unaltered). They have been recoloured; the list of originals is in `assets/styles/indigo-fabric/licenses/Photos-Pexels.txt`. Three pictures in that list are not photographs: they were generated for the theme with an open image model and show no real person or place. The people shown in the photographs have nothing to do with the fictional names and companies on the slides.

The licence files live at `assets/styles/<theme>/licenses/`. The font files are in `assets/styles/<theme>/fonts/`, except the Chinese font of Warm, which is only in its Chinese template (`assets/styles/warm/locales/zh-CN/fonts/`).
