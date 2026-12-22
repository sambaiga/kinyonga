# Third-party material

| Item | Licence | Where |
|---|---|---|
| Jost (type family) | SIL Open Font License 1.1 | `brand/fonts/Jost-*.ttf` (Regular, SemiBold, Bold), `OFL-Jost.txt`; copied into each extension |
| Libre Franklin (type family) | SIL Open Font License 1.1 | `brand/fonts/LibreFranklin-*.ttf` (Regular, Medium, SemiBold, Italic), `OFL-LibreFranklin.txt`; copied into each extension |
| Quarto and Typst | MIT / Apache-2.0 | installed as the pinned dependency `quarto-cli`; not redistributed |
| Bootstrap Icons (six SVG icons) | MIT | `brand/icons/*.svg`; copied, in the brand colour, into `brand/_extensions/kinyonga-cv/icons/` |
| Bootstrap Icons (font, as a stylesheet with the font inlined) | MIT | `brand/_extensions/kinyonga-slides/bootstrap-icons/bootstrap-icons.min.css` |
| orange-book Typst template and its Lua filter (the structure Quarto needs to merge a Typst book) | MIT | `brand/_extensions/kinyonga-book/` (`typst-show.typ`, `numbering.typ`, `page.typ`, `orange-book.lua`, `typst/packages/preview/orange-book`); patched: chapters and parts start on the next page, not the next odd page, so the review edition has no blank pages |
| marginalia Typst package | Unlicense | `brand/_extensions/kinyonga-book/typst/packages/preview/marginalia` |
| JetBrains Mono (code font) | SIL Open Font License 1.1 | `brand/fonts/JetBrainsMono-*.ttf` (Regular, Bold), `OFL-JetBrainsMono.txt`; copied into each extension |
