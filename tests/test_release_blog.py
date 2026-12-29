import base64
import io
import json
import re
from datetime import date

import pytest

from scripts import release_blog as rb


def _release(tag, published, **kwargs):
    return {"tag_name": tag, "published_at": f"{published}T08:00:00Z", **kwargs}


RELEASES = [
    _release("1.6.1", "2027-02-20"),
    _release("1.6.0", "2027-01-10"),
    _release("1.6.0rc1", "2026-12-20", prerelease=True),
    _release("1.5.3", "2026-12-08"),
    _release("1.5.0", "2026-07-09"),
]


@pytest.mark.parametrize(
    ("tag", "series"),
    [("1.5.0", (1, 5)), ("v0.1.4", (0, 1)), ("1.5.0.post1", (1, 5)), ("1.6.0rc1", None), ("nightly", None)],
)
def test_parse_series(tag, series):
    assert rb.parse_series(tag) == series


@pytest.mark.parametrize("text", ["1.5.3", "v0.1.9", "1", "latest"])
def test_parse_version_rejects_patch_releases(text):
    with pytest.raises(SystemExit):
        rb.parse_version(text)


TAGS = ["1.4.0", "1.4.3", "1.5.0", "1.5.0.post1", "1.5.3", "1.6.0", "1.6.1", "1.7.0rc1", "nightly"]


def test_series_tag_is_the_release_that_opened_the_series():
    assert rb.series_tag(TAGS, (1, 5)) == "1.5.0.post1"
    assert rb.series_tag(TAGS, (1, 6)) == "1.6.0"
    assert rb.series_tag(["v0.1.9", "v0.1.4"], (0, 1)) == "v0.1.4"
    assert rb.series_tag(TAGS, (1, 7)) is None


def test_previous_tag():
    assert rb.previous_tag(TAGS, (1, 6)) == "1.5.0.post1"
    assert rb.previous_tag(TAGS, (2, 0)) == "1.6.0"
    assert rb.previous_tag(TAGS, (1, 4)) is None


def test_new_series_selected_in_the_month_after_its_first_release():
    assert rb.new_series(RELEASES, date(2027, 2, 1)) == (1, 6)


def test_patch_releases_do_not_select_a_series():
    # 1.6.1 came out in February, but 1.6 itself is older than the window
    assert rb.new_series(RELEASES, date(2027, 3, 1)) is None
    # 1.5.3 only
    assert rb.new_series(RELEASES[3:], date(2027, 1, 1)) is None


def test_prereleases_do_not_select_a_series():
    assert rb.new_series(RELEASES[2:], date(2027, 1, 1)) is None


def test_window_start_wraps_the_year():
    assert rb.window_start(date(2027, 1, 1)) == date(2026, 12, 1)
    assert rb.window_start(date(2027, 3, 1)) == date(2027, 2, 1)


def test_detect_skips_series_with_a_post(monkeypatch):
    monkeypatch.setattr(rb, "fetch_releases", lambda repo: RELEASES)
    monkeypatch.setattr(rb, "already_handled", lambda pkg, series: "exists" if pkg.name == "scvi-tools" else None)
    monkeypatch.setattr(rb, "fetch_tags", lambda repo: ["v1.6.0", "v1.6.1"])
    entries = rb.detect({"scvi-tools": "", "scviva-tools": ""}, date(2027, 2, 1))
    assert [(e["package"], e["ref"]) for e in entries] == [("scviva-tools", "v1.6.0")]


def test_detect_manual_ignores_the_window(monkeypatch):
    monkeypatch.setattr(rb, "fetch_releases", lambda repo: RELEASES)
    monkeypatch.setattr(
        rb,
        "fetch_tags",
        lambda repo: ["1.4.0", "1.5.0", "1.5.3", *(["1.5.0.post1"] if repo == "scverse/scvi-tools" else [])],
    )
    entries = rb.detect({"scvi-tools": "1.5", "scviva-tools": ""}, date(2027, 6, 1))
    assert [(e["package"], e["version"], e["branch"]) for e in entries] == [
        ("scvi-tools", "1.5", "blog/scvi-tools-v1.5")
    ]
    assert [entries[0][k] for k in ("since", "ref", "tutorials_ref")] == ["1.4.0", "1.5.0.post1", "1.5.0"]
    with pytest.raises(SystemExit):
        rb.detect({"scvi-tools": "1.9", "scviva-tools": ""}, date(2027, 6, 1))


VERSIONS = [("1.6.1", "after"), ("1.6.0", "new"), ("1.5.1", "patch"), ("1.5.0", "previous"), ("1.4.3", "old")]


@pytest.mark.parametrize("style", ["scvi-tools", "keep-a-changelog"])
def test_changelog_section_covers_what_came_after_the_previous_post(style):
    if style == "scvi-tools":
        parts = [f"## Version {v[:3]}\n\n### {v} (2026-07-08)\n\n#### Added\n\n- {text}\n" for v, text in VERSIONS]
    else:
        parts = ["## [Unreleased]\n\n### Added\n\n- after\n"]
        parts += [f"## [{v}] - 2026-07-08\n\n### Added\n\n- {text}\n" for v, text in VERSIONS]
    changelog = "\n".join(parts)

    def entries(since, ref):
        return re.findall(r"^- (.+)$", rb.changelog_section(changelog, since, ref), re.M)

    assert entries("1.5.0.post1", "1.6.0") == ["new", "patch"]
    assert entries("", "1.5.0") == ["previous", "old"]
    assert "Added" in rb.changelog_section(changelog, "1.5.0", "1.6.0")


@pytest.fixture
def workspace(tmp_path):
    (tmp_path / "images").mkdir()
    for i in range(1, 4):
        (tmp_path / "images" / f"drvi-{i}.png").touch()
    (tmp_path / "changelog.md").write_text("Add {class}`scvi.external.DRVI`", encoding="utf-8")
    return tmp_path


BODY = "\n\n".join(
    [
        "Intro.",
        rb.TRUNCATE,
        "Use `scvi.external.DRVI`:",
        "```python\nd = {}\nif 1 < 2: ...\n```",
        "![One](image:drvi-1)",
        "Figure 1: x",
        "![Two](image:drvi-2)",
        "![Three](image:drvi-3)",
    ]
)


def test_check_post_accepts_a_good_post(workspace):
    assert rb.check_post(BODY, workspace, check_links=False) == []


@pytest.mark.parametrize(
    ("old", "new", "problem"),
    [
        (rb.TRUNCATE, "", "exactly once"),
        ("image:drvi-3", "image:drvi-9", "no figure drvi-9"),
        ("image:drvi-3", "image:drvi-2", "more than once"),
        ("![Three](image:drvi-3)", "", "figures, found 2"),
        ("Intro.", "p < 0.05", "break MDX"),
        ("Intro.", "See [section 6](#6-fixes)", "not a full https URL: #6-fixes"),
        ("Intro.", "![x](https://example.org/x.png)", "line of its own"),
        ("Intro.", "Use `scvi.external.Invented`", "scvi.external.Invented"),
    ],
)
def test_check_post_reports_problems(workspace, old, new, problem):
    problems = rb.check_post(BODY.replace(old, new), workspace, check_links=False)
    assert any(problem in p for p in problems), problems


def test_render_post():
    post = {"title": 'A "new" release: 1.5', "description": "d", "body": BODY}
    text, images = rb.render_post(post, rb.PACKAGES["scvi-tools"], (1, 5), date(2027, 2, 1))
    assert text.startswith('---\nslug: scvi-tools-v1-5\ntitle: "A \\"new\\" release: 1.5"\n')
    assert "date: 2027-02-01" in text
    assert images["drvi-1"] == "img/blog-post-scvi-tools-v1p5/drvi-1.png"
    assert "src={useBaseUrl('img/blog-post-scvi-tools-v1p5/drvi-1.png')}" in text
    assert "image:" not in text


def test_convert_notebook_extracts_figures(tmp_path):
    image = pytest.importorskip("PIL.Image")

    def png(width, height):
        buf = io.BytesIO()
        image.new("RGB", (width, height)).save(buf, "PNG")
        return {"data": {"image/png": base64.b64encode(buf.getvalue()).decode()}}

    cells = [
        {"cell_type": "markdown", "source": ["# My tutorial\n", "text"]},
        {"cell_type": "code", "source": ["plot()"], "outputs": [png(2000, 1000), png(20, 20), {"text": "x"}]},
    ]
    path = tmp_path / "nb.ipynb"
    path.write_text(json.dumps({"cells": cells}), encoding="utf-8")
    title, text, n = rb.convert_notebook(path, tmp_path, "nb")
    assert (title, n) == ("My tutorial", 1)
    assert "[figure nb-1: images/nb-1.png, 1600x800]" in text
    assert (tmp_path / "nb-1.png").exists()
