"""Draft a website blog post for a new scvi-tools / scviva-tools release series (1.5, 1.6, 0.2, ...).

Two steps, both used by ``.github/workflows/release_blog.yaml``:

``detect``
    Prints the posts to write as JSON. Without versions (the monthly run) a package is selected only
    if the *first* release of its newest ``X.Y`` series was published since the 1st of the previous
    month, and there is no post or pull request for that series yet. Patch releases (1.5.1, 1.5.2, ...)
    therefore never trigger a post. With explicit versions (a manual run) those posts are selected.
    A post covers everything released since the previous one: 1.6 covers 1.5.1 to 1.6.0, and 1.6.1 is left to
    the 1.7 post. Each entry therefore names the release tag that opened the series (``ref``) and the one that
    opened the series before it (``since``). The sources are read at ``ref``, because the default branches
    already describe later work.

``draft``
    Collects the changelog between the two tags, the user guide, earlier posts and the figures stored in the
    tutorial notebooks, asks Claude (the ``claude`` CLI, with read-only file tools) for a post, checks
    it (figures, links, API names) and writes the post and its images into a checkout of the site.

Nothing is committed or pushed by this script.

Requires: requests, pillow, and for ``draft`` the ``claude`` CLI, logged in or with
ANTHROPIC_API_KEY / CLAUDE_CODE_OAUTH_TOKEN set.

Usage:
    python scripts/release_blog.py detect [--scvi-tools 1.5] [--scviva-tools 0.1]
    python scripts/release_blog.py draft --package scvi-tools --version 1.5 \
        --ref 1.5.0.post1 --since 1.4.0 --site DIR --tutorials DIR --docs DIR [--body-file FILE]
"""

from __future__ import annotations

import argparse
import base64
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from datetime import UTC, date, datetime
from pathlib import Path

import requests

API = "https://api.github.com"
MODEL = os.environ.get("RELEASE_BLOG_MODEL") or "claude-opus-5-6"
CLAUDE_TIMEOUT = 30 * 60
MAX_ATTEMPTS = 3
MAX_IMAGE_WIDTH = 1600
MIN_IMAGE_SIDE = 150
MIN_IMAGES, MAX_IMAGES = 3, 10
TRUNCATE = "<!--truncate-->"


@dataclass(frozen=True)
class Package:
    name: str
    repo: str
    site: str
    site_branch: str
    tutorials_repo: str
    tutorials_dir: str
    tutorials_url: str
    docs_url: str
    author: str
    tags: tuple[str, ...]


PACKAGES = {
    p.name: p
    for p in (
        Package(
            name="scvi-tools",
            repo="scverse/scvi-tools",
            site="scverse/scvi-tools-site",
            site_branch="source",
            tutorials_repo="scverse/scvi-tutorials",
            tutorials_dir=".",
            tutorials_url="https://docs.scvi-tools.org/en/stable/tutorials/notebooks",
            docs_url="https://docs.scvi-tools.org/en/stable",
            author="Ori Kronfeld",
            tags=("scvi-tools", "release"),
        ),
        Package(
            name="scviva-tools",
            repo="YosefLab/scviva-tools",
            site="YosefLab/scviva-tools-website",
            site_branch="main",
            tutorials_repo="YosefLab/scviva-tools",
            tutorials_dir="docs/tutorials",
            tutorials_url="https://docs.scviva-tools.org/en/stable/tutorials",
            docs_url="https://docs.scviva-tools.org/en/stable",
            author="Ori Kronfeld",
            tags=("scviva-tools", "spatial", "release"),
        ),
    )
}


# --------------------------------------------------------------------------- detect


def parse_series(tag: str) -> tuple[int, int] | None:
    """``1.5.0.post1`` / ``v0.1.4`` -> ``(1, 5)`` / ``(0, 1)``; None for pre-releases and other tags."""
    m = re.fullmatch(r"v?(\d+)\.(\d+)(?:\.\d+)?(?:\.post\d+)?", tag)
    return (int(m[1]), int(m[2])) if m else None


def parse_version(text: str) -> tuple[int, int]:
    """Series requested by hand: ``1.5`` (also ``v1.5``). A patch version is an error."""
    m = re.fullmatch(r"v?(\d+)\.(\d+)", text.strip())
    if not m:
        raise SystemExit(f"Expected a release series such as 1.5, got {text!r} (patch releases get no post)")
    return int(m[1]), int(m[2])


def parse_tag(tag: str) -> tuple[int, int, int]:
    """``v1.5.0.post1`` -> ``(1, 5, 0)``."""
    major, minor, patch = re.match(r"v?(\d+)\.(\d+)(?:\.(\d+))?", tag).groups(default="0")
    return int(major), int(minor), int(patch)


def series_tag(tags: list[str], series: tuple[int, int]) -> str | None:
    """Tag of the release that opened the series: ``1.5.0``, or ``1.5.0.post1`` if that exists."""
    in_series = [t for t in tags if parse_series(t) == series]
    if not in_series:
        return None
    first = min(map(parse_tag, in_series))
    return max((t for t in in_series if parse_tag(t) == first), key=lambda t: [int(n) for n in re.findall(r"\d+", t)])


def previous_tag(tags: list[str], series: tuple[int, int]) -> str | None:
    """Tag that opened the series before this one, up to which the previous post reported."""
    earlier = {s for t in tags if (s := parse_series(t)) and s < series}
    return series_tag(tags, max(earlier)) if earlier else None


def window_start(today: date) -> date:
    """First day of the previous month."""
    return date(today.year - 1, 12, 1) if today.month == 1 else date(today.year, today.month - 1, 1)


def new_series(releases: list[dict], today: date) -> tuple[int, int] | None:
    """Newest series, if its first stable release was published since the 1st of the previous month."""
    first: dict[tuple[int, int], date] = {}
    for r in releases:
        series = parse_series(r["tag_name"])
        if series is None or r.get("draft") or r.get("prerelease"):
            continue
        published = datetime.fromisoformat(r["published_at"].replace("Z", "+00:00")).date()
        first[series] = min(first.get(series, published), published)
    if not first:
        return None
    newest = max(first)
    return newest if first[newest] >= window_start(today) else None


def post_stem(package: str, series: tuple[int, int]) -> str:
    return f"{package}-v{series[0]}p{series[1]}"


def branch_name(package: str, series: tuple[int, int]) -> str:
    return f"blog/{package}-v{series[0]}.{series[1]}"


def _get(path: str, **params) -> requests.Response:
    headers = {"Accept": "application/vnd.github+json"}
    if token := os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    resp = requests.get(f"{API}/{path}", params=params, headers=headers, timeout=30)
    resp.raise_for_status()
    return resp


def fetch_releases(repo: str) -> list[dict]:
    releases, page = [], 1
    while batch := _get(f"repos/{repo}/releases", per_page=100, page=page).json():
        releases += batch
        page += 1
    return releases


def fetch_tags(repo: str) -> list[str]:
    return [r["ref"].removeprefix("refs/tags/") for r in _get(f"repos/{repo}/git/matching-refs/tags/").json()]


def already_handled(pkg: Package, series: tuple[int, int]) -> str | None:
    """Why no post is needed: it exists, or a PR (open, merged or closed) was already made for it."""
    stem = post_stem(pkg.name, series)
    for f in _get(f"repos/{pkg.site}/contents/blog", ref=pkg.site_branch).json():
        if re.search(rf"{re.escape(stem)}\.mdx?$", f["name"]):
            return f"post {f['name']} exists"
    owner = pkg.site.split("/")[0]
    prs = _get(f"repos/{pkg.site}/pulls", state="all", head=f"{owner}:{branch_name(pkg.name, series)}").json()
    return f"pull request {prs[0]['html_url']} exists" if prs else None


def _log(message: str) -> None:
    """stdout carries the JSON result."""
    print(message, file=sys.stderr)


def _entry(pkg: Package, series: tuple[int, int]) -> dict[str, str]:
    tags = {repo: fetch_tags(repo) for repo in {pkg.repo, pkg.tutorials_repo}}
    refs = {repo: series_tag(t, series) for repo, t in tags.items()}
    if missing := [repo for repo, ref in refs.items() if ref is None]:
        raise SystemExit(f"No {series[0]}.{series[1]} release tag in {', '.join(missing)}")
    return {
        "package": pkg.name,
        "version": f"{series[0]}.{series[1]}",
        "repo": pkg.repo,
        "ref": refs[pkg.repo],
        "since": previous_tag(tags[pkg.repo], series) or "",
        "site": pkg.site,
        "site_branch": pkg.site_branch,
        "tutorials_repo": pkg.tutorials_repo,
        "tutorials_ref": refs[pkg.tutorials_repo],
        "tutorials_dir": pkg.tutorials_dir,
        "branch": branch_name(pkg.name, series),
    }


def detect(requested: dict[str, str], today: date) -> list[dict[str, str]]:
    """Posts to write. ``requested`` maps package -> series; if all are empty, apply the monthly rule."""
    entries = []
    manual = any(requested.values())
    for name, pkg in PACKAGES.items():
        if manual:
            if not requested.get(name):
                continue
            series = parse_version(requested[name])
            if series not in {parse_series(r["tag_name"]) for r in fetch_releases(pkg.repo)}:
                raise SystemExit(f"{pkg.repo} has no release in the {requested[name]} series")
            entries.append(_entry(pkg, series))
            continue
        series = new_series(fetch_releases(pkg.repo), today)
        if series is None:
            _log(f"{name}: no new release series since {window_start(today)}, no post")
        elif reason := already_handled(pkg, series):
            _log(f"{name} {series[0]}.{series[1]}: {reason}, no post")
        else:
            _log(f"{name} {series[0]}.{series[1]}: new release series, writing a post")
            entries.append(_entry(pkg, series))
    return entries


# --------------------------------------------------------------------------- draft: collect the sources


def changelog_section(changelog: str, since: str | None, ref: str) -> str:
    """The versions after ``since`` up to and including ``ref`` (release tags), newest first."""
    low, high = parse_tag(since) if since else (-1, -1, -1), parse_tag(ref)
    out, keep = [], False
    for line in changelog.splitlines():
        # "### Added" (Keep a Changelog) is a subsection of the current version
        if m := re.match(r"#{2,3} (?:Version |\[?v?(\d+\.\d+\.\d+)|\[?Unreleased)", line, re.I):
            keep = bool(m[1]) and low < parse_tag(m[1]) <= high
        if keep:
            out.append(line)
    return "\n".join(out).strip() + "\n" if out else ""


def convert_notebook(path: Path, image_dir: Path, prefix: str) -> tuple[str, str, int]:
    """Notebook -> (title, markdown with ``[figure ID: file]`` markers, number of figures)."""
    from PIL import Image

    nb = json.loads(path.read_text(encoding="utf-8"))
    title, parts, n = path.stem, [], 0
    for cell in nb["cells"]:
        source = "".join(cell["source"])
        if cell["cell_type"] == "markdown":
            # Embedded data URIs are huge and useless as text
            source = re.sub(r"\(data:image/[^)]*\)", "(embedded image)", source)
            if title == path.stem and (m := re.search(r"^# (.+)$", source, re.M)):
                title = m[1].strip()
            parts.append(source)
        elif cell["cell_type"] == "code":
            parts.append(f"```python\n{source}\n```")
        for output in cell.get("outputs", []):
            png = output.get("data", {}).get("image/png")
            if not png:
                continue
            img = Image.open(io.BytesIO(base64.b64decode("".join(png))))
            if min(img.size) < MIN_IMAGE_SIDE:
                continue
            if img.width > MAX_IMAGE_WIDTH:
                img = img.resize((MAX_IMAGE_WIDTH, round(img.height * MAX_IMAGE_WIDTH / img.width)))
            n += 1
            image_id = f"{prefix}-{n}"
            img.save(image_dir / f"{image_id}.png", optimize=True)
            parts.append(f"[figure {image_id}: images/{image_id}.png, {img.width}x{img.height}]")
    return title, "\n\n".join(parts) + "\n", n


def build_workspace(pkg: Package, series: tuple[int, int], args: argparse.Namespace, dst: Path) -> None:
    """Lay out everything Claude may use as plain files in ``dst``."""
    section = changelog_section(args.changelog or fetch_changelog(pkg.repo, args.ref), args.since, args.ref)
    if not section:
        raise SystemExit(f"The {pkg.name} changelog at {args.ref} has no versions after {args.since or 'the start'}")
    (dst / "changelog.md").write_text(section, encoding="utf-8")

    (dst / "images").mkdir()
    (dst / "tutorials").mkdir()
    index = ["# Tutorials", ""]
    root = args.tutorials
    notebooks = [p for p in sorted(root.rglob("*.ipynb")) if ".ipynb_checkpoints" not in p.parts]

    def convert(p: Path) -> str:
        rel = p.relative_to(root).with_suffix("")
        slug = re.sub(r"[^a-z0-9]+", "-", rel.as_posix().lower()).strip("-")
        title, text, n = convert_notebook(p, dst / "images", slug)
        url = f"{pkg.tutorials_url}/{rel.as_posix()}.html"
        (dst / "tutorials" / f"{slug}.md").write_text(f"URL: {url}\n\n{text}", encoding="utf-8")
        return f"- tutorials/{slug}.md: {title} ({n} figures), {url}"

    with ThreadPoolExecutor() as pool:
        index += pool.map(convert, notebooks)
    (dst / "tutorials.md").write_text("\n".join(index) + "\n", encoding="utf-8")

    for src, sub in ((args.docs, "user_guide"), (args.site / "blog", "previous_posts")):
        for p in sorted(src.rglob("*.md")):
            out = dst / sub / p.relative_to(src)
            out.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(p, out)
    if (bib := args.docs.parent / "references.bib").exists():
        shutil.copyfile(bib, dst / "references.bib")


def fetch_changelog(repo: str, ref: str) -> str:
    resp = requests.get(f"https://raw.githubusercontent.com/{repo}/{ref}/CHANGELOG.md", timeout=30)
    resp.raise_for_status()
    return resp.text


# --------------------------------------------------------------------------- draft: write and check

SCHEMA = {
    "type": "object",
    "properties": {
        "title": {"type": "string"},
        "description": {"type": "string", "description": "One sentence for search results and link previews"},
        "body": {"type": "string", "description": "The post in Markdown, without front matter"},
        "review_notes": {
            "type": "array",
            "items": {"type": "string"},
            "description": "Statements or figure choices the maintainer should double-check",
        },
    },
    "required": ["title", "description", "body", "review_notes"],
    "additionalProperties": False,
}

PROMPT = """\
Write the blog post that announces {name} {version} on the {name} website. Readers are computational
biologists who use {name}, or might.

Your working directory holds everything you may rely on:
- changelog.md: every version released since the previous release post, up to {ref}: {covers}.
  This defines what is new.
- tutorials.md: index of the tutorials with their public URLs; tutorials/*.md holds their text and code, with
  markers such as [figure ID: images/ID.png] where a figure was plotted.
- images/: those figures.
- user_guide/: the model and use-case documentation. A page user_guide/models/x.md is published at
  {docs_url}/user_guide/models/x.html.
- references.bib: the papers cited in user_guide/ (if present). Cite papers only from here or user_guide/.
- previous_posts/: earlier posts of this website. Follow their general structure (introduction, numbered or
  named sections per development, links to tutorials, figures with captions, short summary, references), and do
  not present as new what they already announced; refer to the earlier post in passing if needed.

Content
- Choose the 4 to 7 most important developments in changelog.md for users: new models first, then scalability,
  performance and hardware support, then important fixes that change results. Leave out internal changes, CI,
  documentation and small fixes. The changelog is long; selecting is the main job.
- For each: what it is, why it matters, how to use it, and a link to its tutorial or user guide page if there
  is one. Read the relevant user guide and tutorial before writing about a model. Include at most three short
  code examples, copied in substance from the tutorials or user guide.
- If a fix changes earlier results or requires retraining, say so plainly.
- Functions that a tutorial or notebook defines itself are not part of {name}; do not present them as its API.
- State only what these files support. Never invent numbers, benchmarks, citations or API names. Attribute
  measured speed-ups to their setting, as the changelog does. Mention the version that added a
  feature if it was not {ref}. If a later version in changelog.md changed or removed something an earlier one
  added, describe the state at {ref}. Do not mention or hint at releases after {ref}.
- Write plainly and specifically. No hype, no filler, no emoji.

Figures
- Use {min_images} to {max_images} figures. Look at each candidate with the Read tool first, and choose
  figures that show a result for a development you describe, are legible, and are not training curves or tables.
- Place one with a line of its own: ![Description of the figure for screen readers](image:ID)
  followed by a blank line and a caption paragraph, "Figure N: ...", which says what is shown and is true to
  the tutorial.

Format
- The site compiles Markdown as MDX. Outside code, do not use <, {{ or }}, HTML, math or footnotes other than
  [^1] references. Do not use level-1 headings.
- Put {truncate} on a line of its own after the introduction of one or two paragraphs.
- Link only to full https URLs that appear in these files or follow the patterns above. No links to sections of
  the post (#...): the introduction is also shown on the blog index, where they are broken.
- Do not add front matter or import lines.
"""

RETRY = """\
The draft has problems. Fix them and return the complete corrected post:

{problems}
"""


def claude_env() -> dict[str, str]:
    """Environment for the CLI: unset secrets reach a workflow as empty strings, which must not shadow the other."""
    drop = {k for k in ("ANTHROPIC_API_KEY", "CLAUDE_CODE_OAUTH_TOKEN") if not os.environ.get(k)}
    # The CLI has no use for the GitHub token
    return {k: v for k, v in os.environ.items() if k not in drop | {"GITHUB_TOKEN"}}


def ask_claude(prompt: str, workspace: Path, session: str | None) -> tuple[dict, str]:
    """One turn with file reading as the only capability. Returns (structured output, session id)."""
    tools = "Read,Grep,Glob"
    cmd = ["claude", "-p", "--safe-mode", "--restricted", "--strict-mcp-config", "--permission-mode", "dontAsk"]
    cmd += ["--model", MODEL, "--tools", tools, "--allowedTools", tools]
    cmd += ["--output-format", "json", "--json-schema", json.dumps(SCHEMA)]
    if session:
        cmd += ["--resume", session]
    proc = subprocess.run(
        cmd, input=prompt, cwd=workspace, env=claude_env(), capture_output=True, text=True, timeout=CLAUDE_TIMEOUT
    )
    try:
        result = json.loads(proc.stdout)
    except json.JSONDecodeError:
        raise SystemExit(f"claude failed ({proc.returncode}): {proc.stderr[-2000:] or proc.stdout[-2000:]}") from None
    if result.get("is_error") or not result.get("structured_output"):
        raise SystemExit(f"claude returned no post: {str(result.get('result') or result.get('subtype'))[:2000]}")
    return result["structured_output"], result["session_id"]


IMAGE = re.compile(r"^!\[([^\]]*)\]\(image:([\w-]+)\)[ \t]*$", re.M)


def strip_code(text: str) -> str:
    text = re.sub(r"^```.*?^```[ \t]*$", "", text, flags=re.M | re.S)
    return re.sub(r"`[^`\n]+`", "", text)


def link_problem(url: str) -> str | None:
    try:
        resp = requests.get(url, timeout=30, stream=True, headers={"User-Agent": "Mozilla/5.0 (link check)"})
        resp.close()
    except requests.RequestException as e:
        return f"Link does not work ({type(e).__name__}): {url}"
    # Publishers often answer 403/429 to scripts, which says nothing about the page
    return f"Link does not work (HTTP {resp.status_code}): {url}" if resp.status_code in (404, 410) else None


def check_post(body: str, workspace: Path, check_links: bool = True) -> list[str]:
    """Problems that would break the site or show invented content; empty if the draft is usable."""
    problems = []
    if body.count(TRUNCATE) != 1:
        problems.append(f"{TRUNCATE} must occur exactly once")
    ids = [m[2] for m in IMAGE.finditer(body)]
    if not MIN_IMAGES <= len(ids) <= MAX_IMAGES:
        problems.append(f"Use {MIN_IMAGES} to {MAX_IMAGES} figures, found {len(ids)}")
    problems += [f"Figure {i} is used more than once" for i in sorted({i for i in ids if ids.count(i) > 1})]
    available = {p.stem for p in (workspace / "images").glob("*.png")}
    problems += [f"There is no figure {i}" for i in sorted(set(ids) - available)]

    prose = strip_code(IMAGE.sub("", body).replace(TRUNCATE, ""))
    if "![" in prose:
        problems.append("Every image must be a line of its own of the form ![description](image:ID)")
    if found := sorted(set(re.findall(r"[<{}]", prose))):
        problems.append(f"Characters that break MDX outside code: {' '.join(found)}")
    problems += [f"Link is not a full https URL: {t}" for t in re.findall(r"\]\((?!https?://)([^)]*)\)", prose)]
    if re.search(r"^# ", prose, re.M):
        problems.append("Do not use level-1 headings")

    known = "\n".join(p.read_text(encoding="utf-8") for p in workspace.rglob("*.md"))
    for name in sorted(set(re.findall(r"\bscvi(?:va)?(?:\.[A-Za-z_]\w*)+", re.sub(r"https?://\S+", "", body)))):
        if not re.search(rf"\b{re.escape(name.rsplit('.', 1)[1])}\b", known):
            problems.append(f"{name} does not occur in the changelog, user guide or tutorials")

    if check_links:
        urls = sorted({u.rstrip(".,;:") for u in re.findall(r"https?://[^\s)\"'>\]]+", strip_code(body))})
        with ThreadPoolExecutor(8) as pool:
            problems += [p for p in pool.map(link_problem, urls) if p]
    return problems


def render_post(post: dict, pkg: Package, series: tuple[int, int], day: date) -> tuple[str, dict[str, str]]:
    """Site-ready Markdown and {image id: path below static/}."""
    folder = f"img/blog-post-{post_stem(pkg.name, series)}"
    images: dict[str, str] = {}

    def image(m: re.Match) -> str:
        images[m[2]] = f"{folder}/{m[2]}.png"
        alt = m[1].replace('"', "'")
        return f'<img alt="{alt}" width="100%" src={{useBaseUrl(\'{images[m[2]]}\')}} />'

    body = IMAGE.sub(image, post["body"].strip())
    front = {
        "slug": f"{pkg.name}-v{series[0]}-{series[1]}",
        "title": json.dumps(post["title"], ensure_ascii=False),
        "description": json.dumps(post["description"], ensure_ascii=False),
        "date": day.isoformat(),
        "author": pkg.author,
        "tags": f"[{', '.join(pkg.tags)}]",
    }
    header = "\n".join(f"{k}: {v}" for k, v in front.items())
    return f"---\n{header}\n---\n\nimport useBaseUrl from '@docusaurus/useBaseUrl';\n\n{body}\n", images


def pr_body(pkg: Package, version: str, ref: str, covers: str, notes: list[str]) -> str:
    lines = [
        f"Blog post for {pkg.name} {version}. It covers {covers}. Drafted by Claude from the "
        f"[changelog](https://github.com/{pkg.repo}/blob/{ref}/CHANGELOG.md), the user guide and the tutorials as "
        f"of release {ref}. The figures are outputs of the linked tutorials.",
        "",
        "Checked automatically: the site builds, links resolve, figures exist, and `scvi`/`scviva` API names occur "
        "in the sources. **Not** checked: whether every statement is right.",
        "",
        "Before merging:",
        "",
        "- [ ] The selection of developments is right",
        "- [ ] Statements, numbers and captions are correct",
        "- [ ] Author and date are right",
        *[f"- [ ] {n}" for n in notes],
        "",
        "Merging publishes the post.",
    ]
    return "\n".join(lines) + "\n"


def covered_versions(since: str | None, ref: str) -> str:
    until = ".".join(map(str, parse_tag(ref)))
    return f"everything after {since.removeprefix('v')}, up to {until}" if since else f"everything up to {until}"


def draft(args: argparse.Namespace) -> Path:
    pkg, series = PACKAGES[args.package], parse_version(args.version)
    version = f"{series[0]}.{series[1]}"
    with tempfile.TemporaryDirectory(prefix="release-blog-") as tmp:
        workspace = Path(tmp)
        build_workspace(pkg, series, args, workspace)
        prompt = PROMPT.format(
            name=pkg.name,
            version=version,
            ref=".".join(map(str, parse_tag(args.ref))),
            covers=covered_versions(args.since, args.ref),
            docs_url=pkg.docs_url,
            min_images=MIN_IMAGES,
            max_images=MAX_IMAGES,
            truncate=TRUNCATE,
        )
        session = None
        for attempt in range(1, MAX_ATTEMPTS + 1):
            post, session = ask_claude(prompt, workspace, session)
            problems = check_post(post["body"], workspace)
            if not problems:
                break
            print(f"Attempt {attempt}: " + "; ".join(problems))
            prompt = RETRY.format(problems="\n".join(f"- {p}" for p in problems))
        else:
            raise SystemExit(f"No usable draft after {MAX_ATTEMPTS} attempts")

        text, images = render_post(post, pkg, series, args.date)
        for image_id, target in images.items():
            out = args.site / "static" / target
            out.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(workspace / "images" / f"{image_id}.png", out)

    stem = post_stem(pkg.name, series)
    # A rerun for the same series replaces the post, whatever day it was written
    existing = sorted((args.site / "blog").glob(f"*-{stem}.md"))
    path = existing[0] if existing else args.site / "blog" / f"{args.date.isoformat()}-{stem}.md"
    path.write_text(text, encoding="utf-8")
    if args.body_file:
        args.body_file.write_text(
            pr_body(pkg, version, args.ref, covered_versions(args.since, args.ref), post["review_notes"]),
            encoding="utf-8",
        )
    print(f"Wrote {path} and {len(images)} images")
    return path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("detect", help="print the posts to write as JSON")
    for name in PACKAGES:
        p.add_argument(f"--{name}", default="", metavar="X.Y", help=f"write the post of this {name} series")
    p.add_argument("--date", type=date.fromisoformat, default=datetime.now(UTC).date())

    p = sub.add_parser("draft", help="write a post into a site checkout")
    p.add_argument("--package", required=True, choices=PACKAGES)
    p.add_argument("--version", required=True, metavar="X.Y")
    p.add_argument("--ref", required=True, help="release tag of the post, e.g. 1.5.0.post1")
    p.add_argument("--since", default="", help="release tag of the previous post, e.g. 1.4.0")
    p.add_argument("--site", required=True, type=Path, help="checkout of the website repository")
    p.add_argument("--tutorials", required=True, type=Path, help="tutorial notebooks, checked out at the release tag")
    p.add_argument("--docs", required=True, type=Path, help="docs/user_guide of the package at the release tag")
    p.add_argument("--body-file", type=Path, help="also write a pull request description here")
    p.add_argument("--date", type=date.fromisoformat, default=datetime.now(UTC).date())
    p.set_defaults(changelog=None)

    args = parser.parse_args()
    if args.command == "detect":
        requested = {name: getattr(args, name.replace("-", "_")) for name in PACKAGES}
        print(json.dumps(detect(requested, args.date)))
    else:
        draft(args)


if __name__ == "__main__":
    main()
