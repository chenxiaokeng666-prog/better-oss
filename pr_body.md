Closes #17

## What

Adds the missing `evals/README.md` that `evals/run_evals.py` already links to. It documents what a case is, the base/case layout, all four operations (including the "find must match exactly once" rule), the `expect` block and rubric-derived check names, a step-by-step recipe for adding a case, every CLI flag with its default, how to read a report (including flaky cases), and the cost/login notes.

## Verification

```
/usr/bin/python3 -m pytest tests/test_docs.py -q
6 passed
/usr/bin/python3 evals/run_evals.py --dry-run
evals: 18 case(s) valid (dry run, no model calls)
```

No model calls were made; this is documentation only. All links in the new Markdown file are repository-relative or external and the docs link test passes.

## Checklist

- [x] Closes #17
- [x] A newcomer can add a case from the README alone
- [x] Docs link check passes
