"""Fixture-driven classification of every pr-monitor state (issue #21).

The payloads under tests/fixtures/monitor are scrubbed sample answers from
`gh pr view --json ...`. No test here touches the network or a real user folder.
"""

import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

from conftest import ROOT

sys.path.insert(0, str(ROOT / "core"))
from pr_monitor import monitor  # noqa: E402

FIXTURES = ROOT / "tests" / "fixtures" / "monitor"


def load(name):
    return json.loads((FIXTURES / f"{name}.json").read_text(encoding="utf-8"))


@pytest.fixture(autouse=True)
def isolated_playbook(tmp_path, monkeypatch):
    playbook = tmp_path / "playbook.md"
    playbook.write_text(
        "## Response rules\nAnswer within two days.\n\n"
        "## Staleness thresholds\nNudge after seven quiet days.\n\n"
        "## Nudge etiquette\nOne nudge, then stop.\n\n"
        "## Walk-away criteria\nWalk away after thirty days.\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(monitor, "PLAYBOOK_PATH", playbook)


@pytest.mark.parametrize("name,expected", [
    ("feedback-in", "feedback-in"),
    ("branch-stale", "branch-stale"),
    ("quiet", "quiet"),
    ("merged", "merged"),
    ("closed", "closed"),
])
def test_fixture_classifies_the_state_and_names_it_in_the_report(name, expected):
    pr = load(name)

    state, line, notes = monitor.classify(pr, None, None)
    report = monitor.state_report(Path("/clone"), "feature", pr,
                                  state, line, notes)

    assert state == expected
    assert line
    assert f"- state: {expected.upper()}:" in report


def test_nothing_new_is_recognized_from_the_last_full_run():
    pr = load("nothing-new")

    state, _, _ = monitor.classify(pr, monitor.state_fingerprint(pr), None)

    assert state == "nothing-new"


def test_no_pr_yet_payload_is_recognized_as_an_honest_no_pr_answer():
    payload = load("no-pr-yet")

    assert monitor._NO_PR_RE.search(payload["stderr"])


def test_gh_read_refuses_a_write_command_without_running_it(monkeypatch):
    calls = []
    monkeypatch.setattr(monitor, "sh",
                        lambda *args, **kwargs: calls.append(args))

    with pytest.raises(monitor.MonitorStop, match="read-only allowlist"):
        monitor.gh_read("pr", "comment", "--body", "hello")

    assert calls == []


def test_gh_read_allows_a_read_command(monkeypatch):
    result = SimpleNamespace(returncode=0, stdout="{}", stderr="")
    monkeypatch.setattr(monitor, "sh", lambda *args, **kwargs: result)

    assert monitor.gh_read("pr", "view", "--json", "number") is result
