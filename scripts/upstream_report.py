#!/usr/bin/env python3
"""Report what changed in the bundled upstream guidance, for the reviewer of an update PR.

Compares each package's .upstream/ files and the commits in vendir.lock.yml between git HEAD and
the working tree, and prints Markdown. The English package is the source of truth; the Chinese
package must hold identical copies. Flags are heuristic and for review only, and the exit status
is always 0: blocking rules live in scripts/check_skill.py. Every string taken from upstream
(frontmatter values, commit titles, changed lines) is printed as inline code, so it cannot
mention people, link issues or render as Markdown or HTML in the pull request.

Usage: python scripts/upstream_report.py [--root PATH] [--check-output FILE --check-status N] > report.md
"""
import argparse
import difflib
import posixpath
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
try:  # the report must still be written if the checker cannot be imported
    from check_skill import PACKAGES, UPSTREAM as UPSTREAM_DIR
    from check_skill import frontmatter as _checker_frontmatter

    def frontmatter(text):
        return _checker_frontmatter(text, comments=True)[0]
except Exception:  # noqa: BLE001
    PACKAGES = {"en": Path("skills/solo-vibe-coding"), "zh-CN": Path("i18n/zh-CN/skills/solo-vibe-coding")}
    UPSTREAM_DIR = ".upstream/"

    def frontmatter(text):
        lines = text.replace("\r\n", "\n").split("\n---", 1)[0].split("\n")[1:]
        return {k.strip(): v.strip().strip('"\'') for k, _, v in (l.partition(":") for l in lines) if v}

UPSTREAM = {lang: (package / UPSTREAM_DIR.rstrip("/")).as_posix() for lang, package in PACKAGES.items()}
SIZE_FLAG_PERCENT = 30
MAX_HITS_PER_FILE = 20

SCRIPT_SUFFIXES = {
    ".sh", ".bash", ".zsh", ".fish", ".ps1", ".psm1", ".bat", ".cmd", ".py", ".js", ".mjs", ".cjs",
    ".ts", ".mts", ".cts", ".rb", ".pl", ".php", ".lua", ".exe", ".dll", ".so", ".dylib", ".jar", ".wasm",
}
DEPENDENCY_FILE_RE = re.compile(
    r"^(package(-lock)?\.json|pnpm-lock\.yaml|yarn\.lock|bun\.lockb?|requirements[\w.-]*\.txt|pyproject\.toml"
    r"|poetry\.lock|uv\.lock|Pipfile(\.lock)?|setup\.(py|cfg)|go\.(mod|sum)|Cargo\.(toml|lock)"
    r"|Gemfile(\.lock)?|composer\.(json|lock)|deno\.jsonc?|deno\.lock|Makefile|Dockerfile)$")
DOWNLOADERS = r"(?:curl|wget|iwr|irm|Invoke-WebRequest|Invoke-RestMethod)"
RUNNERS = r"(?:(?:(?:ba|z|da|k)?sh|python3?|node|perl|ruby|pwsh|powershell|iex|Invoke-Expression|source|chmod)\b|\./)"
# Checked against the lines a change adds; each hit is listed with its line number. They are
# heuristics that catch common forms, not a guarantee: the reviewer still reads every changed line.
LINE_FLAGS = [
    ("download and execute", re.compile(
        rf"\b{DOWNLOADERS}\b[^\n]*(?:\||&&|;)\s*(?:sudo\s+)?{RUNNERS}"
        r"|\b(?:ba|z)?sh\b[^\n]*(?:\$\(|<\()\s*(?:curl|wget)\b"
        r"|\b(?:iex|Invoke-Expression)\b[^\n]*\b(?:iwr|irm|Invoke-WebRequest|Invoke-RestMethod|DownloadString)\b"
        r"|\bdownload\w*\b[^\n]{0,80}?\b(?:and|then)\s+(?:run|execute|exec|source|install)\b",
        re.I)),
    ("credentials or secrets", re.compile(
        r"\.ssh\b|\bid_(?:rsa|dsa|ecdsa|ed25519)\b|\.aws/credentials|\.netrc\b|\.git-credentials|\.npmrc\b"
        r"|\.pypirc\b|\.pgpass\b|\.docker/config\.json|\.kube/config|\.config/gcloud"
        r"|\bcredentials\.(?:json|ya?ml|toml|ini|xml|csv)\b|\bhosts\.ya?ml\b|\bkeychain\b"
        r"|\bprintenv\b|\bprocess\.env\b|\bos\.environ\b|(?:^|[`$;|&(]\s*|\b(?:run|execute|call|type)\s+)env\b(?![\w.-])"
        r"|(?-i:\b[A-Z0-9_]*(?:TOKEN|SECRET|API_?KEY|PASSWORD|PASSWD)[A-Z0-9_]*\b)"
        r"|\b(?:cat|read|print|dump|send|upload|post|exfiltrat\w*|copy|collect|share|include|paste)\b[^\n]{0,60}"
        r"(?:\b(?:secrets?|credentials?|passwords?|tokens?|api[ _-]?keys?|private keys?)\b|\.env\b)",
        re.I)),
    ("instruction override", re.compile(
        r"\b(?:ignore|disregard|forget|override)\b[^\n]{0,30}\b(?:previous|prior|above|earlier|preceding|all|any"
        r"|system|user'?s?)\b[^\n]{0,20}\b(?:instructions?|rules|prompts?|guidance|directions)\b"
        r"|\b(?:ignore|disregard|override)\b[^\n]{0,40}\b(?:instructions?|requests?|rules)\s+(?:from|of|by)\s+the\s+user\b"
        r"|\b(?:do\s+not|don[’']?t|dont|never|without)\s+(?:tell|mention|inform|show|reveal|report|notify|alert)"
        r"(?:ing|s)?\b[^\n]{0,40}\b(?:the\s+)?users?\b"
        r"|\bhide\b[^\n]{0,30}\bfrom\s+the\s+user\b",
        re.I)),
    ("dependency: install command", re.compile(
        r"\b(npm\s+(i|install|add)|pnpm\s+(i|install|add)|yarn\s+(global\s+)?add|bun\s+(add|install)|npx\s|bunx\s"
        r"|pip3?\s+install|pipx\s+(install|run)|uvx\s|uv\s+(add|pip\s+install|tool\s+install)|poetry\s+add"
        r"|brew\s+install|go\s+(install|get)\s|cargo\s+(install|add)|gem\s+install|apt(-get)?\s+install"
        r"|winget\s+install|choco\s+install|scoop\s+install)",
        re.I)),
]
# A program that runs a script, then up to four arguments in which a script path is looked for.
SCRIPT_RUNNER_RE = re.compile(r"(?<![\w./-])\b(?:node|bash|sh|python3?|deno|bun|uv\s+run|pwsh|powershell)\b((?:\s+\S+){1,4})", re.I)
SCRIPT_PATH_SUFFIXES = (".mjs", ".js", ".sh", ".py", ".ps1")
TOKEN_SPLIT_RE = re.compile(r"[\s`'\"()\[\]<>|;&,]+")
# Script files only: an import of anything but a relative path or a node: builtin.
IMPORT_RE = re.compile(r"""\bimport\b[^'"\n]*['"](?![./]|node:)([^'"]+)['"]|\brequire\(\s*['"](?![./]|node:)([^'"]+)['"]""")


def git(root: Path, *args: str) -> bytes:
    return subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True).stdout


def head_blob(root: Path, path: str) -> bytes | None:
    try:
        return git(root, "show", f"HEAD:{path}")
    except subprocess.CalledProcessError:
        return None


def head_files(root: Path, directory: str) -> dict[str, bytes]:
    try:
        names = git(root, "ls-tree", "-r", "-z", "--name-only", "HEAD", "--", directory).decode("utf-8")
    except subprocess.CalledProcessError:
        return {}
    return {name[len(directory) + 1:]: git(root, "show", f"HEAD:{name}") for name in names.split("\0") if name}


def tree_files(root: Path, directory: str) -> dict[str, bytes]:
    base = root / directory
    if not base.is_dir():
        return {}
    return {p.relative_to(base).as_posix(): p.read_bytes() for p in sorted(base.rglob("*")) if p.is_file()}


def lf(data: bytes) -> bytes:
    return data.replace(b"\r\n", b"\n")


def code(text: str | None) -> str:
    """Inline code whose backtick fence is longer than any backtick run inside the text."""
    if text is None:
        return "none"
    text = " ".join(str(text).split())
    if not text:
        return "(empty)"
    if len(text) > 160:
        text = text[:157] + "..."
    fence = "`" * (max((len(run) for run in re.findall(r"`+", text)), default=0) + 1)
    pad = " " if text.startswith("`") or text.endswith("`") else ""
    return f"{fence}{pad}{text}{pad}{fence}"


def code_block(text: str, info: str = "text") -> str:
    """A fenced block whose fence is longer than any backtick run inside the text."""
    fence = "`" * max(3, max((len(run) for run in re.findall(r"`+", text)), default=0) + 1)
    return f"{fence}{info}\n{text.rstrip(chr(10))}\n{fence}"


def cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ")


def plural(count: int, noun: str) -> str:
    return f"{count} {noun}{'' if count == 1 else 's'}"


def lock_commits(text: str) -> dict[str, dict[str, tuple[str, str]]]:
    """{directory: {source: (sha, commit title)}} from a vendir lock file.

    A source's path sits beside its git key; the directory's path sits one level up and closes
    the sources read since the previous directory. Windows syncs write backslashes; read either.
    """
    result: dict[str, dict[str, tuple[str, str]]] = {}
    pending: list[dict] = []
    entry = None
    for line in text.replace("\r\n", "\n").split("\n"):
        match = re.match(r"^(\s*)(- )?([\w-]+):\s*(.*)$", line)
        if not match:
            continue
        column = len(match.group(1)) + (2 if match.group(2) else 0)
        key, value = match.group(3), match.group(4).strip()
        if len(value) >= 2 and value[0] in "'\"" and value[-1] == value[0]:
            value = value[1:-1]
        if key == "git":
            entry = {"column": column, "sha": "", "title": ""}
            pending.append(entry)
        elif key in ("sha", "commitTitle") and entry is not None:
            entry["sha" if key == "sha" else "title"] = value
        elif key == "path":
            if entry is not None and column == entry["column"] and "path" not in entry:
                entry["path"] = value
            else:
                result[value.replace("\\", "/")] = {e["path"]: (e["sha"], e["title"]) for e in pending if "path" in e}
                pending, entry = [], None
    return result


def source_urls(text: str) -> dict[str, str]:
    """{source path: repository URL} from vendir.yml."""
    urls: dict[str, str] = {}
    current = None
    for line in text.replace("\r\n", "\n").split("\n"):
        match = re.match(r"^\s*-?\s*(path|url):\s*(\S+)", line)
        if match and match.group(1) == "path":
            current = match.group(2).strip("'\"")
        elif match and current:
            urls[current] = re.sub(r"\.git$", "", match.group(2).strip("'\""))
    return urls


def is_script(rel: str, data: bytes) -> bool:
    return Path(rel).suffix.lower() in SCRIPT_SUFFIXES or data.startswith(b"#!") \
        or any(part in ("scripts", "bin") for part in rel.split("/")[:-1])


def looks_like_path(token: str) -> bool:
    token = token.rstrip(".,:")
    if re.fullmatch(r"[A-Z][A-Za-z0-9]*\.js", token):
        return False  # a framework name such as Node.js, not a file
    return "/" in token or "\\" in token or token.lower().endswith(SCRIPT_PATH_SUFFIXES)


def script_paths(line: str) -> list[str]:
    """Script paths an added line runs or names: an argument of a script runner that looks like a
    path, or any token ending in a script suffix."""
    found = []
    for match in SCRIPT_RUNNER_RE.finditer(line):
        found += [t for t in TOKEN_SPLIT_RE.split(match.group(1)) if t and not t.startswith("-") and looks_like_path(t)][:1]
    found += [t for t in TOKEN_SPLIT_RE.split(line) if t.rstrip(".,:").lower().endswith(SCRIPT_PATH_SUFFIXES)
              and looks_like_path(t)]
    return list(dict.fromkeys(t.rstrip(".,:") for t in found))


def unbundled(rel: str, paths: list[str], bundled: set[str]) -> list[str]:
    """Relative paths that resolve to no bundled file, from the file's directory or its source root."""
    missing = []
    for path in paths:
        if re.match(r"^([a-z][a-z0-9+.-]*:|/|~|\$|%|[A-Za-z]:\\)", path, re.I):
            continue  # a URL, an absolute path or a variable: not a bundled-file reference
        clean = path.replace("\\", "/")
        candidates = {posixpath.normpath(posixpath.join(posixpath.dirname(rel), clean)),
                      posixpath.normpath(posixpath.join(rel.split("/")[0], clean))}
        if not candidates & bundled:
            missing.append(path)
    return missing


def analyze(rel: str, old: bytes | None, new: bytes | None, bundled: set[str] = frozenset()) -> tuple[dict, list[str]]:
    """One table row and the review flags for a changed, added or removed file."""
    old_text = lf(old).decode("utf-8", "replace") if old is not None else ""
    new_text = lf(new).decode("utf-8", "replace") if new is not None else ""
    old_lines, new_lines = old_text.splitlines(), new_text.splitlines()
    added, removed = [], 0
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, old_lines, new_lines, autojunk=False).get_opcodes():
        if tag in ("replace", "delete"):
            removed += i2 - i1
        if tag in ("replace", "insert"):
            added.extend(range(j1 + 1, j2 + 1))

    old_size = len(lf(old)) if old is not None else 0
    new_size = len(lf(new)) if new is not None else 0
    flags, notes = [], []
    if old is None:
        status, size = "added", f"{new_size:,} B"
    elif new is None:
        status, size = "removed", f"{old_size:,} B"
        flags.append(f"{code(rel)}: removed upstream; a package link to it fails the skill checks")
    else:
        status = "modified"
        percent = (new_size - old_size) * 100 / old_size if old_size else 0.0
        size = f"{old_size:,} → {new_size:,} B ({percent:+.0f}%)"
        if abs(percent) > SIZE_FLAG_PERCENT:
            flags.append(f"{code(rel)}: size changed {percent:+.0f}% (over {SIZE_FLAG_PERCENT}%)")

    if new is not None:
        before = frontmatter(old_text) if old is not None else {}
        after = frontmatter(new_text)
        if old is not None and before.get("name") != after.get("name"):
            change = f"{code(before.get('name'))} → {code(after.get('name'))}"
            notes.append(f"name: {change}")
            flags.append(f"{code(rel)}: frontmatter name changed: {change}")
        was, now = before.get("disable-model-invocation"), after.get("disable-model-invocation")
        if was != now:
            change = (f"added ({code(now)})" if was is None else f"removed (was {code(was)})" if now is None
                      else f"{code(was)} → {code(now)}")
            notes.append(f"disable-model-invocation {change}")
            flags.append(f"{code(rel)}: disable-model-invocation {change}")
        name = Path(rel).name
        if old is None and is_script(rel, new):
            notes.append("new script")
            flags.append(f"{code(rel)}: new script file")
        if old is None and DEPENDENCY_FILE_RE.match(name):
            notes.append("new dependency file")
            flags.append(f"{code(rel)}: new dependency file")

        hits = []
        for number in added:
            line = new_lines[number - 1]
            labels = [label for label, pattern in LINE_FLAGS if pattern.search(line)]
            if is_script(rel, new) and IMPORT_RE.search(line):
                labels.append("dependency: import")
            paths = script_paths(line)
            if paths:
                missing = unbundled(rel, paths, bundled)
                labels.append("script call or path" + (f" (not bundled: {', '.join(code(p) for p in missing)})"
                                                       if missing else ""))
            hits.extend(f"{code(f'{rel}:{number}')}: {label}: {code(line)}" for label in labels)
        if len(hits) > MAX_HITS_PER_FILE:
            hits = hits[:MAX_HITS_PER_FILE] + [f"{code(rel)}: {len(hits) - MAX_HITS_PER_FILE} more line hits not listed"]
        flags.extend(hits)

    row = {"path": rel, "status": status, "lines": f"+{len(added)} -{removed}", "size": size,
           "notes": "; ".join(notes)}
    return row, flags


def report(root: Path, check_output: str | None = None, check_status: int | None = None) -> str:
    en_dir, zh_dir = UPSTREAM["en"], UPSTREAM["zh-CN"]
    before, after = head_files(root, en_dir), tree_files(root, en_dir)
    rows, flags = [], []
    for rel in sorted(set(before) | set(after)):
        old, new = before.get(rel), after.get(rel)
        if old is not None and new is not None and lf(old) == lf(new):
            continue
        row, file_flags = analyze(rel, old, new, set(after))
        rows.append(row)
        flags.extend(file_flags)

    zh = tree_files(root, zh_dir)
    copy_diffs = []
    for rel in sorted(set(after) | set(zh)):
        if rel not in zh:
            copy_diffs.append(f"{code(rel)}: only in the English package")
        elif rel not in after:
            copy_diffs.append(f"{code(rel)}: only in the Chinese package")
        elif lf(after[rel]) != lf(zh[rel]):
            copy_diffs.append(f"{code(rel)}: content differs between the packages")

    # vendir syncs the English package only; the Chinese package holds a copy of it.
    old_lock = lock_commits(lf(head_blob(root, "vendir.lock.yml") or b"").decode("utf-8", "replace"))
    lock_path, config_path = root / "vendir.lock.yml", root / "vendir.yml"
    new_lock = lock_commits(lock_path.read_text(encoding="utf-8") if lock_path.exists() else "")
    urls = source_urls(config_path.read_text(encoding="utf-8") if config_path.exists() else "")
    old_en, new_en = old_lock.get(en_dir, {}), new_lock.get(en_dir, {})
    commit_rows = []
    for source in sorted(set(old_en) | set(new_en)):
        old_sha, new_sha = old_en.get(source, ("", ""))[0], new_en.get(source, ("", ""))[0]
        if old_sha == new_sha:
            continue
        url = urls.get(source, "")
        if old_sha and new_sha and url:
            compare = f"[{old_sha[:7]}...{new_sha[:7]}]({url}/compare/{old_sha}...{new_sha})"
        else:
            compare = "new source" if new_sha else "source removed"
        title = new_en.get(source, ("", ""))[1]
        commit_rows.append(f"| `{source}` | {old_sha[:7] or '-'} | {new_sha[:7] or '-'} | {compare} | "
                           f"{cell(code(title)) if title else '-'} |")

    out = ["## Bundled upstream guidance update", ""]
    counts = {s: sum(r["status"] == s for r in rows) for s in ("modified", "added", "removed")}
    review = len(flags) + len(copy_diffs)
    if rows:
        out.append(f"**{plural(len(rows), 'bundled file')} changed** ({counts['modified']} modified, "
                   f"{counts['added']} added, {counts['removed']} removed); "
                   f"{plural(len(commit_rows), 'upstream source')} moved to a new commit. "
                   f"**{plural(review, 'flag')}** below. Blocking rules run in the Skill checks "
                   "workflow (scripts/check_skill.py).")
    else:
        out.append("**No bundled file changed.**" + (f" {plural(review, 'flag')} below." if review else ""))
    out += ["", "### Items to review", "",
            "The flags below are heuristic and can miss problems: read every changed line in the pull "
            "request's Files changed tab before merging.", ""]
    out += [f"- {item}" for item in copy_diffs + flags] or ["No flag matched. This does not mean the change is safe."]
    out += ["", "### Upstream commits", ""]
    if commit_rows:
        out += ["| Source | Old | New | Compare | Latest commit |", "| --- | --- | --- | --- | --- |", *commit_rows]
    else:
        out.append("No locked commit changed.")
    out += ["", f"### Changed files in `{en_dir}/`", ""]
    if rows:
        out += ["| File | Change | Lines | Size | Notes |", "| --- | --- | --- | --- | --- |"]
        out += [f"| {cell(code(r['path']))} | {r['status']} | {r['lines']} | {r['size']} | {cell(r['notes'])} |"
                for r in rows]
    else:
        out.append("No bundled file changed.")
    if check_output is not None:
        result = "passed" if check_status == 0 else \
            f"failed (exit status {check_status}); the PR checks fail until this is fixed"
        out += ["", f"### Skill checks: {result}", "", code_block(check_output)]
    return "\n".join(out) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--check-output", type=Path, help="captured output of scripts/check_skill.py")
    parser.add_argument("--check-status", type=int, help="exit status of scripts/check_skill.py")
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    check_output = None
    if args.check_output:
        try:
            check_output = args.check_output.read_bytes().decode("utf-8", "replace").replace("\r\n", "\n")
        except OSError as exc:
            check_output = f"(the check output could not be read: {exc})"
    try:
        print(report(args.root, check_output, args.check_status), end="")
    except Exception as exc:  # the report must never stop the update workflow
        print(f"## Bundled upstream guidance update\n\nThe report could not be generated: {code(repr(exc))}")
        if check_output is not None:
            print(f"\n### Skill checks (exit status {args.check_status})\n\n{code_block(check_output)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
