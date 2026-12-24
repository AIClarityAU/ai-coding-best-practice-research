"""Shared loaders for the generator and the lint. Standard library only.

Includes a small YAML-subset parser (maps, block lists of scalars, inline lists,
quoted strings) so the repo needs no third-party dependency.
"""
import json
import re
from pathlib import Path

REPO_SLUG = "AIClarityAU/ai-coding-best-practice-research"  # pii-ok: test fixture id or public repo slug, not a secret
RAW_BASE = f"https://raw.githubusercontent.com/{REPO_SLUG}/main"
BLOB_BASE = f"https://github.com/{REPO_SLUG}/blob/main"

VERDICTS = ["adopt", "test", "watch", "ignore"]
LEVELS = ["E0", "E1", "E2", "E3", "E4", "E5"]
DIRECTIONS = ["positive", "null", "negative"]
STATUSES = ["current", "retired"]
EFFORTS = ["small", "medium", "large"]
EXP_STATUSES = ["planned", "running", "completed", "abandoned"]


# ---------------------------------------------------------------- mini YAML  # pii-ok: test fixture id or public repo slug, not a secret
def _strip_comment(line):
    in_q = None
    for i, ch in enumerate(line):
        if in_q:
            if ch == "\\" and in_q == '"':
                continue
            if ch == in_q:
                in_q = None
        elif ch in "\"'":
            in_q = ch
        elif ch == "#" and (i == 0 or line[i - 1] in " \t"):
            return line[:i]
    return line


def _split_inline(s):
    parts, cur, in_q, esc = [], "", None, False
    for ch in s:
        if in_q:
            cur += ch
            if esc:
                esc = False
            elif ch == "\\" and in_q == '"':
                esc = True
            elif ch == in_q:
                in_q = None
        elif ch in "\"'":
            in_q = ch
            cur += ch
        elif ch == ",":
            parts.append(cur)
            cur = ""
        else:
            cur += ch
    if cur.strip():
        parts.append(cur)
    return parts


def _scalar(s):
    s = s.strip()
    if s == "" or s in ("null", "~"):
        return None
    if s[0] == '"':
        return json.loads(s)
    if s[0] == "'":
        return s[1:-1].replace("''", "'")
    if s[0] == "[":
        if not s.endswith("]"):
            raise ValueError(f"unterminated inline list: {s}")
        return [_scalar(p) for p in _split_inline(s[1:-1])]
    if s in ("true", "false"):
        return s == "true"
    if re.fullmatch(r"-?\d+", s):
        return int(s)
    return s


_KEY = re.compile(r"^([A-Za-z0-9_\-]+):(?:\s+(.*))?$")


def _block(lines, i, ind):
    if lines[i][1].startswith("-"):
        out = []
        while i < len(lines) and lines[i][0] == ind and lines[i][1].startswith("-"):
            out.append(_scalar(lines[i][1][1:]))
            i += 1
        return out, i
    out = {}
    while i < len(lines) and lines[i][0] == ind:
        m = _KEY.match(lines[i][1])
        if not m:
            raise ValueError(f"cannot parse line: {lines[i][1]!r}")
        key, val = m.group(1), m.group(2)
        i += 1
        if val is None or val.strip() == "":
            if i < len(lines) and (lines[i][0] > ind or
                                   (lines[i][0] == ind and lines[i][1].startswith("-"))):
                out[key], i = _block(lines, i, lines[i][0])
            else:
                out[key] = None
        else:
            out[key] = _scalar(val)
    if i < len(lines) and lines[i][0] > ind:
        raise ValueError(f"unexpected indent: {lines[i][1]!r}")
    return out, i


def parse_yaml(text):
    lines = []
    for raw in text.splitlines():
        t = _strip_comment(raw).rstrip()
        if t.strip():
            lines.append((len(t) - len(t.lstrip(" ")), t.strip()))
    if not lines:
        return {}
    val, _ = _block(lines, 0, lines[0][0])
    return val


# Page metadata lives in a collapsed block at the top of the file, so GitHub shows
# one "Metadata" line instead of rendering YAML frontmatter as a large table.
# The YAML inside is the same map the frontmatter used to hold.
FM_OPEN = "<details><summary>Metadata</summary>\n\n```yaml\n"
FM_CLOSE = "\n```\n\n</details>\n\n"


def wrap_metadata(yaml_text):
    """Render a YAML map as the collapsed metadata block."""
    return FM_OPEN + yaml_text.strip("\n") + FM_CLOSE


def metadata_style(text):
    """'collapsed', 'frontmatter' (legacy, renders as a table on GitHub) or None."""
    if text.startswith(FM_OPEN):
        return "collapsed"
    if text.startswith("---\n"):
        return "frontmatter"
    return None


def metadata_end(text):
    """Index just past the metadata block, or -1."""
    if text.startswith(FM_OPEN):
        end = text.find(FM_CLOSE, len(FM_OPEN) - 1)
        return end + len(FM_CLOSE) if end >= 0 else -1
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        return end + 5 if end >= 0 else -1
    return -1


def split_frontmatter(text):
    """Return (metadata dict, body str). Accepts the collapsed block and, so the
    lint can name the problem, legacy YAML frontmatter. Raises ValueError when
    absent/bad."""
    if text.startswith(FM_OPEN):
        end = text.find(FM_CLOSE, len(FM_OPEN) - 1)
        if end < 0:
            raise ValueError("unterminated metadata block")
        return parse_yaml(text[len(FM_OPEN):end]), text[end + len(FM_CLOSE):]
    if not text.startswith("---\n"):
        raise ValueError("no metadata block")
    end = text.find("\n---\n", 4)
    if end < 0:
        if text.endswith("\n---"):
            end = len(text) - 4
        else:
            raise ValueError("unterminated frontmatter")
    return parse_yaml(text[4:end]), text[end + 5:]


# ------------------------------------------------------------------ loaders  # pii-ok: test fixture id or public repo slug, not a secret
def read_jsonl(path):
    """Return (records, errors). Missing file is an empty list."""
    recs, errs = [], []
    p = Path(path)
    if not p.exists():
        return recs, errs
    for n, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            obj = json.loads(line)
            if not isinstance(obj, dict):
                raise ValueError("not an object")
            recs.append(obj)
        except ValueError as e:
            errs.append((n, str(e)))
    return recs, errs


def load_md_dir(root, sub, pattern):
    """Load markdown files with frontmatter. Returns list of dicts."""
    out = []
    d = Path(root) / sub
    for p in sorted(d.glob(pattern)) if d.exists() else []:
        rel = p.relative_to(root).as_posix()
        text = p.read_text(encoding="utf-8")
        item = {"path": rel, "name": p.name, "text": text, "fm": {}, "body": text, "error": None,
                "style": metadata_style(text)}
        try:
            item["fm"], item["body"] = split_frontmatter(text)
            if not isinstance(item["fm"], dict):
                raise ValueError("frontmatter is not a map")
        except ValueError as e:
            item["error"] = str(e)
        out.append(item)
    return out


RUNLOG_RE = re.compile(r"^- (\d{4}-\d{2}-\d{2}) \| (run|null) \| (.+)$")


def load_repo(root):
    root = Path(root)
    r = {"root": root}
    r["findings"] = load_md_dir(root, "findings", "F-*.md")
    r["experiments"] = load_md_dir(root, "experiments", "X-*.md")
    r["briefs"] = load_md_dir(root, "briefs", "*.md")
    r["sources"], r["sources_errors"] = read_jsonl(root / "sources" / "sources.jsonl")
    r["claims"], r["claims_errors"] = read_jsonl(root / "sources" / "claims.jsonl")
    vp = root / "ontology" / "vocabulary.yml"
    r["vocab_error"] = None
    r["vocab"] = {}
    if vp.exists():
        try:
            r["vocab"] = parse_yaml(vp.read_text(encoding="utf-8")) or {}
        except ValueError as e:
            r["vocab_error"] = str(e)
    rl = root / "log" / "run-log.md"
    r["runlog"] = []
    r["runlog_bad"] = []
    if rl.exists():
        for n, line in enumerate(rl.read_text(encoding="utf-8").splitlines(), 1):
            if line.startswith("- "):
                m = RUNLOG_RE.match(line)
                if m:
                    r["runlog"].append((m.group(1), m.group(2), m.group(3)))
                else:
                    r["runlog_bad"].append(n)
    return r


def fm_list(v):
    return v if isinstance(v, list) else ([] if v in (None, "") else [v])


def level_index(level):
    return LEVELS.index(level) if level in LEVELS else -1


def computed_level(fm):
    """Evidence level derived from recorded evidence fields (spec section 5)."""
    indep = fm.get("independent_sources") or 0
    if fm.get("replicated") is True and indep >= 2 and not fm.get("vendor_only"):
        return "E5"
    if fm.get("vendor_only") is True:
        has = fm.get("controlled") or fm.get("public_harness") or fm.get("disclosed_methodology")
        return "E1" if has else "E0"
    if fm.get("controlled") is True:
        return "E4"
    if fm.get("public_harness") is True:
        return "E3"
    if fm.get("disclosed_methodology") is True:
        return "E2"
    return "E0"


def adopt_allowed(fm):
    lvl = level_index(fm.get("evidence_level"))
    indep = fm.get("independent_sources") or 0
    return lvl >= 4 or (lvl == 3 and indep >= 2)


def norm_ws(s):
    return re.sub(r"\s+", " ", s or "").strip()
