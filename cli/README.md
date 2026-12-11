# better-oss-cli

Installer for the [better-oss](https://github.com/mobeloper/better-oss) Claude
Code plugin: skills and guardrail hooks for making robust, reliable open
source contributions.

```sh
npx better-oss-cli init
```

`init` does three things, and changes nothing else:

1. **Checks** that `python3` (3.9+), `git`, `gh` (logged in) and `claude` are
   available, and says which are missing.
2. **Installs the plugin** with the `claude` CLI
   (`claude plugin install better-oss --marketplace mobeloper/better-oss`).
3. **Copies the example files** you are meant to make your own into
   `~/.claude/better-oss/`: `voice-guide.md`, `fit-profile.md`,
   `search-strategy.md` and `playbook.md`. Existing files are never
   overwritten unless you pass `--force`.

It never edits your Claude Code `settings.json`. If an older, hand-installed
copy of the voice-guard or ship-gate hook is registered there, it warns you,
because the plugin brings its own copies and each guard would run twice.

## Check prerequisites only

```sh
npx better-oss-cli doctor
```

`doctor` runs the same prerequisite checks as `init` and prints which programs
are missing. It exits `0` when everything is present and `1` when something is
missing. It never installs the plugin, copies files or edits settings — useful
for setup instructions and CI images where you only want a diagnosis.

With `--json`, `doctor` prints a single JSON object instead of the text report,
with the same exit codes, so scripts and editors can read it:

```sh
npx better-oss-cli doctor --json
```

```json
{"status": "ok", "checks": [
  {"name": "python3", "status": "pass", "detail": "3.9 or newer"},
  {"name": "git", "status": "pass", "detail": "reads your branch and diff"},
  {"name": "gh", "status": "pass", "detail": "searches and reads GitHub"},
  {"name": "claude", "status": "pass", "detail": "runs the model passes (Sonnet) and hosts the plugin"},
  {"name": "gh login", "status": "pass", "detail": "gh is logged in"}
]}
```

`status` is `"ok"` when every check passes and `"fail"` otherwise; each check
has a `status` of `"pass"` or `"fail"` and a short human-readable `detail`.
Without `--json` the text output is unchanged. Note that `gh login` only
appears when `gh` itself is present; when `gh` is missing there is nothing to
log in with.

## Shell completion

```sh
npx better-oss-cli completion bash   # print bash completion, source it or
                                     # copy it to /etc/bash_completion.d/
npx better-oss-cli completion zsh    # print zsh completion, put it in a
                                     # directory on your $fpath and run compinit
```

Completion covers the `init`, `doctor` and `completion` subcommands, their
options, the `--scope` values (`user`, `project`, `local`) and the shells for
`completion` (`bash`, `zsh`).

## Options

| Option | |
|---|---|
| `--home <dir>` | your better-oss folder (default: `$BETTER_OSS_HOME` or `~/.claude/better-oss`) |
| `--no-plugin` | only copy the example files; skip the plugin install |
| `--force` | overwrite your files with the shipped examples |
| `--dry-run` | show what would happen; change nothing |
| `--scope <scope>` | plugin scope: `user` (default), `project` or `local` |
| `--marketplace <src>` | where to install the plugin from (default `mobeloper/better-oss`; a git URL or local path also works) |
| `--json` | with `doctor`: print the checks as JSON (`{"status", "checks": [{"name", "status", "detail"}]}`) instead of text; exit codes unchanged |
| `completion <bash\|zsh>` | print shell completion output for bash or zsh |

Without npm, run `/plugin install better-oss --marketplace mobeloper/better-oss`
inside Claude Code, then `/better-oss:init` to copy the example files.

Requires Node 18 or newer. No dependencies. 

Apache-2.0. Copyright Eric Michel
