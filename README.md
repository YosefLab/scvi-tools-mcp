# scvi-tools MCP

An MCP (Model Context Protocol) server that gives LLMs structured access to [scvi-tools](https://scvi-tools.org)
knowledge: model documentation, tutorials, API reference, workflow templates, pretrained Hugging Face Hub models,
and community knowledge — Discourse forum threads, GitHub issues, pull requests and discussions of the scvi-tools
ecosystem repos, and the scvi-tools / scviva-tools website blogs.

No runtime model execution — pure knowledge layer. Works with Claude Desktop, Cursor, and any MCP-compatible client.

Docs: [scvi-tools-mcp.readthedocs.io](https://scvi-tools-mcp.readthedocs.io)

______________________________________________________________________

## Quick Start

### Claude Desktop

Add to `~/Library/Application Support/Claude/claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "scvi-tools": {
      "command": "uvx",
      "args": ["scvi-tools-mcp"]
    }
  }
}
```

### Claude Code (CLI)

```bash
claude mcp add scvi-tools-mcp -s user -- uvx scvi-tools-mcp
```

### OpenAI Codex CLI

Add to `~/.codex/config.toml`:

```toml
[mcp_servers.scvi-tools-mcp]
command = "uvx"
args   = ["scvi-tools-mcp"]
```

### Cursor / Windsurf / other clients

```json
{ "command": "uvx", "args": ["scvi-tools-mcp"] }
```

### Local install

```bash
pip install scvi-tools-mcp
scvi-tools-mcp
```

______________________________________________________________________

## Tools

| Tool                          | Description                                             |
| ----------------------------- | ------------------------------------------------------- |
| `recommend_model`             | Rank models by task and data type — start here          |
| `get_model_overview`          | Full model description, use cases, inputs, outputs      |
| `get_model_parameters`        | Key `__init__` and `train()` parameters with defaults   |
| `get_setup_anndata_guide`     | Exact `setup_anndata()` call + required obs/var fields  |
| `validate_data_requirements`  | Pass/fail checklist for your AnnData against a model    |
| `list_tutorials`              | Browse tutorials by category                            |
| `get_tutorial`                | Paginated tutorial content (code + prose, no outputs)   |
| `search_tutorials`            | Keyword search across all tutorials                     |
| `get_api_reference`           | Signature + docstring for any public class or function  |
| `search_api`                  | Search public symbols by keyword                        |
| `get_workflow_template`       | Step-by-step code template for an analysis task         |
| `get_downstream_guide`        | Guide for DE, clustering, embedding, label transfer     |
| `list_hub_models`             | Browse official scvi-tools Hugging Face Hub models      |
| `get_hub_model`               | Inspect one pretrained HubModel repo                    |
| `suggest_hub_models`          | Suggest Hub models for reference/query workflows        |
| `list_scviva_models`          | Browse scviva-tools spatial models (ResolVI, DestVI, …) |
| `get_scviva_model`            | API reference + user guide for one scviva-tools model   |
| `list_scviva_tutorials`       | Browse scviva-tools tutorials                           |
| `get_scviva_tutorial`         | Paginated scviva-tools tutorial content                 |
| `list_scib_metrics`           | Browse scib-metrics integration-benchmarking metrics    |
| `get_scib_metric`             | API reference for one scib-metrics metric or benchmark  |
| `list_scib_metrics_tutorials` | Browse scib-metrics tutorials                           |
| `get_scib_metrics_tutorial`   | Paginated scib-metrics tutorial content                 |
| `get_faq`                     | Curated FAQ plus top community threads for a topic      |
| `search_knowledge`            | Cross-search all knowledge, incl. ranked community hits |

______________________________________________________________________

## Knowledge Sources

All knowledge is baked into the package as Markdown files at build time. No network calls at tool-call time.

| Directory                                    | Content                                                               |
| -------------------------------------------- | --------------------------------------------------------------------- |
| `knowledge/models/`                          | One `.md` per model — description, use case, parameters               |
| `knowledge/tutorials/`                       | 60+ tutorials converted from `.ipynb` (code + prose only)             |
| `knowledge/api/`                             | Extracted class signatures and docstrings                             |
| `knowledge/hub/models.json`                  | Normalized Hugging Face Hub model registry snapshot                   |
| `knowledge/hub/summary.md`                   | Searchable summary of Hub model classes and modalities                |
| `knowledge/user_guide/`                      | Narrative documentation from the scvi-tools user guide                |
| `knowledge/scviva_tools/models/`             | scviva-tools model docs (ResolVI, DestVI, scVIVA, …)                  |
| `knowledge/scviva_tools/api/`                | Extracted scviva-tools class signatures and docstrings                |
| `knowledge/scviva_tools/tutorials/`          | scviva-tools tutorials converted from `.ipynb`                        |
| `knowledge/scviva_tools/user_guide/`         | scviva-tools background and use-case guides                           |
| `knowledge/scib_metrics/api/`                | Extracted scib-metrics function/class signatures                      |
| `knowledge/scib_metrics/tutorials/`          | scib-metrics tutorials converted from `.ipynb`                        |
| `knowledge/scvi_colab/`                      | scvi-colab README and `install` API reference                         |
| `knowledge/faq/github_<repo>_issues.md`      | GitHub issues snapshot per repo (last 3 years, accumulative)          |
| `knowledge/faq/github_<repo>_pulls.md`       | GitHub pull requests snapshot per repo (last 3 years, accumulative)   |
| `knowledge/faq/github_<repo>_discussions.md` | GitHub Discussions snapshot per repo (last 3 years, accumulative)     |
| `knowledge/faq/discourse_threads.md`         | Discourse threads snapshot (last 3 years, accumulative)               |
| `knowledge/websites/<site>/`                 | scvi-tools / scviva-tools website blog posts and pages (accumulative) |

Community snapshots cover the scvi-tools Discourse forum and the GitHub repos scvi-tools, scvi-tutorials,
scviva-tools, scib-metrics, scvi-colab and scvi-hub-models (issues, PRs with review comments, and discussions;
content written by bots is excluded). They only grow: each refresh adds new and updated entries, and an entry is
removed only once its last activity is more than three years old. `search_knowledge` and `get_faq` rank these
Discourse/GitHub entries individually by relevance × recency, so the most recent answer to a question comes first,
and list them separately from the curated docs. Website pages are never removed and are searched like the other
documentation (no recency weighting).

______________________________________________________________________

## Knowledge Refresh (CI)

Automated GitHub Actions jobs keep knowledge current — each opens a PR if a diff is found:

| Workflow                           | Schedule     | What it does                                                |
| ---------------------------------- | ------------ | ----------------------------------------------------------- |
| `refresh_knowledge.yaml`           | 1st of month | Merges GitHub issues/PRs/discussions, Discourse, websites   |
| `sync_tutorials.yaml`              | 1st of month | Fetches new `.ipynb` from scvi-tools, converts to `.md`     |
| `sync_model_knowledge.yaml`        | 1st of month | Checks CHANGELOG, regenerates model docs for changed models |
| `sync_huggingface_hub.yaml`        | Quarterly    | Refreshes the scvi-tools Hugging Face Hub model registry    |
| `sync_scviva_tools_knowledge.yaml` | 1st of month | Regenerates scviva-tools model/API docs and user guide      |
| `sync_scviva_tools_tutorials.yaml` | 1st of month | Fetches new `.ipynb` from scviva-tools, converts to `.md`   |
| `sync_scib_metrics_knowledge.yaml` | 1st of month | Regenerates scib-metrics API docs from the latest release   |
| `sync_scib_metrics_tutorials.yaml` | 1st of month | Fetches new `.ipynb` from scib-metrics, converts to `.md`   |
| `sync_scvi_colab_knowledge.yaml`   | 1st of month | Regenerates scvi-colab README/API docs from latest release  |

All workflows also support `workflow_dispatch` for manual runs.

______________________________________________________________________

## Release Blog Posts (CI)

`release_blog.yaml` writes the release announcements of the [scvi-tools](https://scvi-tools.org/blog) and
[scviva-tools](https://scviva-tools.org/blog) websites. On the 1st of each month it checks whether a new release
series (scvi-tools 1.6, scviva-tools 0.2, ...) came out since the 1st of the previous month. If so, Claude drafts a
post on its most important developments, with figures from the tutorials, and a pull request is opened on
[scvi-tools-site](https://github.com/scverse/scvi-tools-site) or
[scviva-tools-website](https://github.com/YosefLab/scviva-tools-website). Nothing is published until a maintainer
merges it. Patch releases (1.5.1, 0.1.9, ...) never get a post of their own.

A post covers everything released since the previous one: the 1.6 post covers 1.5.1 to 1.6.0, the 1.5 post 1.4.1 to
1.5.0. The changelog, user guide and tutorials are read at the release tag (`1.6.0`), not at the default branch, which
may describe unreleased work.

To write the post of a given series, run the workflow by hand with its version:

```bash
gh workflow run release_blog.yaml -f scvi_tools_version=1.5 -f scviva_tools_version=0.1
```

It needs two repository secrets:

- `BLOG_PR_TOKEN`: a token that can push branches and open pull requests on both website repositories.
- `CLAUDE_CODE_OAUTH_TOKEN` (from `claude setup-token`) or `ANTHROPIC_API_KEY`.

______________________________________________________________________

## Development

```bash
git clone https://github.com/Yoseflab/scvi-tools-mcp
cd scvi-tools-mcp
pip install -e . --group dev
pytest
```

### Rebuild knowledge manually

```bash
# Convert tutorials from a local scvi-tools checkout
python scripts/convert_notebooks.py /path/to/scvi-tools/docs/tutorials/notebooks \
    src/scvi_tools_mcp/knowledge/tutorials

# Extract API docs (requires scvi-tools installed)
pip install -e ".[scvi]"
python scripts/extract_api_docs.py

# Refresh community knowledge (incremental). The token is needed for GitHub Discussions
# (GraphQL) and avoids REST rate limits; export it so the flag variants below also get it.
export GITHUB_TOKEN=$(gh auth token)
python scripts/scrape_external.py
#   --only github|discourse   refresh one source
#   --repo OWNER/NAME         limit GitHub to one repo (repeatable)
#   --since 2023-11-01T00:00:00Z   re-fetch GitHub from a date (backfill)

# Sync the scvi-tools / scviva-tools website blog posts and pages
python scripts/sync_websites.py

# Refresh Hugging Face Hub model registry snapshot
python scripts/scrape_huggingface_hub.py
```

### Draft a release blog post locally

Needs `pillow`, a logged-in `claude` CLI, and the tutorials and package checked out at the release tag. The post and
its images are written into the website checkout; nothing is committed.

```bash
python scripts/release_blog.py draft --package scvi-tools --version 1.5 --ref 1.5.0.post1 --since 1.4.0 \
    --site /path/to/scvi-tools-site --tutorials /path/to/scvi-tutorials --docs /path/to/scvi-tools/docs/user_guide
```

### Adding a new model

1. Run `scripts/extract_api_docs.py` after updating scvi-tools.
1. Add the model name to `MODEL_NAMES` in `src/scvi_tools_mcp/tools/_constants.py`.
1. Add requirements to `MODEL_REQUIREMENTS` in `_data_prep.py` if needed.

______________________________________________________________________

## License

BSD 3-Clause License

[![BioContextAI - Registry](https://img.shields.io/badge/Registry-package?style=flat&label=BioContextAI&labelColor=%23fff&color=%233555a1&link=https%3A%2F%2Fbiocontext.ai%2Fregistry)](https://biocontext.ai/registry/YosefLab/scvi-tools-mcp)

Copyright (c) 2026, Yosef Lab, Weizmann Institute of Science
