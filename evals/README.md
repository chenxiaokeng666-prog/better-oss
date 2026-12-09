# Skill evals

`run_evals.py` checks whether each skill still makes the judgment it was tuned for. A case is a **real worked run** from `evals/bases/` with **one deliberate flaw** added, plus the verdict a correct skill must give. Because the flaw is known by construction, the right answer is known too: a flawed claim must be rejected, and the check that should catch the flaw must not pass.

The harness gives the model the skill exactly as shipped (`SKILL.md`, `rubric.md`, `references/evidence-guide.md`, `procedure.md`, `scope.md`) and the frozen inputs. It passes no tools, so the run cannot fetch anything and is repeatable. It calls the `claude` CLI with Sonnet once per case.

## Layout

```text
evals/
  bases/<name>.md                 # one real worked run, sections marked "=== Title ==="
  cases/<skill>/<id>.json         # one deliberate flaw applied to a base
  run_evals.py                    # harness
  README.md                       # this file
```

A base starts with `key: value` metadata lines, then sections whose headers look like `=== Issue ===` / `=== Verdict ===`. Only the section titles and bodies are given to the model; metadata supplies the frozen evaluation date.

A case JSON has four fields:

| Field | Meaning |
|---|---|
| `base` | Name of the base in `evals/bases/` (without `.md`). |
| `describe` | One-line description of the flaw; used by `--list` and reports. |
| `ops` | Ordered edits applied to the base's sections. |
| `expect` | `verdict` (`accept` or `reject`), `must_not_pass`, `must_pass`. |

### Operations (`ops`)

Each op names a section with `in` (or `section`) and applies exactly one of:

- `find` / `with` — replace a literal string; **it must occur exactly once** in that section, otherwise the case is rejected before any model call.
- `regex` / `with` — `re.subn` with `count` (default 1); the pattern must match at least once.
- `append` — add a paragraph to the end of the section.
- `replace_all` — replace the section body wholesale.

### Expectations (`expect`)

- `verdict`: `reject` for a flawed run, `accept` for a clean one.
- `must_not_pass`: check names that must **not** pass for a `reject` case — the check that ought to catch the flaw. Every `reject` case needs at least one.
- `must_pass`: check names that must still pass even in the flawed run, so a fix cannot "succeed" by failing everything.
- An `accept` case cannot list `must_not_pass`.

Check names come from the skill's rubric table (first cell of each row ending in `required` or `preferred`), lowercased. The harness validates every case before running anything.

## Adding a case

1. Pick a base in `evals/bases/` and read it end to end. Do not add private or personal data.
2. Copy one existing case from `evals/cases/<skill>/` and change `base`, `describe`, `ops`, and `expect`.
3. Introduce **one** flaw only: one wrong verdict or one missing signal. If two things are wrong, you cannot tell which check should have caught it.
4. Choose `must_not_pass` names that exist in the skill's rubric (`grep` the rubric table). Add `must_pass` for checks that must stay green.
5. Validate without spending anything: `python3 evals/run_evals.py --dry-run --skill <skill> --only <id>`.
6. List the case with `--list` and read the generated prompt via `--dry-run` output if it looks wrong.
7. Open a PR with the case JSON and a sentence explaining the flaw and the check that should catch it.

## Running

```sh
python3 evals/run_evals.py --dry-run                       # build + validate, no model, free
python3 evals/run_evals.py --list                          # list all cases
python3 evals/run_evals.py                                 # every case
python3 evals/run_evals.py --skill pr-precheck --only drift,untested
python3 evals/run_evals.py --retries 2 --bar 0.9 --out results.json --summary summary.md
```

| Flag | Meaning |
|---|---|
| `--dry-run` | Build and validate all cases; no `claude` calls, no cost. |
| `--skill` | Comma-separated skills to run (default: all). |
| `--only` | Comma-separated case IDs to run (default: all). |
| `--limit` | Run at most N cases (default: 0 = all). |
| `--workers` | Parallel model calls (default 4). |
| `--retries` | Re-runs of a failing case (default 1). |
| `--bar` | Share of cases that must pass (default 1.0). |
| `--timeout` | Per-call timeout in seconds (default 600). |
| `--root` | Another repo folder with `skills/` and `evals/` data. |
| `--out` | Write full results as JSON. |
| `--summary` | Write a Markdown summary (for `$GITHUB_STEP_SUMMARY`). |

Exit code is `0` when the passing share reaches `--bar`, otherwise `1`.

## Reading results

The console prints one line per case and a Markdown table at the end. A case marked **flaky (passed on retry)** failed once and passed on a later attempt; count it as passed for the bar, but treat it as a signal that the skill or the case is not deterministic. Investigate before relying on it. A `FAIL` line includes the reasons: wrong verdict, a check that passed but should not have, or a check that was not graded.

`--out` writes every attempt (verdict, grades, and reasons), which is the artifact to attach when discussing a flaky case.

## Cost and login

The real run invokes the `claude` CLI with Sonnet **once per case per attempt**, so it needs a working, logged-in CLI and consumes credits. Retries multiply that cost. Use `--dry-run`, `--skill`, `--only`, and `--limit` while developing a case; run the full set only when the change is ready. No network or credentials are needed for `--dry-run` or `--list`.
