"""Extract the README and API docs of scvi-colab (the Google Colab installer for scvi-tools) into Markdown.

Both come from the installed release, so they always describe the same version.

Requires scvi-colab installed: pip install scvi-tools-mcp[colab]

Usage:
    python scripts/extract_scvi_colab_docs.py
"""

from __future__ import annotations

from importlib.metadata import metadata
from pathlib import Path

try:
    from scripts._apidoc_utils import render_doc, resolve_dotted
except ImportError:  # running as `python scripts/extract_scvi_colab_docs.py`, not as a package
    from _apidoc_utils import render_doc, resolve_dotted

KNOWLEDGE_COLAB = Path(__file__).parent.parent / "src/scvi_tools_mcp/knowledge/scvi_colab"


def run(dst: Path = KNOWLEDGE_COLAB) -> None:
    install = resolve_dotted("scvi_colab.install")
    if install is None:
        raise RuntimeError("scvi_colab.install not found; is scvi-colab installed?")
    readme = metadata("scvi-colab").get_payload().strip()
    if not readme:
        raise RuntimeError("The installed scvi-colab release has no README in its metadata.")

    dst.mkdir(parents=True, exist_ok=True)
    api = render_doc("SCVI-COLAB INSTALL", [install]).strip()
    (dst / "scvi_colab.md").write_text(f"{readme}\n\n---\n\n{api}\n", encoding="utf-8")
    print("  wrote: scvi_colab.md")


if __name__ == "__main__":
    run()
