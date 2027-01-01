# Changelog

All notable changes to this project will be documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).
This project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

---

## [Unreleased]

### Added

- Support for Python 3.15 (classifier, CI test matrix).
- `release_blog.yaml` and `scripts/release_blog.py`: on the 1st of each month, if a new scvi-tools or scviva-tools
  release series (1.6, 0.2, ...) came out, Claude drafts its blog post, with figures from the tutorials, and a pull
  request is opened on the website repository. A post covers everything released since the previous one (1.6: 1.5.1 to
  1.6.0), read at the release tag. Patch releases never get a post of their own. A manual run with a version writes
  the post of that series.
- `sync_scvi_colab_knowledge.yaml` and `scripts/extract_scvi_colab_docs.py`: monthly sync of the scvi-colab README and
  `install` API reference (new `colab` extra). Previously only its GitHub issues and pull requests were covered.
- The background and use-case pages of the scviva-tools user guide are now part of the knowledge base.

### Fixed

- The `scviva` extra required `scviva-tools>=0.18`, which does not exist, so `scvi-tools-mcp[scviva]` could not be
  installed and the monthly scviva-tools knowledge sync failed. It now requires `>=0.1.8`.

## [0.1.8] - 2026-12-01

### Changed

- The documentation is built with `scverse-doc` on Sphinx 9 (replacing furo), following scverse/scvi-tools#4091:
  the scverse theme and extension stack, and the shared sidebar layout: Getting started (installation), Guides (FAQ,
  architecture), Reference (API, model references) and Project (changelog, a new citation page, GitHub, PyPI,
  Discourse, scvi-tools docs). Intersphinx uses the scverse-doc registry.

### Fixed

- `recommend_model` now proposes the scviva-tools spatial models: new tasks `spatial_denoising` (ResolVI),
  `niche_analysis` (scVIVA), `cell_communication` (Harreman) and `spatial_signature_scoring` (VISION), and
  `data_type="spatial"` ranks ResolVI/scVIVA first for integration, embedding, annotation and DE.
- `get_api_reference` and `search_api` also search the scviva-tools API reference (Harreman, VISION, ResolVI,
  scVIVA, ...), including class-name lookups such as `VisionAnalysis.compute_signatures`.
- VISION (`scviva.tools.vision.VisionAnalysis`) added to the scviva-tools knowledge and `get_scviva_model`; the
  Harreman and VISION API references now include their public methods (`setup`, `compute_*`, ...).
- scVIVA tutorials served by `get_tutorial`/`get_scviva_tutorial` carry a note that `gpc.confident_genes` is only
  set by `DifferentialExpressionResults.plot()`, with an equivalent that works without plotting.
- `release.yaml`: the GitHub release step no longer fails when the release already exists (e.g. created via "Draft a
  new release" in the GitHub UI, which also pushes the triggering tag); it then attaches the built distributions
  instead of trying to create the release again.
- GitHub Discussions snapshots now exclude bot-authored discussions, comments and replies, like issues and PRs
  (human replies to a bot comment are kept).
- Docs: recency-weighted ranking is documented as applying to the Discourse/GitHub snapshots only (website pages are
  searched like other docs and are not part of `get_faq`), and the refresh examples export `GITHUB_TOKEN` so every
  command, including single-repo refreshes, also updates Discussions.

## [0.1.7] - 2026-11-01

### Fixed

- `scripts/scrape_external.py` no longer drops community knowledge on each monthly refresh. Previously it kept
  only the top 30 Discourse threads by views from the first listing page (so e.g. "Correct way to run SOLO for
  doublet detection" fell out) and overwrote `github_issues.md`, which had been empty since June.
- `refresh_knowledge.yaml` change detection now also picks up newly created (untracked) snapshot files.
- `search_knowledge` no longer ranks the large community snapshot files as single documents (which let them dominate
  every query while exposing only one line per file). GitHub/Discourse entries are now split out and ranked
  individually, and listed in their own "Community" section with title, date, link and best-matching line, so they
  no longer push curated model/tutorial docs out of the results. `get_faq` uses the same ranking for its community
  part.
- GitHub PR snapshots now include review summaries and inline code-review comments (previously only conversation
  comments), merged chronologically with the conversation.
- The `ruff`/`ruff-format` pre-commit hooks no longer touch `src/scvi_tools_mcp/knowledge/`: they rewrote Python code
  blocks quoted in GitHub/Discourse posts (e.g. `'counts'` -> `"counts"`), altering user code and causing churn on
  every refresh. Affected snapshots were re-scraped verbatim.
- GitHub Discussions: comments and replies are now fully paginated. Previously a discussion with more than 100
  comments or 50 replies to one comment was silently truncated, and the truncated copy replaced the stored entry.

### Added

- `scripts/sync_websites.py`: blog posts and pages of the scvi-tools (`scverse/scvi-tools-site`) and scviva-tools
  (`YosefLab/scviva-tools-website`) websites in `knowledge/websites/`, searchable via `search_knowledge`. Run monthly
  by `refresh_knowledge.yaml`; files are added or updated, never deleted.

### Changed

- Discourse, GitHub issue, PR and Discussion snapshots are now accumulative: every run merges into the existing files,
  and entries are only pruned once their last activity is more than 3 years old.
- Both scrapers are incremental: the first run builds a 3-year baseline, later runs only fetch what changed since
  the newest stored entry, so monthly refreshes are light.
- Discourse: every thread is stored with all of its posts.
- Community search results are weighted by recency (weight halves per year of age, floor 1/8): among threads that
  answer a question equally well, the most recent answer ranks first, while a clearly better older match still wins.
- `scripts/scrape_external.py` CLI: `--only {github,discourse}`, `--repo`, and `--since` to re-fetch (backfill)
  GitHub items from a given time instead of resuming from the stored cursor.
- GitHub: open and closed issues, PRs (bots excluded) and Discussions with all comments, fetched incrementally and
  resuming after rate limits, for scvi-tools, scvi-tutorials, scviva-tools, scib-metrics, scvi-colab and
  scvi-hub-models. Snapshots are written per repo to `knowledge/faq/github_<repo>_{issues,pulls,discussions}.md`;
  the old `github_issues.md` is folded into the scvi-tools files.

## [0.1.6] - 2026-09-10

### Added

- scviva-tools knowledge source and tools — the companion spatial toolkit (ResolVI, DestVI, scVIVA, GIMVI, DiagVI, Stereoscope, Tangram, Harreman):
  - `knowledge/scviva_tools/models/`, `knowledge/scviva_tools/api/`, and `knowledge/scviva_tools/tutorials/` bundled offline snapshot
  - `list_scviva_models`, `get_scviva_model`, `list_scviva_tutorials`, `get_scviva_tutorial` MCP tools
  - `scripts/extract_scviva_api_docs.py` and monthly `sync_scviva_tools_knowledge.yaml` / `sync_scviva_tools_tutorials.yaml` refresh workflows
- scib-metrics knowledge source and tools — accelerated integration-benchmarking metrics (12 metric functions plus the `Benchmarker`/`BioConservation`/`BatchCorrection` orchestration classes):
  - `knowledge/scib_metrics/api/` and `knowledge/scib_metrics/tutorials/` bundled offline snapshot
  - `list_scib_metrics`, `get_scib_metric`, `list_scib_metrics_tutorials`, `get_scib_metrics_tutorial` MCP tools
  - `scripts/extract_scib_metrics_api_docs.py` and monthly `sync_scib_metrics_knowledge.yaml` / `sync_scib_metrics_tutorials.yaml` refresh workflows
- `scripts/_apidoc_utils.py` — shared class/function signature and docstring extraction helpers, used by `extract_api_docs.py` and the two new extraction scripts
- `optional-dependencies.scviva` and `optional-dependencies.scib` extras in `pyproject.toml`

## [0.1.5] - 2026-07-27

### Added

- `.github/dependabot.yml` — weekly grouped updates for GitHub Actions
- `.editorconfig` and `.vscode/` (settings, extensions, launch configs) for consistent contributor tooling
- `zizmor`, `pyproject-fmt`, and `check-merge-conflict` pre-commit hooks
- Structured YAML issue forms (`bug_report.yml`, `feature_request.yml`) replacing the old Markdown templates
- Changelog and package API reference pages in the Read the Docs documentation

### Changed

- Adopted the parts of the scverse cookiecutter template refresh that fit this repo: `pyproject.toml` dev/doc extras moved to `[dependency-groups]`, hardened and digest-pinned `test.yaml`/`release.yaml`, `fail_on_warning` enabled for the Read the Docs Sphinx build
- Dropped Python 3.11 support; now supports 3.12, 3.13, and 3.14 (default 3.13)
- Bumped pinned GitHub Actions versions (`actions/checkout` v4 → v5, `actions/setup-python` v5 → v6) across all workflows
- Updated copyright notice in `docs/conf.py`
- Enhanced `README.md` and `docs/installation.md` with Claude Code and OpenAI Codex MCP integration instructions
- Standardized the human-facing project name as **scVI-Tools MCP**

### Fixed

- HTML rendering of the architecture block diagram on Read the Docs
- Set `GH_REPO` in the GitHub release job so `gh release create` can resolve the repository without a checkout
- Updated development installation commands to install the PEP 735 `dev` dependency group
- Encoded issue-form labels as arrays so GitHub accepts and displays both forms

## [0.1.4.1] - 2026-07-02

### Fixed

- Added the `fastmcp[server]` extra to `pyproject.toml` — installs the `starlette` dependency required by fastmcp/mcp that was missing

## [0.1.4] - 2026-07-02

### Changed

- License changed from MIT to BSD 3-Clause, with badge added to `README.md`
- Knowledge base refreshed via the automated monthly sync workflows (external knowledge snapshot, scvi-tools model docs, tutorials, Hugging Face Hub snapshot)

---

## [0.1.3] - 2026-06-18

### Added

- DiagVI spatial proteomics + transcriptomics tutorials under `knowledge/tutorials/multimodal/`
- 20 scvi skill SKILL.md files + scvi-tools plugin SKILL.md + 12 reference docs in `knowledge/skills/`
- `docs/installation.md`, `docs/faq.md`, `docs/references.md`, `docs/references.bib`
- `.codecov.yaml`, `.markdownlint.yaml`, `.readthedocs.yaml`, `Dockerfile`, `LICENSE`
- `.github/ISSUE_TEMPLATE/` (bug report, feature request, release checklist)
- Updated `.pre-commit-config.yaml` to match scvi-tools pattern (blacken-docs, prettier, mdformat, markdownlint-fix, pre-commit-hooks)
- Second Discourse source URL in `scrape_external.py`; topics deduplicated and sorted by views
- Hugging Face Hub knowledge source for the official `scvi-tools` organization:
  - `knowledge/hub/models.json` and `knowledge/hub/summary.md` bundled offline snapshot
  - `list_hub_models`, `get_hub_model`, `suggest_hub_models` MCP tools
  - `scripts/scrape_huggingface_hub.py` and quarterly `sync_huggingface_hub.yaml` refresh workflow

### Fixed

- `_data_prep.py`: long setup_call strings wrapped to stay under 120-char line limit
- `tests/test_tools.py`: `import pytest` moved to top of file (E402)
- `pyproject.toml`: notebook fixtures excluded from ruff linting (F821)

## [0.1.0] - 2026-06-09

### Added

- **14 MCP tools** across 6 modules:
  - `recommend_model`, `get_model_overview`, `get_model_parameters` — model selection and documentation
  - `get_setup_anndata_guide`, `validate_data_requirements` — data preparation and validation
  - `list_tutorials`, `get_tutorial`, `search_tutorials` — tutorial browsing and search
  - `get_api_reference`, `search_api` — API reference lookup
  - `get_workflow_template`, `get_downstream_guide` — analysis workflow templates
  - `get_faq`, `search_knowledge` — FAQ and cross-knowledge search
- **Bundled knowledge base** (`knowledge/`):
  - 15 model `.md` files (scVI, scANVI, TotalVI, MultiVI, PeakVI, LinearSCVI, MrVI, Stereoscope, CellAssign, SOLO, GIMVI, veloVI, ContrastiveVI, SCBASSET, SysVI)
  - 61 tutorials converted from `.ipynb` to `.md` (outputs stripped, code + prose retained)
  - 15 API reference files extracted from scvi-tools 1.4.3 docstrings
  - 10 user guide files
  - GitHub issues snapshot (31 issues) and Discourse threads snapshot (30 threads)
- **Scripts** for knowledge refresh:
  - `scripts/convert_notebooks.py` — `.ipynb` → `.md` converter
  - `scripts/extract_api_docs.py` — docstring extractor from scvi-tools source
  - `scripts/scrape_external.py` — GitHub issues + Discourse scraper
- **GitHub Actions CI**:
  - `test.yaml` — Python 3.11 / 3.12 / 3.13 test matrix
  - `release.yaml` — PyPI publish on version tag (trusted publishing)
  - `refresh_knowledge.yaml` — monthly re-scrape of external knowledge
  - `sync_tutorials.yaml` — monthly tutorial sync from scvi-tools repo
  - `sync_model_knowledge.yaml` — monthly model docs sync via CHANGELOG diff
- stdio transport via FastMCP 3.x; no runtime scvi-tools dependency
- `scvi-tools` optional install extra: `pip install scvi-tools-mcp[scvi]`
