<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="brand/assets/logo-dark.svg">
    <img src="brand/assets/logo.svg" alt="kinyonga: one brand, every document" width="480">
  </picture>
</p>

<p align="center">
  <strong>Start every new document already looking right.</strong><br>
  Six ready-made Quarto templates (CV, letter, slides, one-pager, book and website), one shared brand, and a one-command generator.
</p>

<p align="center">
  <a href="https://github.com/sambaiga/kinyonga/actions/workflows/ci.yaml"><img alt="CI" src="https://github.com/sambaiga/kinyonga/actions/workflows/ci.yaml/badge.svg"></a>
  <img alt="Python" src="https://img.shields.io/badge/python-3.12%20%7C%203.13-0369a1">
  <a href="LICENSE"><img alt="License" src="https://img.shields.io/badge/license-Apache--2.0-0369a1"></a>
  <a href="https://github.com/astral-sh/ruff"><img alt="Ruff" src="https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json"></a>
  <a href="https://github.com/astral-sh/uv"><img alt="uv" src="https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json"></a>
  <a href="https://www.conventionalcommits.org"><img alt="Conventional Commits" src="https://img.shields.io/badge/commits-conventional-1e293b"></a>
</p>

<table align="center">
  <tr>
    <td align="center"><a href="docs/images/letter.png"><img src="docs/images/letter.png" alt="Sample letter with a logo, the receiver's address and a signature" width="160"></a></td>
    <td align="center"><a href="docs/images/cv.png"><img src="docs/images/cv.png" alt="Sample CV with a summary, experience, education and skills" width="160"></a></td>
    <td align="center"><a href="docs/images/slides.png"><img src="docs/images/slides.png" alt="Two sample slides: a blue divider and a slide with a chart" width="160"></a></td>
    <td align="center"><a href="docs/images/onepager.png"><img src="docs/images/onepager.png" alt="Sample one-page explainer with numbered sections and a figure" width="160"></a></td>
    <td align="center"><a href="docs/images/book.png"><img src="docs/images/book.png" alt="Sample book chapter with a chart, a table and a remark box" width="160"></a></td>
    <td align="center"><a href="docs/images/site.png"><img src="docs/images/site.png" alt="Sample personal website with a navbar, a highlights carousel and a news list" width="160"></a></td>
  </tr>
  <tr>
    <td align="center"><strong>Letter</strong><br><sub>PDF</sub></td>
    <td align="center"><strong>CV</strong><br><sub>PDF and web</sub></td>
    <td align="center"><strong>Slides</strong><br><sub>Web slides</sub></td>
    <td align="center"><strong>One-pager</strong><br><sub>PDF</sub></td>
    <td align="center"><strong>Book</strong><br><sub>Web and PDF</sub></td>
    <td align="center"><strong>Website</strong><br><sub>Web</sub></td>
  </tr>
</table>

<p align="center"><sub>These are the sample documents that Kinyonga creates. Click one to see it larger, or <a href="https://sambaiga.github.io/kinyonga/">open the live samples</a>: the web book, the slides, the website and the PDFs.</sub></p>

## What is Kinyonga?

*Kinyonga* is Swahili for **chameleon**, the animal that changes its colour to fit its surroundings but always stays the same animal.

Your documents can work the same way. A letter, a CV, a slide deck and a book look different, yet the people who receive them should see at once that they come from the same person or team. With Kinyonga you set your logo, colours, fonts and contact details once, and every document follows.

| You set once | In | It then appears in |
|---|---|---|
| **Logo** | `brand.yml` | Letter, CV, slides, one-pager and book |
| **Colours** | `brand.yml` | Every document: headings, links, tables, boxes and slides |
| **Fonts** | `brand.yml` | Every document, in print and on screen (Jost for headings, Libre Franklin for text) |
| **Name and contact details** | `profile.yml` | Letter, CV and one-pager |

Change a colour or swap the logo, run `make sync`, and the next document you create carries the change. A check (`make check`) fails if a copy of the brand drifts, if a font is missing or if a text colour is hard to read, so the documents stay consistent.

**In short:** Kinyonga is a starter kit for documents. You write the words. It takes care of the look.

It uses [Quarto](https://quarto.org), a free tool that turns plain text files into PDFs, web pages and slides. Its sister project, [Kobe](https://github.com/sambaiga/kobe), does the same job for Python projects.

### Built on

<p>
  <a href="https://quarto.org"><img alt="Quarto" src="https://img.shields.io/badge/Quarto-1e293b?logo=quarto&logoColor=white"></a>
  <a href="https://typst.app"><img alt="Typst" src="https://img.shields.io/badge/Typst-1e293b?logo=typst&logoColor=white"></a>
  <a href="https://www.latex-project.org"><img alt="LaTeX" src="https://img.shields.io/badge/LaTeX-1e293b?logo=latex&logoColor=white"></a>
  <a href="https://revealjs.com"><img alt="reveal.js" src="https://img.shields.io/badge/reveal.js-1e293b?logo=revealdotjs&logoColor=white"></a>
  <a href="https://docs.astral.sh/uv/"><img alt="uv" src="https://img.shields.io/badge/uv-1e293b?logo=uv&logoColor=white"></a>
  <img alt="Python" src="https://img.shields.io/badge/Python-1e293b?logo=python&logoColor=white">
</p>

## Who is it for?

| If you are... | Kinyonga gives you... |
|:--|:--|
| **A job seeker** | A matching CV and cover letter, with a CV that hiring software can read |
| **A researcher or student** | Slides, one-page summaries, full books and a personal website that share one style |
| **A team lead** | One brand file, so every document from the team looks the same |

## Quick start

**Before you start: install uv and git**

[uv](https://docs.astral.sh/uv/getting-started/installation/) is the tool that sets up Python, Quarto and every other dependency for you. It also provides `uvx`, which runs Kinyonga without installing it. You do **not** need to install Python or Quarto yourself: each project installs the right versions for itself. Follow the [uv installation guide](https://docs.astral.sh/uv/getting-started/installation/) for your system, then check that it works with `uv --version`.

You also need [git](https://git-scm.com/downloads), because `uvx` downloads Kinyonga from GitHub.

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
| `make site` (website) | `uv run quarto render` |
| `make audit` (website) | `uv run quarto render` and then `uv run python -m tools.kn site-audit` |

`make press` and `make clean` use Unix tools, so on Windows use WSL for them. We have tested these commands on macOS only.

</details>

## Choose your document

Pick a type with `--profile`:

| Profile | Best for | You get | You write in | Sample |
|---|---|---|---|---|
| **`letter`** | Formal letters with your letterhead | PDF | `letter.qmd` | [PDF](docs/samples/letter.pdf) |
| **`cv`** | Job applications | PDF and web page | `cv.yml` | [PDF](docs/samples/cv.pdf) |
| **`slides`** | Talks and lectures | Web slides | `deck.qmd` | [Web slides](https://sambaiga.github.io/kinyonga/slides/deck.html) |
| **`onepager`** | Explaining one idea in a page or two | PDF | `onepager.qmd` | [PDF](docs/samples/onepager.pdf) |
| **`book`** | Long work with chapters and references | Web book and PDF | `index.qmd`, `ch1.qmd` | [Web book](https://sambaiga.github.io/kinyonga/book/), [PDF](docs/samples/book.pdf) (review edition) |
| **`site`** | A personal website with blog, projects, software, talks and publications | Website | `index.qmd`, `about.qmd`, `blog/` | [Website](https://sambaiga.github.io/kinyonga/site/), see [Create a website](#create-a-website) |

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

## Create a website

The `site` profile is a personal website. Its home page has a highlights carousel and your latest news, and it also has an about page, a blog, projects, software, talks and publications. It comes with a light navbar and your logo, search, a dark mode, filterable card listings, a feed, a sitemap, the tags that search engines and social networks read, a CC BY 4.0 licence line in the footer and on every post, and an audit (`make audit`) that checks the finished site.

```bash
uvx --from git+https://github.com/sambaiga/kinyonga kinyonga new my-site --profile site --owner <your-github-user> --author "Your Name" --email you@example.org
cd my-site
uv sync
make preview
```

`--owner` sets the web address (`https://<your-github-user>.github.io/my-site`) in the canonical links and the sitemap. Then:

- Edit your name, links, ORCID, PGP key and booking page in `profile.yml`, and the home and about pages in `index.qmd` and `about.qmd`. The about page has Download CV and Schedule a chat buttons: put your CV in `files/cv.pdf` (make one with the `cv` profile).
- Add a post under `blog/posts/` and a project under `projects/items/`. Highlights, news and software are lists in `highlights.yml`, `news.yml` and `software/software.yml`. Talks and publications are lists in `talks/talks.yml` and `publications/publications.yml`, grouped by year, with slides, video, abstract, PDF, DOI and code buttons and filters.
- Run `make audit` to build the site and check titles, descriptions, image text, links and the sitemap.
- Publish it with the steps below.

For a personal site at the root of your address, name the project `<your-github-user>.github.io`. The generator then writes `https://<your-github-user>.github.io` as the site address, with no folder after it:

```bash
uvx --from git+https://github.com/sambaiga/kinyonga kinyonga new <your-github-user>.github.io --profile site --owner <your-github-user> --author "Your Name" --email you@example.org
```

On Windows without `make`, use `uv run quarto preview` and `uv run quarto render`. The generated project has its own `README.md` with the details.

## Publish on GitHub Pages

The `book`, `slides` and `site` profiles come with a `pages.yaml` workflow that builds the web version and publishes it on GitHub Pages. You set it up once:

1. Push your project to a new GitHub repository.
2. Open **Settings > Pages** and choose **GitHub Actions** as the source.
3. Push to `main`. The workflow renders the document and publishes it at `https://<your-user>.github.io/<repository>/`. A pull request builds the site without publishing it.

A repository named `<your-user>.github.io` is published at `https://<your-user>.github.io/` instead, which suits a personal site.

To see the result on your own computer first, run `uv run quarto render --to kinyonga-book-html` for a book, or `make all` for slides, and open the file in `rendered_output/`.

## How it keeps documents consistent

- **The same result on every computer.** Each project uses one fixed version of Quarto.
- **Mistakes are caught early.** `make check` finds missing fonts, colours that are hard to read, brand files that do not match, and spelling mistakes.
- **GitHub checks too.** Every new project comes with a GitHub workflow that creates your documents again on every pull request and every change to `main`.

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
- **Add your own name.** Without `--author` and `--email`, a new project uses the details of Kinyonga's author, Anthony Faustine. You can correct them later in `profile.yml`.
- **Project names** use lower-case letters, numbers and single hyphens, such as `my-cv`.

## Contributing

Want to change Kinyonga itself? See [CONTRIBUTING.md](CONTRIBUTING.md) for the setup, the folder guide and the release steps.

## License

Copyright 2026 Anthony Faustine. Apache-2.0, see [LICENSE](LICENSE) and [NOTICE](NOTICE). Fonts, icons and templates made by others are listed in [THIRD_PARTY.md](THIRD_PARTY.md).
