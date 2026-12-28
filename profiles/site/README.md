# Sample project

A personal website with a home page, an about page, a blog, projects, talks and publications. It is built with [Quarto](https://quarto.org) in the kinyonga brand.

## Make it yours

1. Put your name, email and links under `identity` in `profile.yml`, with your ORCID, the address of your PGP key and its fingerprint for the footer. If you have none of these, delete the line in `profile.yml` and its link in the `page-footer` of `_quarto.yml`.
2. Set `site-url` and `repo-url` in `_quarto.yml` (a new project already has them) and the links in the navbar.
3. Replace `files/cv.pdf` with your CV (make one with `kinyonga new my-cv --profile cv`) and set `schedule` in `profile.yml` to your booking page. Replace `assets/avatar.svg` with your photo and `images/social.png` (1200 by 630) with your own share card.
4. Rewrite `index.qmd` and `about.qmd`. Edit the slides of the home page in `highlights.yml` and delete the file's entries if you have nothing to highlight.

## Add content

| To add | Do this |
|---|---|
| A blog post | Create `blog/posts/<name>/index.qmd` with `title`, `date`, `description` and `categories` |
| A project | Create `projects/items/<name>.qmd` in the same way |
| A highlight on the home page | Add a slide to `highlights.yml` (tag, title, description, link and an optional background image) |
| A piece of news | Add an entry to `news.yml` (date, title, a short category and a link); the home page shows the five newest |
| A piece of software | Add an entry to `software/software.yml` (title, group, area, description, status, and optional logo, PyPI package, GitHub, docs, site, post and paper links). Cards are grouped under Libraries, Tooling and Community, show the install command with a copy button, and get area filters once there are more than six |
| A talk | Add an entry to `talks/talks.yml` (year, venue, type, topic, and optional slides, video and event links) |
| A publication | Add an entry to `publications/publications.yml` (year, type, venue, and optional abstract, PDF, DOI and code links) |

Talks and publications are grouped by year, with chips for the type, a topic menu and a search box. Both pages read their data files, so you never edit the page itself. Put `**double asterisks**` around your own name in `authors` to show it in bold.

Add `draft: true` to a post to keep it out of the published site.

## Work on it

| Command | What it does |
|---|---|
| `make preview` | Opens a live preview that reloads when you save |
| `make site` | Builds the whole site into `rendered_output/` |
| `make audit` | Builds the site and checks titles, descriptions, image text, links and the files search engines need |
| `make check` | Checks the brand files, fonts and spelling |

On Windows without `make`, use `uv run quarto preview` and `uv run quarto render`.

## Publish on GitHub Pages

1. Push the project to GitHub. Name the repository `<your-user>.github.io` for a site at the root of your address. Create the project under that name as well, so that `site-url` has no folder after it.
2. Open **Settings > Pages** and choose **GitHub Actions** as the source.
3. Push to `main`. The workflow builds the site, audits it and publishes it. A pull request builds and audits without publishing.

## Design

The look follows one small system, in `_extensions/kinyonga-site/scss/_site-tokens.scss`: a 1.25 type scale, an 8px spacing grid, three radii, a resting and a lifted shadow, and two motion speeds. Colours come only from the brand tokens, text pairs meet WCAG AA contrast in the light and the dark theme (`make check` tests them), every control is at least 2.25rem high, and motion stops for readers who ask for less of it. Change the brand in `brand.yml` rather than the theme files.
