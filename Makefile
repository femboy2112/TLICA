# TLICA archive -- validation harness and PDF reading copies.
#
# The archive is pure Markdown: the foundation (Files 0-5, frozen at v5.5.2),
# the application papers, and the plain-language wiki under docs/. The Markdown is
# authoritative. Three kinds of target:
#
#   validate / links / self-check  -- pure standard-library Python 3, no LaTeX,
#     no third-party packages, no network. Run these constantly.
#   pdfs / foundation-pdfs / pdf   -- render on-demand reading-copy PDFs; these
#     need pandoc + lualatex. PDFs land under output/ and are NOT tracked.
#   wiki / wiki-dry                -- regenerate the GitHub Wiki (a SEPARATE repo,
#     TLICA.wiki.git) as a mirror of docs/, and push it. Network + push. docs/ is
#     authoritative and gated; the Wiki is a generated artifact, like the PDFs.
#
# Run `make validate` after any edit that adds, moves, or links a document, and
# always when registering a new application paper. Run `make help` for the list.

PYTHON ?= python3
OUT    ?= output/pdf

# The GitHub Wiki is a SEPARATE repo (TLICA.wiki.git). docs/ is the source of
# truth; `make wiki` regenerates the Wiki as a mirror of it via build_wiki.py.
WIKI_REMOTE ?= git@github.com:femboy2112/TLICA.wiki.git
WIKI_BUILD  ?= build/wiki

# Current reading version of each application paper. Curated by hand, NOT
# globbed: the archive retains superseded drafts (the earlier Cold Frame
# versions, the referent_routing skeleton, the self_applied working docs)
# beside their successors, so "latest file on disk" is not "current paper."
# Add a line here when a paper is versioned up -- it is part of registering it.
PAPERS := \
  applications/6_temporal_phenomenology.md \
  applications/differentiated_affect_v1_0_2.md \
  applications/free_will_v0_3_0.md \
  applications/agency_architecture_v0_3_0.md \
  applications/out_of_the_cave_v0_1_2.md \
  applications/cold_frame_v0_4_3.md \
  applications/self_applied_architecture_prose_draft_v0_1.md \
  applications/caves_lagrange_points_v0_1_0.md \
  applications/this_is_water_truth_respecting_choice_v0_1_0.md \
  applications/shared_reality_divergent_maps_v0_2_0.md \
  applications/choice_as_filter_v0_1_0.md \
  applications/moreish_ontology_v1_0.md \
  applications/when_the_map_becomes_a_mandate_v0_1_0.md \
  applications/anarchists_cookbook_operating_a_mind_v1_0.md

FOUNDATION := $(wildcard foundation/*.md)

.PHONY: validate links self-check check-terms check-github-math check-github-math-strict check-math-portable mobile-fallback mobile-fallback-check check-controls check-observer check-hemispheres pdfs foundation-pdfs all-pdfs pdf wiki wiki-dry help

## validate: run archive invariants and the observer research replays
validate: links self-check check-terms check-github-math-strict check-math-portable mobile-fallback-check check-controls check-observer check-hemispheres
	@echo "validate: OK (links + self-containment + term pins + GitHub math + portable-math + mobile fallback + controls + observer and population replays)"

## check-controls: exercise math fixtures and receipt mutations
check-controls:
	@$(PYTHON) -I -B -m unittest discover -s tests

## check-observer: replay finite observer witnesses against committed receipts (stdlib)
check-observer:
	@$(PYTHON) -I -B research/principia_observatoris/verify.py

## check-hemispheres: replay the interacting-observer experiments and raw export
check-hemispheres:
	@$(PYTHON) -I -B research/principia_hemisphaeriorum/verify.py

# check-terms GRADUATED into `validate` on 2026-09-08: the terminology sweep
# cleared the debt -- every borrowed math/physics term used >= THRESHOLD times now
# has a dedicated glossary pin -- so drift can no longer re-enter silently. Adding a
# new common borrowed term without a pin will now fail `make validate`. The gate
# still runs standalone via `make check-terms`.

# check-github-math-strict GRADUATED into `validate` on 2026-10-23: the render-repair
# pass cleared the live tree to 0 errors (legacy \(...\) delimiters converted to $/$$,
# \operatorname -> \mathrm, and the setext-shatter class -- a lone =/- line inside a $$
# block, observed turning the line above into an <h1> and shattering the equation on the
# rendered repo -- repaired across 70 files). Error-severity math findings in reader
# front-ends and research dossiers now fail `make validate`, so the breakage cannot
# re-enter silently. Byte-frozen archive trees stay advisory. Still runs standalone via
# `make check-github-math-strict`; the rendered GitHub view remains UNVERIFIED by a static
# gate (that needs a browser), but the tokenization regressions are now gated.

## links: verify every internal Markdown link resolves on disk
links:
	@$(PYTHON) scripts/check_links.py

## self-check: verify the archive links to nothing outside its own tree
self-check:
	@$(PYTHON) scripts/check_self_contained.py

## check-terms: flag borrowed math/physics terms used without a glossary pin
check-terms:
	@$(PYTHON) scripts/check_math_terms.py

# GitHub Markdown math compatibility. STATIC, Markdown-aware scan -- it approximates
# GitHub's MathJax tokenization (catches \operatorname, legacy \(...\) delimiters,
# unclosed $$ blocks) but CANNOT prove a formula renders; the rendered GitHub view stays
# UNVERIFIED until a human/browser looks at it. A passing PDF build is NOT evidence here.
# The self-test (scripts/test_check_github_math.py) calibrates it on committed
# positive/negative/mutation fixtures before any real scan is trusted.

## check-github-math: advisory GitHub-math survey across the whole archive (never fails)
check-github-math:
	@$(PYTHON) scripts/test_check_github_math.py >/dev/null 2>&1 && echo "PASS check_github_math self-test (15 calibration controls)" || { echo "FAIL check_github_math self-test" >&2; exit 1; }
	@$(PYTHON) scripts/check_github_math.py --advisory

## check-github-math-strict: fail on ERROR math findings in reader front-ends (README/docs/applications/current foundation)
check-github-math-strict:
	@$(PYTHON) scripts/test_check_github_math.py >/dev/null 2>&1 || { echo "FAIL check_github_math self-test" >&2; exit 1; }
	@$(PYTHON) scripts/check_github_math.py --min-severity error

# SMPTeX portable-math gate (vendored from femboy2112/SMPTeX; scripts/math_guard.py is
# byte-pristine, scripts/check_math_portable.py is the TLICA wrapper that applies the
# documented carve-outs: fixtures + the docs/github-math/ calibration kit excluded,
# byte-frozen archive advisory, and single-line $$...$$ advisory (GitHub's own docs
# render block math on one line, verified 2026-10-23). It fails on real portability
# defects: table-pipe collisions, unpaired currency $, uncertified macros, bad braces.
# GRADUATED into `validate` 2026-10-23 after the live tree cleared to 0 findings.

## check-math-portable: SMPTeX portable source guard + its unit/mutation controls
check-math-portable:
	@$(PYTHON) -I scripts/test_math_guard.py >/dev/null 2>&1 && echo "PASS math_guard self-test (SMPTeX controls)" || { echo "FAIL math_guard self-test" >&2; exit 1; }
	@$(PYTHON) -I scripts/check_math_portable.py

# The GitHub Android app renders no live MathJax. mobile_fallback.py projects a small
# set of equations to committed PNGs, each pinned to a SHA-256 of its SOURCE TeX so the
# picture cannot silently drift. The CHECK is pure stdlib (no render toolchain) and is
# in `validate`; the BUILD needs Node + mathjax-full, CairoSVG, and Pillow.

## mobile-fallback-check: verify committed Android-app PNG fallbacks still match their sources (stdlib)
mobile-fallback-check:
	@$(PYTHON) -I scripts/mobile_fallback.py --deck all

## mobile-fallback: regenerate the Android-app PNG fallbacks (needs Node + mathjax-full + CairoSVG + Pillow)
mobile-fallback:
	@$(PYTHON) scripts/mobile_fallback.py --build --deck all

## pdfs: render current application papers to reading-copy PDFs (needs pandoc+lualatex)
pdfs:
	@bash scripts/build_pdf.sh $(OUT) $(PAPERS)

## foundation-pdfs: render the frozen foundation (Files 0-5) to PDFs
foundation-pdfs:
	@bash scripts/build_pdf.sh $(OUT) $(FOUNDATION)

## all-pdfs: render the foundation and every current application paper
all-pdfs:
	@bash scripts/build_pdf.sh $(OUT) $(FOUNDATION) $(PAPERS)

## pdf: render one file, e.g. `make pdf FILE=applications/free_will_v0_3_0.md`
pdf:
	@test -n "$(FILE)" || { echo "usage: make pdf FILE=path/to/doc.md" >&2; exit 2; }
	@bash scripts/build_pdf.sh $(OUT) $(FILE)

## wiki: regenerate the GitHub Wiki mirror from docs/ and push it (network; separate repo)
wiki:
	@bash scripts/publish_wiki.sh "$(WIKI_REMOTE)" "$(WIKI_BUILD)"

## wiki-dry: regenerate + commit the Wiki mirror under build/wiki, but do NOT push
wiki-dry:
	@bash scripts/publish_wiki.sh "$(WIKI_REMOTE)" "$(WIKI_BUILD)" --dry-run

## help: list the available targets
help:
	@grep -E '^## ' $(MAKEFILE_LIST) | sed 's/^## /  /'
