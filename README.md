<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo-dark.svg">
    <img src="assets/logo.svg" alt="kinyonga: one brand, every document" width="480">
  </picture>
</p>

<p align="center">
  <strong>Start every new document already looking right.</strong><br>
  Five ready-made document types, one shared brand, and a one-command generator.
</p>

<table align="center">
  <tr>
    <td align="center"><a href="docs/images/letter.png"><img src="docs/images/letter.png" alt="Sample letter with a logo, the receiver's address and a signature" width="160"></a></td>
    <td align="center"><a href="docs/images/cv.png"><img src="docs/images/cv.png" alt="Sample CV with a summary, experience, education and skills" width="160"></a></td>
    <td align="center"><a href="docs/images/slides.png"><img src="docs/images/slides.png" alt="Two sample slides: a blue divider and a slide with a chart" width="160"></a></td>
    <td align="center"><a href="docs/images/onepager.png"><img src="docs/images/onepager.png" alt="Sample one-page explainer with numbered sections and a figure" width="160"></a></td>
    <td align="center"><a href="docs/images/book.png"><img src="docs/images/book.png" alt="Sample book chapter with a chart, a table and a remark box" width="160"></a></td>
  </tr>
  <tr>
    <td align="center"><strong>Letter</strong></td>
    <td align="center"><strong>CV</strong></td>
    <td align="center"><strong>Slides</strong></td>
    <td align="center"><strong>One-pager</strong></td>
    <td align="center"><strong>Book</strong></td>
  </tr>
</table>

<p align="center"><sub>These are the sample documents that Kinyonga creates. Click one to see it larger.</sub></p>

## What is Kinyonga?

*Kinyonga* is Swahili for **chameleon**, the animal that changes its colour to fit its surroundings but always stays the same animal.

Your documents can work the same way. A letter, a CV and a slide deck look different, but they should all clearly come from the same person or team. With Kinyonga you set your fonts, colours and logo once, and every document follows.

**In short:** Kinyonga is a starter kit for documents. You write the words. It takes care of the look.

It uses [Quarto](https://quarto.org), a free tool that turns plain text files into PDFs, web pages and slides. Its sister project, [Kobe](https://github.com/sambaiga/kobe), does the same job for Python projects.

## Who is it for?

| If you are... | Kinyonga gives you... |
|---|---|
| **A job seeker** | A matching CV and cover letter, with a CV that hiring software can read |
| **A researcher or student** | Slides, one-page summaries and full books that share one style |
| **A team lead** | One brand file, so every document from the team looks the same |

## Quick start

You need [uv](https://docs.astral.sh/uv/) installed. You do **not** need to install Quarto: each project installs the right version for itself.

**1. Create a project**

```bash
uvx --from git+https://github.com/sambaiga/kinyonga kinyonga new my-letter --profile letter --author "Your Name" --email you@example.org
```

This needs no clone. It creates the folder `my-letter` with everything inside.

<details>
<summary><strong>Prefer to clone the repository first?</strong></summary>

<br>

```bash
git clone https://github.com/sambaiga/kinyonga
cd kinyonga
uv run python new.py my-letter --profile letter --author "Your Name" --email you@example.org
```

</details>

**2. Make your first PDF**

```bash
cd my-letter
uv sync        # install everything, Quarto included
make check     # check the brand, fonts, colours and spelling
make all       # create the document
```

Your letter is now in `rendered_output/letter.pdf`.

**3. Make it yours**

| Edit this file | To change |
|---|---|
| `letter.qmd` | The words of your letter |
| `profile.yml` | Your name, email, phone and links |
| `brand.yml` | Colours, fonts and logo (run `make sync` afterwards) |

Run `make preview` to see your changes live as you write.

<details>
<summary><strong>On Windows</strong></summary>

<br>

Step 1 works as written, because `uvx` runs on Windows. The `make` command is not installed on Windows by default. You have three choices:

- **WSL.** Use the Windows Subsystem for Linux and follow this guide unchanged.
- **Install make.** For example `winget install ezwinports.make`, then use `make` as shown.
- **Skip make.** Every `make` command is a short `uv run` command. Run it from the project folder:

| Instead of | Run |
|---|---|
| `make sync` | `uv run python -m tools.kn sync` |
| `make check` | `uv run python -m tools.kn check` and then `uv run codespell` |
| `make all` | `uv run quarto render letter.qmd` (use the name of your own file) |
| `make preview` | `uv run quarto preview letter.qmd` |
| `make book` | `uv run quarto render` |
| `make review` | `uv run quarto render --profile review --to kinyonga-book-typst` |
| `make ats` | `uv run quarto render cv.qmd --to kinyonga-cv-typst -M ats:true -o cv-ats.pdf` |
| `make timing` | `uv run python -m tools.kn timing deck.qmd` |

`make press` and `make clean` use Unix tools, so on Windows use WSL for them. We have tested these commands on macOS only.

</details>

## Choose your document

Pick a type with `--profile`:

| Profile | Best for | You get | Write in |
|---|---|---|---|
| **`letter`** | Formal letters with your letterhead | PDF | `letter.qmd` |
| **`cv`** | Job applications | PDF and web page | `cv.yml` |
| **`slides`** | Talks and lectures | Web slides | `deck.qmd` |
| **`onepager`** | Explaining one idea in a page or two | PDF | `onepager.qmd` |
| **`book`** | Long work with chapters and references | Web book and PDF | `index.qmd`, `ch1.qmd` |

Create your document with `make all`. For a book, use `make review` for a fast draft and `make book` for the final version (it builds the web and print editions together).

<details>
<summary><strong>More about the <code>cv</code> profile</strong></summary>

<br>

- You write your details once in `cv.yml`. The PDF and the web page are both made from it.
- The PDF meets the PDF/UA accessibility standard, so screen readers can follow it.
- `make ats` creates an extra version for applicant tracking systems (ATS, the software many employers use to read CVs). It uses written labels instead of icons.

</details>

<details>
<summary><strong>More about the <code>slides</code> profile</strong></summary>

<br>

- Built with reveal.js, so the slides open in any web browser.
- Comes with a cover, section dividers, cards, key numbers, a takeaway bar and tables.
- `make timing` adds up your planned speaking time. Write a time such as `[1:30]` in the speaker notes of each slide.
- The click-by-click PDF (`slides clicks`) and the phone remote (`slides remote`) are in the separate `slides-template` project. Both work on the finished deck.

</details>

<details>
<summary><strong>More about the <code>onepager</code> profile</strong></summary>

<br>

It has a title and subtitle, numbered sections, and your name and contact details in the footer. You can also add these blocks:

| Block | Write |
|---|---|
| Key message box | `::: key` |
| Figures side by side | `::: {.grid columns="1fr 1fr"}`, with one inner block for each figure |
| Line of sources | `::: sources` |

</details>

<details>
<summary><strong>More about the <code>book</code> profile</strong></summary>

<br>

A book comes in three editions:

| Edition | Command | Best for |
|---|---|---|
| **Web** (HTML) | `make book` | Reading online |
| **Print** (LaTeX PDF) | `make book` (same command) | The final version, with cover, contents, running heads and back page |
| **Review** (Typst PDF) | `make review` | Fast drafts while you write |

The print edition needs two more tools:

- A LaTeX engine: `uv run quarto install tinytex`
- `rsvg-convert`, from the librsvg package, for SVG figures

`make press` turns the print edition into a CMYK PDF for a printing company. It needs Ghostscript.

</details>

## How it keeps documents consistent

- **The same result on every computer.** Each project uses one fixed version of Quarto.
- **Mistakes are caught early.** `make check` finds missing fonts, colours that are hard to read, brand files that do not match, and spelling mistakes.
- **GitHub checks too.** It creates your documents again on every pull request and every change to `main`.

<details>
<summary><strong>Technical details</strong></summary>

<br>

**Brand**
- Quarto reads `brand.yml` directly for Typst, HTML and reveal.js.
- `make sync` writes the colour files that LaTeX, SCSS and CSS need. It also copies the brand and fonts into the extension.

**Identity**
- Contact details sit under `identity` in `profile.yml`, because Quarto already uses names such as `website` and `profile` for other things.

**Fixed versions**
- `quarto-cli>=1.11,<1.12` is set in `pyproject.toml`. Commit the `uv.lock` file that `uv sync` creates.
- `make` finds your `.qmd` files by itself, so `make letter` works as soon as `letter.qmd` exists.

**Checks**
- Every copy of the brand matches `brand.yml`, and the colour files are up to date.
- All fonts are present and listed in `format-resources`.
- The text and background colours in `kinyonga.yml` meet the WCAG AA contrast standard.
- `make hooks` turns on checks before each commit, using `prek`. One of them rejects commit messages with AI co-author lines.

</details>

## Good to know

- **A new project is a snapshot.** It does not update when Kinyonga changes. To update an older project, compare it with a newly created one.
- **Add your own name.** Without `--author` and `--email`, a new project uses the details of Kinyonga's author. You can correct them later in `profile.yml`.
- **Project names** use lower-case letters, numbers and single hyphens, such as `my-cv`.

## Contributing

Want to change Kinyonga itself? See [CONTRIBUTING.md](CONTRIBUTING.md) for the setup, the folder guide and the release steps.

## License

Apache-2.0. See [LICENSE](LICENSE). Fonts, icons and templates made by others are listed in [THIRD_PARTY.md](THIRD_PARTY.md).
