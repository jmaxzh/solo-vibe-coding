#!/usr/bin/env python3
"""Structural checks for the English and Chinese skill packages.

Blocking errors exit with status 1; warnings are printed but never fail the run.
External URLs are checked separately by lychee (see lychee.toml). Bundled upstream copies under
<package>/.upstream/ are third-party text: they are only checked for links that resolve inside the
package, for identical copies in both packages, and against vendir.yml.

Usage: python scripts/check_skill.py [--root PATH]
       python scripts/check_skill.py --family-links PATH...  (print the files that the family entries
       below these paths stand for, as Markdown links for lychee)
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
SKILL_MD_MAX_BYTES = 8 * 1024  # SKILL.md size target set when the guidance was restructured (LF)
REFERENCE_WARN_BYTES = 25 * 1024  # warning only
UPSTREAM = ".upstream/"  # bundled third-party copies inside each package
VENDIR_DIRECTORY = f"{PACKAGES['en'].as_posix()}/{UPSTREAM.rstrip('/')}"  # the Chinese copy is made from it
LICENSE_FILE_RE = re.compile(r"^(LICENSE|LICENCE|COPYING|NOTICE)", re.I)
GLOB_CHARS = set("*?[]{}")

LINK_RE = re.compile(r"\[([^\]]*)\]\(<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\)")
SKILL_MARK_RE = re.compile(r"<!--\s*skill:\s*([\w.-]+/[\w.-]+)@(\S+?)\s*-->")
# One entry for several skills of a repository: dir is their path pattern, a table lists the skills.
FAMILY_MARK_RE = re.compile(r"<!--\s*skills:\s*([\w.-]+/[\w.-]+)@(\S+)\s+dir=(\S+)\s*-->")
FAMILY_ANY_RE = re.compile(r"<!--\s*skills:.*?-->", re.S)
FAMILY_PATH_RE = re.compile(r"`[^`\n]*\{(?:name|path)\}[^`\n]*/SKILL\.md`")  # as shown to readers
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
# Bundled third-party text follows CommonMark more closely: fences at any indentation, indented
# code blocks, comments, inline code of any backtick length, reference definitions and HTML links.
FENCE_OPEN_RE = re.compile(r"^[ \t]*(`{3,}|~{3,})(.*)$")
LIST_ITEM_RE = re.compile(r"^([ \t]*)([-+*]|\d{1,9}[.)])([ \t]+|$)")
SPAN_RE = re.compile(r"<!--.*?-->|(?<!`)(`+)(?!`)(?:(?!\n[ \t]*\n).)*?(?<!`)\1(?!`)", re.S)
REF_DEF_RE = re.compile(  # [label]: target, optionally with a quoted title; [^1]: is a footnote
    r"^[ \t]*\[(?!\^)[^\]\n]+\]:[ \t]*<?([^\s>]+)>?(?:[ \t]+(?:\"[^\"\n]*\"|'[^'\n]*'|\([^)\n]*\)))?[ \t]*$", re.M)
HREF_RE = re.compile(r"""\bhref\s*=\s*(?:"([^"]*)"|'([^']*)')""", re.I)

errors: list[str] = []
warnings: list[str] = []


def strip_code(text: str) -> str:
    """Blank out fenced code blocks, keeping their line breaks so line numbers stay true."""
    return FENCE_RE.sub(lambda m: "\n" * m.group(0).count("\n"), text)


def indent_width(line: str) -> int:
    width = 0
    for char in line:
        if char == " ":
            width += 1
        elif char == "\t":
            width += 4 - width % 4
        else:
            break
    return width


def fence_of(text: str) -> tuple[str, int] | None:
    """(character, length) of the code fence that this text opens, if any."""
    opening = FENCE_OPEN_RE.match(text)
    if opening and not (opening.group(1)[0] == "`" and "`" in opening.group(2)):
        return opening.group(1)[0], len(opening.group(1))
    return None


def strip_bundled(text: str) -> str:
    """Blank what does not render as a link in bundled text: fenced code blocks at any indentation
    or right after a list marker, indented code blocks (relative to the enclosing list item), HTML
    comments and inline code.

    Line breaks are kept. This approximates CommonMark closely enough for link extraction."""
    out = []
    fence = None  # (character, length) of the open fence
    comment = False
    lists: list[int] = []  # content columns of the open list items
    prev_text = False  # the previous line belongs to a paragraph, which code cannot interrupt
    in_indented = False
    for line in text.replace("\r\n", "\n").split("\n"):
        stripped = line.strip()
        if fence:
            if stripped and set(stripped) == {fence[0]} and len(stripped) >= fence[1]:
                fence = None
            out.append("")
            continue
        if comment:
            comment = "-->" not in line
            out.append("")
            continue
        width = indent_width(line)
        if not stripped:
            out.append(line)
            prev_text = False
            continue
        if prev_text is False and lists and width < lists[-1]:
            while lists and width < lists[-1]:
                lists.pop()  # a line after a blank line, left of the item's content, ends the item
        base = lists[-1] if lists else 0
        if in_indented and width >= base + 4:
            out.append("")
            continue
        in_indented = False
        fence = fence_of(line)
        if fence:
            out.append("")
            prev_text = False
            continue
        if not prev_text and width >= base + 4:
            in_indented = True
            out.append("")
            continue
        if stripped.startswith("<!--") and "-->" not in stripped:
            comment = True
            out.append("")
            continue
        item = LIST_ITEM_RE.match(line)
        if item:
            while lists and lists[-1] > indent_width(item.group(1)):
                lists.pop()
            spaces = len(item.group(3))
            lists.append(indent_width(item.group(1)) + len(item.group(2)) + (spaces if 1 <= spaces <= 4 else 1))
            # A fence can open right after the marker, as in "- ```md"; it closes at any indentation.
            fence = fence_of(line[item.end():]) if 1 <= spaces <= 4 else None
            if fence:
                out.append("")
                prev_text = False
                continue
        out.append(line)
        prev_text = not HEADING_RE.match(line.lstrip())
    return SPAN_RE.sub(lambda m: "\n" * m.group(0).count("\n"), "\n".join(out))


def bundled_targets(body: str) -> list[tuple[int, str]]:
    """Inline links, reference definitions and href attributes in stripped bundled text."""
    found = [(m.start(), m.group(2)) for m in LINK_RE.finditer(body)]
    found += [(m.start(), m.group(1)) for m in REF_DEF_RE.finditer(body)]
    found += [(m.start(), m.group(1) if m.group(1) is not None else m.group(2)) for m in HREF_RE.finditer(body)]
    return sorted(found)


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


def strip_comment(value: str) -> str:
    """A one-line YAML value without its trailing comment: text after a closing quote, or from a
    " #" outside quotes. An unclosed quote is returned unchanged."""
    value = value.strip()
    if value[:1] in ("'", '"'):
        quote, i = value[0], 1
        while i < len(value):
            if value[i] == "\\" and quote == '"':
                i += 2
                continue
            if value[i] == quote:
                if quote == "'" and value[i + 1:i + 2] == "'":
                    i += 2
                    continue
                rest = value[i + 1:].strip()
                return value[:i + 1] if not rest or rest.startswith("#") else value
            i += 1
        return value
    match = re.search(r"(?:^|\s)#", value)
    return value[:match.start()].strip() if match else value


def frontmatter(text: str, comments: bool = False) -> tuple[dict[str, str], set[str]]:
    """Top-level fields with single-line values, plus the keys written over several lines.

    Multi-line YAML forms (block scalars, continuation lines) are reported rather than emulated,
    so the length check is exact for every value it accepts. With comments, a trailing YAML
    comment is removed first (used for third-party files)."""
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
        if comments:
            value = strip_comment(value)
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
    stops += [m.start() for m in FAMILY_ANY_RE.finditer(text)]
    stops += [m.start() for m in RESOURCE_MARK_RE.finditer(text)]
    stops += [m.start() for m in re.finditer(r"^#{1,2}\s", text, re.M)]
    result = []
    for mark in marks:
        end = min([s for s in stops if s > mark.start()], default=len(text))
        result.append((mark, text[mark.end():end]))
    return result


def family_members(pattern: str, block: str) -> tuple[list[tuple[str, str]], list[str]]:
    """(skill name, file path) for each row of a family entry's table, and problems.

    The pattern holds {name}, or {path} for skills whose directory differs from their name; the
    path then comes from the table's second column, written as inline code."""
    kinds = [k for k in ("{name}", "{path}") if k in pattern]
    if len(kinds) != 1 or pattern.count(kinds[0]) != 1 or not pattern.endswith("/SKILL.md"):
        return [], [f"dir={pattern} needs one {{name}} or {{path}} and must end in /SKILL.md"]
    block = re.split(r"^#{1,6}\s", block, maxsplit=1, flags=re.M)[0]
    table = re.search(r"(?:^\|.*\n?)+", block, re.M)
    rows = [[c.strip() for c in line.strip().strip("|").split("|")] for line in table.group(0).splitlines()] if table else []
    if len(rows) < 4 or not all(re.fullmatch(r":?-+:?", c) for c in rows[1]):
        return [], ["needs a table with a header and at least two skills"]
    members, problems = [], []
    # Rows that the match above leaves out would silently drop their skills from the link check.
    rest = block[table.end():]
    if (rest and not rest.startswith("\n")) or re.search(r"^[ \t]*\|", rest, re.M):
        problems.append("the table is interrupted; start every row with | and keep the rows together")
    for cells in rows[2:]:
        name, value = cells[0], cells[0]
        if len(cells) != len(rows[0]) or not re.fullmatch(r"[\w:.-]+", name):
            problems.append(f"cannot read the table row of {name!r}")
            continue
        if kinds[0] == "{path}":
            path = re.fullmatch(r"`([\w./-]+)`", cells[1])
            if not path:
                problems.append(f"{name} has no `path` in the second column")
                continue
            value = path.group(1)
        members.append((name, pattern.replace(kinds[0], value)))
    for name in sorted({n for n, _ in members if [m for m, _ in members].count(n) > 1}):
        problems.append(f"{name} is listed twice")
    return members, problems


def family_links(paths: list[Path]) -> int:
    """Print one Markdown link per skill file that the family entries in these files stand for."""
    problems = [f"no such path: {p}" for p in paths if not p.exists()]
    files = sorted({f for p in paths for f in ([p] if p.is_file() else p.rglob("*.md"))})
    links = set()
    for path in files:
        if UPSTREAM.rstrip("/") in path.parts:
            continue
        body = strip_code(path.read_text(encoding="utf-8").replace("\r\n", "\n"))
        for mark, block in blocks_after(body, FAMILY_MARK_RE):
            members, found = family_members(mark.group(3), block)
            problems.extend(f"{path.as_posix()}: skills marker {mark.group(1)}: {problem}" for problem in found)
            for _, file in members:
                links.add(f"https://github.com/{mark.group(1)}/blob/{mark.group(2)}/{file}")
    for link in sorted(links):
        print(f"[link](<{link}>)")
    for problem in problems:
        print(f"error: {problem}", file=sys.stderr)
    return 1 if problems else 0


def check_package(lang: str, root: Path) -> dict[str, dict[str, set[str]]]:
    """Check one package; return per-file markers and URLs for parity checks."""
    summary: dict[str, dict[str, set[str]]] = {}
    texts = {}
    for path in sorted(root.rglob("*.md")):
        rel = path.relative_to(root).as_posix()
        if not rel.startswith(UPSTREAM):
            texts[path] = path.read_text(encoding="utf-8")
            continue
        try:  # third-party text: tolerate a byte order mark, report other encodings
            texts[path] = path.read_bytes().decode("utf-8-sig")
        except UnicodeDecodeError:
            errors.append(f"[{lang}] {rel}: not UTF-8")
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
        bundled = rel.startswith(UPSTREAM)
        body = strip_bundled(text) if bundled else strip_code(text)
        if not bundled and path != skill_md and lf_size(path) > REFERENCE_WARN_BYTES:
            warnings.append(f"[{lang}] {rel} is {lf_size(path)} bytes (warn above {REFERENCE_WARN_BYTES})")

        urls = set()
        bundled_links: list[tuple[int, str]] = []
        links = bundled_targets(body) if bundled else [(m.start(), m.group(2)) for m in LINK_RE.finditer(body)]
        for position, target in links:
            if not target:
                continue
            if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):
                if target.startswith(("http://", "https://")):
                    urls.add(target)
                continue
            file_part, _, anchor = target.partition("#")
            base, path = os.path.dirname(rel), file_part
            if bundled and file_part.startswith("/"):  # root-relative: from the bundled source's root
                base, path = "/".join(rel.split("/")[:2]), file_part.lstrip("/")
            dest = os.path.normpath(os.path.join(base, unquote(path))).replace("\\", "/") if file_part else rel
            if dest == ".." or dest.startswith("../"):
                errors.append(f"[{lang}] {rel}: link leaves the package: {target}")
            elif dest not in present:
                errors.append(f"[{lang}] {rel}: missing file: {target}")
            elif bundled:
                continue  # anchors and the rules below are this repository's conventions
            elif anchor and dest in anchor_index and unquote(anchor) not in anchor_index[dest]:
                errors.append(f"[{lang}] {rel}: missing anchor: {target}")
            elif dest.startswith(UPSTREAM) and dest.endswith("/SKILL.md"):
                bundled_links.append((position, dest))
        if bundled:
            continue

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
            # The entry's own local copy (its line's first link to a bundled SKILL.md) must be the
            # skill the marker names; later text in the block may link other bundled skills.
            entry = re.search(r"\S[^\n]*", block)
            if entry:
                start, end = mark.end() + entry.start(), mark.end() + entry.end()
                own = [dest for pos, dest in bundled_links if start <= pos < end]
                if own and (root / own[0]) in texts:
                    found = frontmatter(texts[root / own[0]], comments=True)[0].get("name")
                    if found != name:
                        errors.append(f"[{lang}] {rel}: bundled {own[0]} is named {found!r}, marker says {name!r}")
        families = set()
        if len(FAMILY_ANY_RE.findall(body)) != len(FAMILY_MARK_RE.findall(body)):
            errors.append(f"[{lang}] {rel}: malformed skills marker; write <!-- skills: owner/repo@ref dir=PATTERN -->")
        introduced = set()
        for mark, block in blocks_after(body, FAMILY_MARK_RE):
            introduced |= {mark.end() + m.start() for m in FAMILY_PATH_RE.finditer(block.split("|", 1)[0])}
            repo, ref, pattern = mark.groups()
            members, problems = family_members(pattern, block)
            errors.extend(f"[{lang}] {rel}: skills marker {repo}: {problem}" for problem in problems)
            # Readers see the table's introduction, not the marker, so both must say the same.
            intro = block.split("|", 1)[0]
            for part in (f"](https://github.com/{repo})", f"`{pattern}`", f"`{ref}`"):
                if part not in intro:
                    errors.append(f"[{lang}] {rel}: skills marker {repo}: the text before the table lacks {part}")
            skills |= {f"{repo}@{name}" for name, _ in members}
            families |= {f"{repo}@{ref} {file}" for _, file in members}
        for shown in FAMILY_PATH_RE.finditer(body):
            if shown.start() not in introduced:
                line = body.count("\n", 0, shown.start()) + 1
                errors.append(f"[{lang}] {rel}:{line}: {shown.group(0)} has no skills marker above it")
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
        summary[rel] = {"skills": skills, "resources": resources, "urls": urls,
                        "families": families}
    return summary


def yaml_scalar(value: str) -> str | None:
    """A one-line YAML scalar without comment or matching quotes; None for an unclosed quote."""
    value = strip_comment(value)
    if value[:1] not in ("'", '"'):
        return value
    if len(value) < 2 or value[-1] != value[0]:
        return None
    inner = value[1:-1]
    return inner.replace("''", "'") if value[0] == "'" else inner.replace('\\"', '"').replace("\\\\", "\\")


def vendir_sources(text: str) -> tuple[list[tuple[str, list[str] | None]], list[str]]:
    """Sources of the English package's directory in vendir.yml as (path, include paths), and
    problems. Reads the block style this repository uses; a source whose includePaths cannot be
    read exactly (flow style, a glob, unrecognised lines, no entries) gets None and a problem."""
    lines = []  # (line number, indentation, content) of lines that are not blank or comments
    for number, raw in enumerate(text.replace("\r\n", "\n").split("\n"), 1):
        content = raw.strip()
        if content and not content.startswith("#"):
            lines.append((number, len(raw) - len(raw.lstrip(" ")), content))

    def items(start: int, end: int, column: int) -> list[tuple[int, int]]:
        """Line ranges of the consecutive block-sequence items at this column."""
        result, i = [], start
        while i < end and lines[i][1] == column and lines[i][2].startswith("- "):
            j = i + 1
            while j < end and lines[j][1] > column:
                j += 1
            result.append((i, j))
            i = j
        return result

    def keys(first: int, stop: int, column: int) -> dict[str, tuple[int, str | None]]:
        """{key: (line index, value)} of the mapping that forms one sequence item."""
        found: dict[str, tuple[int, str | None]] = {}
        for i in range(first, stop):
            content = lines[i][2][2:].strip() if i == first else lines[i][2]
            if i == first or lines[i][1] == column + 2:
                match = re.match(r"^([\w.-]+):(?:\s+(.*))?$", content)
                if match:
                    found.setdefault(match.group(1), (i, yaml_scalar(match.group(2) or "")))
        return found

    top = next((i for i, line in enumerate(lines) if line[1] == 0 and line[2] == "directories:"), None)
    directories = items(top + 1, len(lines), lines[top + 1][1]) if top is not None and top + 1 < len(lines) else []
    english = None
    for first, stop in directories:
        found = keys(first, stop, lines[first][1])
        if found.get("path", (0, None))[1] == VENDIR_DIRECTORY:
            english = (stop, found, lines[first][1])
    if english is None or "contents" not in english[1]:
        return [], [f"[vendir] vendir.yml has no directory {VENDIR_DIRECTORY} with contents"]
    stop, found, column = english
    start = found["contents"][0] + 1
    sources: list[tuple[str, list[str] | None]] = []
    problems = []
    for first, end in items(start, stop, lines[start][1]) if start < stop else []:
        column = lines[first][1]
        found = keys(first, end, column)
        name = found.get("path", (0, None))[1] or f"the source at line {lines[first][0]}"
        includes: list[str] | None = []
        if "includePaths" not in found or found["includePaths"][1]:
            includes = None  # missing, or flow style such as [a, b]
        else:
            i, item_column = found["includePaths"][0] + 1, None
            while i < end and includes is not None:
                indent, content = lines[i][1], lines[i][2]
                if indent < column + 2 or (indent == column + 2 and not content.startswith("- ")):
                    break  # the source's next key
                value = yaml_scalar(content[2:]) if content.startswith("- ") else None
                if item_column not in (None, indent) or not value or ": " in value or GLOB_CHARS & set(value):
                    includes = None
                else:
                    item_column = indent
                    includes.append(value)
                i += 1
        if not includes or name.startswith("the source at line"):
            problems.append(f"[vendir] cannot read includePaths of {name}")
            includes = None
        sources.append((name, includes))
    return sources, problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--family-links", type=Path, nargs="+", metavar="PATH")
    args = parser.parse_args()
    if args.family_links:
        return family_links(args.family_links)

    summaries = {}
    file_lists = {}
    for lang, rel_root in PACKAGES.items():
        root = args.root / rel_root
        if not root.is_dir():
            errors.append(f"[{lang}] package directory is missing: {rel_root.as_posix()}")
            continue
        file_lists[lang] = {p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file()}
        summaries[lang] = check_package(lang, root)

    vendir = args.root / "vendir.yml"
    if vendir.exists():
        sources, problems = vendir_sources(vendir.read_text(encoding="utf-8"))
        errors.extend(problems)
        if not sources and not problems:
            errors.append("[vendir] vendir.yml lists no bundled sources")
        for lang, rel_root in PACKAGES.items():
            if lang not in file_lists:
                continue
            for source, includes in sources:
                for include in includes or []:
                    if f"{UPSTREAM}{source}/{include}" not in file_lists[lang]:
                        errors.append(f"[{lang}] bundled file missing: {UPSTREAM}{source}/{include} (listed in vendir.yml)")
                if source.startswith("the source at line"):
                    continue
                # vendir copies a source's top-level legal files by default (legalPaths).
                base = args.root / rel_root / UPSTREAM / source
                if not (base.is_dir() and any(p.is_file() and LICENSE_FILE_RE.match(p.name) for p in base.iterdir())):
                    errors.append(f"[{lang}] {UPSTREAM}{source}/ has no license file "
                                  "(LICENSE*, LICENCE*, COPYING* or NOTICE*)")

    if len(file_lists) == 2:
        en, zh = file_lists["en"], file_lists["zh-CN"]
        for rel in sorted(r for r in en & zh if r.startswith(UPSTREAM)):
            a = (args.root / PACKAGES["en"] / rel).read_bytes().replace(b"\r\n", b"\n")
            b = (args.root / PACKAGES["zh-CN"] / rel).read_bytes().replace(b"\r\n", b"\n")
            if a != b:
                errors.append(f"[parity] bundled copies differ: {rel}")
        for rel in sorted(en - zh):
            errors.append(f"[parity] only in English package: {rel}")
        for rel in sorted(zh - en):
            errors.append(f"[parity] only in Chinese package: {rel}")
        for rel in sorted(set(summaries["en"]) & set(summaries["zh-CN"])):
            for kind in ("skills", "families", "resources", "urls"):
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
    print(f"checked {len(summaries)} packages, {marks} marked skills: "
          f"{len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
