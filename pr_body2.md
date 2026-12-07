Closes #19

## What

Adds an `actionlint` job to CI and documents how to run it locally. `actionlint-py` is installed with pip rather than piping a release download into a shell, and the existing least-privilege permissions and pinned action SHAs are reused. No workflow findings remain, so no workflow fixes were needed.

## Verification

The linter was first checked against a deliberately broken copy of `ci.yml` (`run:` changed to `runn:`):

```
actionlint -no-color -shellcheck= /tmp/broken-ci.yml
broken-ci.yml:34:9: step must run script with "run" section or run action with "uses" section [syntax-check]
```

Then on the real tree:

```
actionlint                 # no output, exit 0
python3 -m pytest -q
123 passed
```

## Checklist

- [x] Linter job added and confirmed to reject a broken workflow
- [x] Current workflows are clean
- [x] CONTRIBUTING.md documents the local command
- [x] No secrets, no `pull_request_target`, no shell download script
