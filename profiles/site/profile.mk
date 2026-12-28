# Extra targets of the site profile, included by the Makefile. A website is rendered as one project, not file by file.

DOCS := site
PREVIEW :=

site:  ## Render the whole website into rendered_output
	$(QUARTO) render

audit:  ## Render the site, then check every page for search, access and third-party requests
	$(QUARTO) render
	uv run python -m tools.kn site-audit
