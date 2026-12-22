# Contributing to Kinyonga

This guide is for people who want to change the kit itself. If you only want to create documents, the [README](README.md) is all you need.

## Set up

You need [uv](https://docs.astral.sh/uv/) installed.

```bash
git clone https://github.com/sambaiga/kinyonga
cd kinyonga
uv sync        # install the tools
make hooks     # turn on the checks before each commit
```

## Make a change

1. Create a branch. Do not work on `main`.
2. Make your change. If you edit `brand.yml`, run `make brand` afterwards.
3. Run `make check`. It must pass.
4. If you changed how a document looks, run `make verify` too.
5. Commit with a [conventional commit](https://www.conventionalcommits.org) message, such as `fix: correct the letter margin`.
6. Open a pull request.

| Command | What it does |
|---|---|
| `make brand` | Updates every copy of the brand from `brand.yml`, then checks them |
| `make check` | Runs the code checks, brand checks and fast tests |
| `make verify` | Creates a project from each profile, renders it and checks the result. Needs poppler, `rsvg-convert` and TinyTeX |
| `make fmt` | Fixes code style |

[CLAUDE.md](CLAUDE.md) has the full coding rules. Read [docs/traps.md](docs/traps.md) before you change a design: it lists problems already met and how to solve them.

## Where things are

| Folder or file | What it holds |
|---|---|
| `brand/` | The brand and the Quarto designs, laid out like the root of a generated project (see below) |
| `brand/brand.yml` | The one place for colours, fonts and logo |
| `brand/kinyonga.yml` | The colour pairs that the contrast check tests |
| `brand/_extensions/` | The Quarto design of each document type |
| `brand/assets/`, `brand/fonts/`, `brand/icons/` | Logos, fonts and icons |
| `brand/shared/` | Styles used by both the slides and the book |
| `brand/tokens/` | Colour files made from `brand.yml`. Do not edit these by hand |
| `profiles/` | The starting files of each document type, plus `base`, which they all share |
| `kinyonga/` | The Python code: the generator and the brand tools |
| `config/` | Settings for the spelling and secret-scanning checks |
| `skills/` | The Claude skill for this kit. Run `skills/install.sh` to link it into `~/.claude/skills` |
| `tests/` | The tests |

`brand/` has the same shape as a generated project, so `kinyonga sync` and `kinyonga check` work on it exactly as they do in a new project (`make brand` runs them with `--project brand`).

Files in `brand/assets/` are copied into every new project, so keep README pictures in `docs/images/`.

The logos are drawn by a script. To change them, edit `scripts/branding/make_logos.py`, run `uv run python scripts/branding/make_logos.py`, then run `make brand`.

## Publish a new release

```bash
uv run cz bump --changelog   # raise the version, update CHANGELOG.md, create the tag
git push --follow-tags       # the new tag starts the PyPI publishing workflow
```
