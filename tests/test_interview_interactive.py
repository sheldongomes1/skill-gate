"""The interactive interview: scripted answers stand in for the expert; nothing calls a model."""

from __future__ import annotations

import io
from pathlib import Path

import pytest
import yaml

from skillgate.cases import load_cases, load_golden, verify_splits
from skillgate.cli import main
from skillgate.config import load_config
from skillgate.interview import QUESTIONS, interactive
from skillgate.skill import load_skill
from skillgate.util import SkillGateError
from tests.conftest import SKILL, write_config


def _empty_project(tmp_path: Path) -> Path:
    root = tmp_path / "proj"
    root.mkdir()
    (root / "skill.md").write_text(SKILL, encoding="utf-8")
    (root / "inputs").mkdir()
    (root / "inputs" / "order.md").write_text("Order ORD-1 total $10\n", encoding="utf-8")
    write_config(root)
    return root


class Script:
    """Answers in order; any prompt beyond the script gets '' (the default answer)."""

    def __init__(self, answers: list[str]):
        self.answers = list(answers)
        self.prompts: list[str] = []
        self.said: list[str] = []

    def ask(self, prompt: str) -> str:
        self.prompts.append(prompt)
        return self.answers.pop(0) if self.answers else ""

    def say(self, text: str = "") -> None:
        self.said.append(text)


def _no_more_questions(from_question: int) -> list[str]:
    # A blank answer means "no case for this question".
    return [""] * (len(QUESTIONS) - from_question)


def test_session_writes_cases_draws_splits_and_records_confirmation(tmp_path):
    root = _empty_project(tmp_path)
    cfg = load_config(root / "skillgate.yaml")
    answers = [
        "y",                               # Q1: add a case
        "",                                # id: accept suggestion c-01
        "The invoice lists INV-1042 twice.", ".",   # input text
        "",                                # no input files
        "detect: Flags INV-1042 as a duplicate", "no_flag: Does not flag the credit note", ".",
        "",                                # tags: accept default (edge)
        "",                                # keep? default yes
        "",                                # Q1: no more cases
        "",                                # Q2: none
        "",                                # Q3: none
        "y",                               # Q4: add a case
        "fine-01",                         # id
        "", ".",                           # empty text
        "inputs/order.md",                 # input file
        "The order is approved.", ".",     # expectation (kind other)
        "should_not_flag, credit",         # tags
        "y",                               # keep
        "",                                # Q4: no more
        *_no_more_questions(4),
    ]
    s = Script(answers)
    res = interactive(cfg, load_skill(root / "skill.md", "echo"), by="Dr. Expert", ask=s.ask, say=s.say, seed=5)
    assert res["written"] == ["c-01", "fine-01"]
    cases = {c.id: c for c in load_cases(cfg.paths["cases"], require_ready=True)}
    assert cases["c-01"].input_text == "The invoice lists INV-1042 twice."
    assert [(e.kind, e.text) for e in cases["c-01"].expectations] == [
        ("detect", "Flags INV-1042 as a duplicate"), ("no_flag", "Does not flag the credit note")]
    assert cases["c-01"].tags == ["edge"]
    assert cases["fine-01"].input_files == ["inputs/order.md"] and cases["fine-01"].tags == ["should_not_flag", "credit"]
    for c in cases.values():
        assert c.source == "expert" and c.confirmed_by == "Dr. Expert" and c.confirmed_at
        assert c.split in ("dev", "holdout")
    golden = load_golden(cfg.paths["golden"])
    assert golden["draws"][0]["seed"] == 5 and golden["draws"][0]["pool"] == ["c-01", "fine-01"]
    assert verify_splits(list(cases.values()), golden) == []
    raw = yaml.safe_load((cfg.paths["cases"] / "c-01.yaml").read_text())
    assert raw["notes"] == "interview question: newcomer"
    assert any("Golden set: 2 cases" in line for line in s.said)
    assert any("BLOCKS VERIFIED" in line for line in s.said)
    assert not any("split" in p.lower() and "?" in p for p in s.prompts)  # never asks for a split


def test_quoted_expectation_is_rejected_and_a_rewrite_accepted(tmp_path):
    root = _empty_project(tmp_path)
    cfg = load_config(root / "skillgate.yaml")
    answers = [
        "y", "", "some input", ".", "",
        '"Decision: APPROVE"',                     # rejected: looks like expected text
        "detect: The decision is APPROVE", ".",    # accepted
        "", "",                                    # tags default, keep
        "", *_no_more_questions(1),
    ]
    s = Script(answers)
    interactive(cfg, load_skill(root / "skill.md", "echo"), by="Expert", ask=s.ask, say=s.say, seed=1)
    assert any("looks like expected output text" in line for line in s.said)
    case = load_cases(cfg.paths["cases"])[0]
    assert [e.text for e in case.expectations] == ["The decision is APPROVE"]


def test_declining_the_keep_prompt_discards_the_case(tmp_path):
    root = _empty_project(tmp_path)
    cfg = load_config(root / "skillgate.yaml")
    answers = ["y", "", "input", ".", "", "Says OK", ".", "", "n", "", *_no_more_questions(1)]
    s = Script(answers)
    res = interactive(cfg, load_skill(root / "skill.md", "echo"), by="Expert", ask=s.ask, say=s.say)
    assert res["written"] == [] and not (cfg.paths["cases"]).exists()
    assert any("Discarded" in line for line in s.said) and any("nothing written" in line for line in s.said)


def test_by_is_required(tmp_path):
    root = _empty_project(tmp_path)
    cfg = load_config(root / "skillgate.yaml")
    with pytest.raises(SkillGateError, match="--by"):
        interactive(cfg, load_skill(root / "skill.md", "echo"), by="", ask=lambda p: "", say=lambda t: None)


def test_cli_refuses_to_interview_without_a_terminal(tmp_path, monkeypatch, capsys):
    root = _empty_project(tmp_path)
    monkeypatch.chdir(root)
    monkeypatch.setattr("sys.stdin", io.StringIO(""))
    assert main(["interview", "--by", "Expert"]) == 2
    assert "--import" in capsys.readouterr().err


def test_cli_import_path_still_works(tmp_path, monkeypatch, capsys):
    root = _empty_project(tmp_path)
    (root / "cases.csv").write_text(
        "id,input_text,expectations,tags\nx1,hello,detect: Says hello,edge\nx2,bye,Says bye,plain\n", encoding="utf-8")
    monkeypatch.chdir(root)
    assert main(["interview", "--import", "cases.csv", "--seed", "3"]) == 0
    out = capsys.readouterr().out
    assert "Imported 2 case(s)" in out and "seed 3" in out
