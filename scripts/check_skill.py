#!/usr/bin/env python3
"""Structural checks for the English and Chinese skill packages.

Blocking errors exit with status 1; warnings are printed but never fail the run.
External URLs are checked separately by lychee (see lychee.toml).

Usage: python scripts/check_skill.py [--root PATH]
"""
import argparse
import os
import re
import sys
from pathlib import Path
from urllib.parse import unquote

SKILL_NAME = "solo-vibe-coding"
PACKAGES = {
    "en": Path("skills/solo-vibe-coding"),
    "zh-CN": Path("i18n/zh-CN/skills/solo-vibe-coding"),
}
DESCRIPTION_MAX_CHARS = 1024  # Agent Skills specification limit
SKILL_MD_MAX_BYTES = 12 * 1024  # headroom over the current ~10.3 KiB; tightened after restructuring
REFERENCE_WARN_BYTES = 25 * 1024  # warning only; two reference files exceed it until they are split

LINK_RE = re.compile(r"\[([^\]]*)\]\(<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\)")
SKILL_MARK_RE = re.compile(r"<!--\s*skill:\s*([\w.-]+/[\w.-]+)@(\S+?)\s*-->")
RESOURCE_MARK_RE = re.compile(r"<!--\s*resource:\s*(\S+?)\s*-->")
# skills.sh links must be inline Markdown links; a skill page target is owner/repo/skill.
SKILLS_SH_RE = re.compile(
    r"(?:https?:)?//(?:www\.)?skills\.sh(?::\d+)?/|(?<![\w./-])www\.skills\.sh(?::\d+)?/", re.I)
TARGET_RE = re.compile(r"\]\(\s*<?([^)\s>]+)")  # every inline link target, also around images
NOT_LINK_RE = re.compile(r"<!--.*?-->|`[^`\n]*`", re.S)  # comments and inline code are not links
SKILL_PAGE_RE = re.compile(
    r"^https?://(?:www\.)?skills\.sh(?::\d+)?/(?!docs(?:/|$))([^/?#]+/[^/?#]+/[^/?#]+?)/?(?:[?#].*)?$", re.I)
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
FENCE_RE = re.compile(r"^(```|~~~).*?^\1", re.S | re.M)

errors: list[str] = []
warnings: list[str] = []


def strip_code(text: str) -> str:
    """Blank out fenced code blocks, keeping their line breaks so line numbers stay true."""
    return FENCE_RE.sub(lambda m: "\n" * m.group(0).count("\n"), text)


def slugify(heading: str) -> str:
    """GitHub-style anchor for a heading's rendered text."""
    text = LINK_RE.sub(r"\1", heading)
    text = re.sub(r"[`*]", "", text).strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def anchors_of(text: str) -> set[str]:
    seen: dict[str, int] = {}
    result = set()
    for line in strip_code(text).splitlines():
        match = HEADING_RE.match(line)
        if not match:
            continue
        slug = slugify(match.group(2))
        count = seen.get(slug, 0)
        seen[slug] = count + 1
        result.add(slug if count == 0 else f"{slug}-{count}")
    return result


def lf_size(path: Path) -> int:
    """Byte size with LF line endings, so Windows checkouts measure like CI."""
    return len(path.read_bytes().replace(b"\r\n", b"\n"))


def frontmatter(text: str) -> tuple[dict[str, str], set[str]]:
    """Top-level fields with single-line values, plus the keys written over several lines.

    Multi-line YAML forms (block scalars, continuation lines) are reported rather than emulated,
    so the length check is exact for every value it accepts."""
    text = text.replace("\r\n", "\n")
    if not text.startswith("---\n"):
        return {}, set()
    lines = text[4:].split("\n---", 1)[0].split("\n")
    fields: dict[str, str] = {}
    multiline: set[str] = set()
    key = None
    for line in lines:
        if line[:1] in (" ", "\t"):
            if key and line.strip():
                multiline.add(key)
            continue
        key, sep, value = line.partition(":")
        if not sep:
            key = None
            continue
        key, value = key.strip(), value.strip()
        if value[:1] in (">", "|") or not value:
            multiline.add(key)
        if value[:1] in ("'", '"') and (len(value) < 2 or value[-1] != value[0]):
            multiline.add(key)  # an unclosed quote continues on the next line
        elif value[:1] == '"':
            value = value[1:-1].replace('\\"', '"').replace("\\\\", "\\")
        elif value[:1] == "'":
            value = value[1:-1].replace("''", "'")
        fields[key] = value
    return fields, multiline


def blocks_after(text: str, pattern: re.Pattern) -> list[tuple[re.Match, str]]:
    """Each marker with the text that follows it up to the next marker or section heading.

    Resource entries put their own ### title after the marker, so only # and ## end a block.
    """
    marks = list(pattern.finditer(text))
    stops = [m.start() for m in SKILL_MARK_RE.finditer(text)]
    stops += [m.start() for m in RESOURCE_MARK_RE.finditer(text)]
    stops += [m.start() for m in re.finditer(r"^#{1,2}\s", text, re.M)]
    result = []
    for mark in marks:
        end = min([s for s in stops if s > mark.start()], default=len(text))
        result.append((mark, text[mark.end():end]))
    return result


def check_package(lang: str, root: Path) -> dict[str, dict[str, set[str]]]:
    """Check one package; return per-file markers and URLs for parity checks."""
    summary: dict[str, dict[str, set[str]]] = {}
    files = sorted(p for p in root.rglob("*.md"))
    texts = {p: p.read_text(encoding="utf-8") for p in files}
    # Exact-case relative paths, so a link that only resolves on a case-insensitive disk fails here too.
    present = {"."} | {p.relative_to(root).as_posix() for p in root.rglob("*")}
    anchor_index = {p.relative_to(root).as_posix(): anchors_of(t) for p, t in texts.items()}

    skill_md = root / "SKILL.md"
    if not skill_md.exists():
        errors.append(f"[{lang}] SKILL.md is missing")
    else:
        meta, multiline = frontmatter(texts[skill_md])
        for key in sorted({"name", "description"} & multiline):
            errors.append(f"[{lang}] SKILL.md {key} must be a single-line value (plain or quoted)")
        if meta.get("name") != SKILL_NAME:
            errors.append(f"[{lang}] SKILL.md name is {meta.get('name')!r}, expected {SKILL_NAME!r}")
        description = meta.get("description", "")
        if not description:
            errors.append(f"[{lang}] SKILL.md has no description")
        elif len(description) > DESCRIPTION_MAX_CHARS:
            errors.append(f"[{lang}] description has {len(description)} chars (max {DESCRIPTION_MAX_CHARS})")
        size = lf_size(skill_md)
        if size > SKILL_MD_MAX_BYTES:
            errors.append(f"[{lang}] SKILL.md is {size} bytes (max {SKILL_MD_MAX_BYTES})")

    for path, text in texts.items():
        rel = path.relative_to(root).as_posix()
        body = strip_code(text)
        if path != skill_md and lf_size(path) > REFERENCE_WARN_BYTES:
            warnings.append(f"[{lang}] {rel} is {lf_size(path)} bytes (warn above {REFERENCE_WARN_BYTES})")

        urls = set()
        for _, target in LINK_RE.findall(body):
            if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):
                if target.startswith(("http://", "https://")):
                    urls.add(target)
                continue
            file_part, _, anchor = target.partition("#")
            dest = os.path.normpath(os.path.join(os.path.dirname(rel), unquote(file_part))).replace("\\", "/") \
                if file_part else rel
            if dest == ".." or dest.startswith("../"):
                errors.append(f"[{lang}] {rel}: link leaves the package: {target}")
            elif dest not in present:
                errors.append(f"[{lang}] {rel}: missing file: {target}")
            elif anchor and dest in anchor_index and unquote(anchor) not in anchor_index[dest]:
                errors.append(f"[{lang}] {rel}: missing anchor: {target}")

        # skills.sh answers 200 even for pages that do not exist, so each skill page must sit in a
        # skill-marker block and name that marker's skill.
        skills = set()
        covered = []
        for mark, block in blocks_after(body, SKILL_MARK_RE):
            repo, name = mark.group(1), mark.group(2)
            skills.add(f"{repo}@{name}")
            covered.append((mark.end(), mark.end() + len(block), repo, name))
            pattern = rf"https://(?:github\.com|raw\.githubusercontent\.com)/{re.escape(repo)}/"
            if not re.search(pattern, block, re.I):
                errors.append(f"[{lang}] {rel}: marker {repo}@{name} has no link into {repo}")
        targets = []
        for link in TARGET_RE.finditer(body):
            targets.append((link.start(1), link.end(1)))
            page = SKILL_PAGE_RE.match(link.group(1))
            if not page:
                continue
            owner = [c for c in covered if c[0] <= link.start() < c[1]]
            if not owner:
                errors.append(f"[{lang}] {rel}: skill page {link.group(1)} is outside any skill marker block")
            elif unquote(page.group(1)).lower() != f"{owner[0][2]}/{owner[0][3]}".lower():
                errors.append(f"[{lang}] {rel}: skill page {link.group(1)} does not match marker "
                              f"{owner[0][2]}@{owner[0][3]}")
        skip = targets + [(m.start(), m.end()) for m in NOT_LINK_RE.finditer(body)]
        for mention in SKILLS_SH_RE.finditer(body):
            if not any(a <= mention.start() < b for a, b in skip):
                line = body.count("\n", 0, mention.start()) + 1
                errors.append(f"[{lang}] {rel}:{line}: write skills.sh links as inline Markdown links")
        resources = set()
        for mark, block in blocks_after(body, RESOURCE_MARK_RE):
            url = mark.group(1)
            resources.add(url)
            if f"]({url})" not in block:
                errors.append(f"[{lang}] {rel}: resource marker {url} has no matching link")
        summary[rel] = {"skills": skills, "resources": resources, "urls": urls}
    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    args = parser.parse_args()

    summaries = {}
    file_lists = {}
    for lang, rel_root in PACKAGES.items():
        root = args.root / rel_root
        if not root.is_dir():
            errors.append(f"[{lang}] package directory is missing: {rel_root.as_posix()}")
            continue
        file_lists[lang] = {p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file()}
        summaries[lang] = check_package(lang, root)

    if len(file_lists) == 2:
        en, zh = file_lists["en"], file_lists["zh-CN"]
        for rel in sorted(en - zh):
            errors.append(f"[parity] only in English package: {rel}")
        for rel in sorted(zh - en):
            errors.append(f"[parity] only in Chinese package: {rel}")
        for rel in sorted(set(summaries["en"]) & set(summaries["zh-CN"])):
            for kind in ("skills", "resources", "urls"):
                a, b = summaries["en"][rel][kind], summaries["zh-CN"][rel][kind]
                for item in sorted(a - b):
                    errors.append(f"[parity] {rel}: {kind} only in English: {item}")
                for item in sorted(b - a):
                    errors.append(f"[parity] {rel}: {kind} only in Chinese: {item}")

    for line in warnings:
        print(f"warning: {line}")
    for line in errors:
        print(f"error: {line}")
    marks = sum(len(f["skills"]) for f in summaries.get("en", {}).values())
    print(f"checked {len(summaries)} packages, {marks} skill markers: "
          f"{len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
