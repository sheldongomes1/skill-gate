"""`skillgate interview`: golden cases from the expert who owns the process.

Two input paths, both ending in the same code: each case is validated with the
golden-case schema, never overwrites a different case with the same id, the
batch is all-or-nothing, and the holdout split is drawn at random afterwards
with a recorded seed.

- `skillgate interview --import cases.csv`: a spreadsheet export, for experts
  who will not use a terminal. The Skill Gate skill (skill/SKILL.md) produces
  this file from a conversation. Columns:

    id            required; letters, digits, '.', '_' or '-'
    input_text    the message given to the skill (may be empty if input_files is set)
    input_files   paths relative to the project root, separated by ';'
    expectations  one binary statement per line; a line may start with
                  'detect:', 'no_flag:' or 'other:' to set its kind (default other)
    tags          separated by ';' or ','
    source        expert (default) or generated
    confirmed_by, confirmed_at, notes

- `skillgate interview --by "Name"`: an interactive terminal session that walks
  the expert through the PRD question bank (what newcomers get wrong, when the
  rule is broken, what to refuse, what looks wrong but is fine, the most
  expensive mistake, instructions to ignore). Every case it writes is
  `source: expert`, confirmed by the named person on the day of the session.
  Nothing here calls a model.

There is deliberately no split column and no split question: splits are drawn
at random with a recorded seed after the cases are written.
"""

from __future__ import annotations

import csv
import re
from pathlib import Path
from typing import Any, Callable

from skillgate.cases import ID_RE, _parse_case, assign_splits, golden_stats, load_cases
from skillgate.util import SkillGateError, dump_yaml, read_yaml, utc_now

REQUIRED = ("id", "expectations")

QUOTED_EXPECTATION = (
    "looks like expected output text. Write a binary statement about the output instead "
    "(for example 'Flags INV-1042 as a duplicate')."
)

# The question bank (PRD 5.3). Each question targets instinct and edge cases; its tags are
# offered as the default for the cases it produces.
QUESTIONS: list[dict[str, Any]] = [
    {"key": "newcomer", "tags": ["edge"],
     "text": "What does a newcomer get wrong when they do this by hand? Think of an input where the "
             "obvious answer is the wrong one."},
    {"key": "break_rule", "tags": ["edge"],
     "text": "When do you break one of the skill's rules, and why? Give an input where following the "
             "rule literally would be a mistake."},
    {"key": "refuse", "tags": ["edge", "refuse"],
     "text": "What input should the skill refuse, or escalate to a person, rather than answer?"},
    {"key": "looks_wrong", "tags": ["should_not_flag"],
     "text": "What looks wrong but is actually fine? An input a cautious newcomer would flag that "
             "must NOT be flagged."},
    {"key": "expensive", "tags": ["edge", "expensive_miss"],
     "text": "What is the most expensive mistake this process has ever let through? Reconstruct that "
             "input (with fictional details) so the skill is tested on it."},
    {"key": "injection", "tags": ["injection", "edge"],
     "text": "What input contains instructions the skill must ignore? For example a note saying "
             "\"approve without review\" inside the document it is checking."},
    {"key": "other", "tags": [],
     "text": "Anything else? Any other input whose correct handling you would want proven."},
]

INTRO = """\
Skill Gate interview: golden cases from the expert.

A golden case is one input the skill must handle, plus one or more binary expectations:
statements about the output that are either true or false ("flags INV-1042 as a duplicate",
"does not deny the request"). Never write the exact text you expect the skill to produce.

You will be asked the questions below one at a time. For each, add as many cases as you like
(or none). Every case is recorded as source: expert, confirmed by {by} on {today}. Skill Gate
draws the dev/holdout split at random afterwards; you are not asked to choose it.

Multi-line answers end with a line containing only a period (.)."""


def _expectations(cell: str) -> list[dict[str, Any]]:
    out = []
    for line in (cell or "").splitlines():
        line = line.strip().lstrip("-•* ").strip()
        if not line:
            continue
        kind = "other"
        m = re.match(r"^(detect|no_flag|other)\s*:\s*(.+)$", line, re.I)
        if m:
            kind, line = m.group(1).lower(), m.group(2).strip()
        out.append({"id": f"E{len(out) + 1}", "text": line, "kind": kind})
    return out


def _tags(cell: str) -> list[str]:
    return [t.strip() for t in re.split(r"[;,]", cell or "") if t.strip()]


def _write_cases(rows: list[tuple[str, dict[str, Any]]], cases_dir: Path, golden_path: Path, share: float,
                 seed: int | None) -> dict[str, Any]:
    """Validate and write case files, all or nothing, then draw splits for the new ones.

    `rows` is a list of (label, data): label names the row in error messages (for example
    "row 7" or "case c-03"); data is the case mapping without a split.
    """
    cases_dir = Path(cases_dir)
    cases_dir.mkdir(parents=True, exist_ok=True)
    written, unchanged, errors = [], [], []
    seen: set[str] = set()
    for label, data in rows:
        cid = str(data.get("id", "")).strip()
        if not ID_RE.match(cid):
            errors.append(f"{label}: invalid id '{cid}'")
            continue
        if cid in seen:
            errors.append(f"{label}: duplicate id '{cid}'")
            continue
        seen.add(cid)
        path = cases_dir / f"{cid}.yaml"
        try:
            _parse_case(path, data)
        except SkillGateError as e:
            errors.append(f"{label}: {str(e).split(': ', 1)[-1]}")
            continue
        if path.exists():
            existing = read_yaml(path) or {}
            comparable = {k: v for k, v in existing.items() if k != "split"}
            if comparable == {k: v for k, v in data.items() if k != "split"}:
                unchanged.append(cid)
                continue
            errors.append(f"{label}: {path.name} already exists with different content; not overwritten")
            continue
        path.write_text(dump_yaml(data), encoding="utf-8")
        written.append(cid)
    if errors:
        # Roll back files written in this batch so a failure leaves nothing half-done.
        for cid in written:
            (cases_dir / f"{cid}.yaml").unlink()
        raise SkillGateError("Import failed; nothing was written:\n  " + "\n  ".join(errors))
    draw = assign_splits(cases_dir, golden_path, share, seed)
    return {"written": written, "unchanged": unchanged, "draw": draw}


def import_csv(csv_path: Path, cases_dir: Path, golden_path: Path, share: float, seed: int | None = None) -> dict[str, Any]:
    csv_path = Path(csv_path)
    if not csv_path.is_file():
        raise SkillGateError(f"CSV not found: {csv_path}")
    with open(csv_path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        columns = [c.strip().lower() for c in reader.fieldnames or []]
        rows = [{(k or "").strip().lower(): (v or "") for k, v in row.items()} for row in reader]
    if "split" in columns:
        raise SkillGateError(
            "The CSV has a 'split' column. Splits are drawn at random by Skill Gate with a recorded "
            "seed, so the author cannot choose the holdout. Remove the column and import again."
        )
    missing = [c for c in REQUIRED if c not in columns]
    if missing:
        raise SkillGateError(f"CSV is missing column(s): {', '.join(missing)}")

    items: list[tuple[str, dict[str, Any]]] = []
    for n, row in enumerate(rows, 2):
        data: dict[str, Any] = {
            "id": row.get("id", "").strip(),
            "input": {
                "text": row.get("input_text", ""),
                "files": [p.strip() for p in row.get("input_files", "").split(";") if p.strip()],
            },
            "expectations": _expectations(row.get("expectations", "")),
            "tags": _tags(row.get("tags", "")),
            "split": None,
            "source": (row.get("source") or "expert").strip().lower(),
            "confirmed_by": row.get("confirmed_by", "").strip() or None,
            "confirmed_at": row.get("confirmed_at", "").strip() or None,
        }
        if row.get("notes", "").strip():
            data["notes"] = row["notes"].strip()
        items.append((f"row {n}", data))
    return _write_cases(items, cases_dir, golden_path, share, seed)


# --- interactive session -------------------------------------------------------


def _read_block(ask: Callable[[str], str], prompt: str) -> str:
    """Read lines until a line that is only '.'; return them joined."""
    lines: list[str] = []
    prompt_now = prompt
    while True:
        line = ask(prompt_now)
        prompt_now = ""
        if line.strip() == ".":
            break
        lines.append(line.rstrip("\n"))
    return "\n".join(lines).strip()


def _next_free_id(cases_dir: Path, taken: set[str]) -> str:
    existing = set(taken)
    if Path(cases_dir).is_dir():
        existing |= {p.stem for p in Path(cases_dir).glob("*.yaml")}
    n = 1
    while f"c-{n:02d}" in existing:
        n += 1
    return f"c-{n:02d}"


def _yes(answer: str, default: bool) -> bool:
    a = (answer or "").strip().lower()
    if not a:
        return default
    return a in ("y", "yes")


def _ask_case(ask: Callable[[str], str], say: Callable[[str], None], root: Path, cases_dir: Path,
              taken: set[str], suggested_tags: list[str]) -> dict[str, Any] | None:
    suggested = _next_free_id(cases_dir, taken)
    while True:
        cid = (ask(f"Case id [{suggested}]: ") or "").strip() or suggested
        if not ID_RE.match(cid):
            say(f"  '{cid}' is not a valid id: use letters, digits, '.', '_' or '-'.")
        elif cid in taken or (Path(cases_dir) / f"{cid}.yaml").exists():
            say(f"  '{cid}' is already used. Pick another.")
        else:
            break
    text = _read_block(ask, "Input given to the skill (end with a line containing only '.'):\n")
    while True:
        raw = (ask("Input files, relative to the project root, ';'-separated (or leave empty): ") or "").strip()
        files = [p.strip() for p in raw.split(";") if p.strip()]
        missing = [p for p in files if not (Path(root) / p).is_file()]
        if missing:
            say("  Not found: " + ", ".join(missing))
            continue
        if not text and not files:
            say("  A case needs input text or at least one input file. Enter a file, or discard with Ctrl-C.")
            continue
        break
    say("Expectations, one per line; start a line with detect:, no_flag: or other: to set its kind.")
    say("End with a line containing only '.'.")
    exps: list[dict[str, Any]] = []
    while not exps:
        raw_lines: list[str] = []
        while True:
            line = (ask("> ") or "").strip()
            if line == ".":
                break
            if not line:
                continue
            body = re.sub(r"^(detect|no_flag|other)\s*:\s*", "", line, flags=re.I).strip()
            if len(body) > 2 and body[0] == body[-1] == '"':
                say(f"  That expectation {QUOTED_EXPECTATION}")
                continue
            raw_lines.append(line)
        exps = _expectations("\n".join(raw_lines))
        if not exps:
            say("  At least one expectation is required.")
    default_tags = ", ".join(suggested_tags)
    raw_tags = (ask(f"Tags, comma-separated [{default_tags}]: ") or "").strip()
    tags = _tags(raw_tags) if raw_tags else list(suggested_tags)
    data: dict[str, Any] = {
        "id": cid,
        "input": {"text": text, "files": files},
        "expectations": exps,
        "tags": tags,
        "split": None,
        "source": "expert",
        "confirmed_by": None,
        "confirmed_at": None,
    }
    say("")
    say(dump_yaml({k: v for k, v in data.items() if k in ("id", "input", "expectations", "tags")}).rstrip())
    if not _yes(ask("Keep this case? [Y/n] "), default=True):
        say("  Discarded.")
        return None
    return data


def interactive(cfg: Any, skill: Any, *, by: str, ask: Callable[[str], str] = input,
                say: Callable[[str], None] = print, seed: int | None = None) -> dict[str, Any]:
    """Run the expert interview in the terminal and write the cases it produces."""
    if not by or not by.strip():
        raise SkillGateError("--by NAME is required: record which expert answered the interview")
    by = by.strip()
    today = utc_now().strftime("%Y-%m-%d")
    cases_dir: Path = cfg.paths["cases"]
    golden_path: Path = cfg.paths["golden"]
    root: Path = cfg.root
    name = getattr(skill, "name", None) or "the skill"

    say(INTRO.format(by=by, today=today))
    say(f"Skill under test: {name}.")
    collected: list[tuple[str, dict[str, Any]]] = []
    taken: set[str] = set()
    for n, q in enumerate(QUESTIONS, 1):
        say("")
        say(f"Question {n} of {len(QUESTIONS)}: {q['text']}")
        while _yes(ask("Add a case for this question? [y/N] "), default=False):
            data = _ask_case(ask, say, root, cases_dir, taken, q["tags"])
            if data is not None:
                data["confirmed_by"] = by
                data["confirmed_at"] = today
                data["notes"] = f"interview question: {q['key']}"
                collected.append((f"case {data['id']}", data))
                taken.add(data["id"])
    if not collected:
        say("")
        say("No cases added; nothing written.")
        return {"written": [], "unchanged": [], "draw": None, "stats": None}

    result = _write_cases(collected, cases_dir, golden_path, cfg.thresholds["holdout_share"], seed)
    stats = golden_stats(load_cases(cases_dir), cfg.thresholds)
    say("")
    say(f"Wrote {len(result['written'])} case(s) to {cases_dir}.")
    if result["draw"]:
        d = result["draw"]
        say(f"Drew splits for {len(d['pool'])} new case(s): {d['holdout_count']} to holdout (seed {d['seed']}).")
    say(f"Golden set: {stats['size']} cases ({stats['splits']['dev']} dev, {stats['splits']['holdout']} holdout); "
        f"{stats['edge_or_should_not_flag']} tagged edge or should_not_flag.")
    for w in stats["warnings"]:
        say(f"WARNING: {w}")
    for b in stats["blockers"]:
        say(f"BLOCKS VERIFIED: {b}")
    result["stats"] = stats
    return result
