# Fonts and typography

Choose by language coverage, weights, license, and file size, and inspect real text in the target output.

## General catalogs

<!-- resource: https://fonts.google.com/ -->
### Google Fonts
- [Font catalog](https://fonts.google.com/): existing type families and specimens, searchable by style and supported writing system.
- Choose a family with the required language coverage and weights, inspect real text, and obtain its actual files or embedding instructions. Check the selected font's license and loading cost; visual similarity does not establish Chinese character coverage.

<!-- resource: https://www.fontshare.com/ -->
### Fontshare
- [Entry](https://www.fontshare.com/): Indian Type Foundry's catalog of text and display fonts with suggested pairings; use it for a distinctive Latin typeface. Do not assume Chinese coverage.
- AI usage: the site needs JavaScript; use a browser and provide the downloaded files.
- Access: free for commercial use, under the SIL OFL or the [ITF Free Font License](https://www.fontshare.com/licenses/itf-ffl), depending on the font. The latter allows self-hosting but prohibits modification, subsetting, format conversion, and redistribution, including through a public repository or as a selectable font in a SaaS or design tool.

<!-- resource: https://fontsource.org/ -->
### Fontsource
- [Entry](https://fontsource.org/): open-source fonts packaged for npm, including variable fonts and separate language subsets; use it to self-host fonts in a web project.
- AI usage: [llms.txt](https://fontsource.org/llms.txt) indexes the documentation; the read-only [API](https://fontsource.org/docs/api/introduction) returns font metadata.
- Access: free, no login; check each font's license, mostly SIL OFL 1.1.

## Chinese fonts

<!-- resource: https://github.com/notofonts/noto-cjk -->
### Noto CJK
- [Official repository](https://github.com/notofonts/noto-cjk): Noto Sans CJK and Noto Serif CJK font files, download guides, language variants, and release information.
- Select the appropriate Chinese/Japanese/Korean variant, weight, and file format. Use the selected files' license and version information for embedding or redistribution, and check font size and loading behavior in the target output.

<!-- resource: https://github.com/lxgw/LxgwWenKai -->
### LXGW WenKai
- [Repository](https://github.com/lxgw/LxgwWenKai): Chinese typeface with a handwritten Kai feel, derived from Klee One, in three weights; use it for quotes, annotations, and medium-length text rather than long body copy.
- AI usage: take files from the repository's releases; its README links Lite, Screen, and web-font versions.
- Access: free, SIL OFL 1.1, commercial use allowed; read the [license file](https://github.com/lxgw/LxgwWenKai/blob/main/OFL.txt) for reserved names before renaming or modifying it.

<!-- resource: https://github.com/atelier-anchor/smiley-sans -->
### Smiley Sans
- [Repository](https://github.com/atelier-anchor/smiley-sans): narrow, slanted Chinese sans serif covering common Simplified Chinese, Latin, and kana; use it for headlines, posters, and covers.
- AI usage: releases contain OTF, TTF, and WOFF2 files.
- Access: free, SIL OFL 1.1, commercial use allowed; modified versions cannot keep the reserved names.

<!-- resource: https://www.alibabafonts.com/ -->
### Alibaba PuHuiTi
- [Entry](https://www.alibabafonts.com/): Alibaba's sans-serif family for body text and interfaces, covering Simplified and Traditional Chinese and many other scripts, plus separate display fonts.
- AI usage: the site needs JavaScript; use a browser and provide the downloaded files.
- Access: the site states it is free for commercial use; read the legal statement linked for the chosen font before embedding or redistributing it.
