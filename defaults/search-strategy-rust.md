<!--
EXAMPLE: this is the Rust example search strategy. Copy it to
~/.claude/better-oss/search-strategy.md (`/better-oss:init` does this)
and rewrite the queries for yourself. issue-scout runs exactly the
queries and filters below, nothing else.

Before using it, rewrite: the repo and org lists (use repos you know
and can build), the labels (every ecosystem labels beginner work
differently; the ones here are the Rust ecosystem's real ones), the
platform filter, and how many results to grade.

How to edit it:
1. Queries: each is a real `gh search issues` command. Trace each one to
   a sentence of your fit-profile-rust.md; if you cannot say which
   sentence produced a query, it is probably not yours. Prefer generous
   --limit values and let the ranking filters do the narrowing.
2. Ranking filters: conditions and orderings over the fields the search
   already returned (labels, assignees, comment count, dates, repo). If
   a filter would need opening the issue page, it belongs in rubric.md.
   Keep at least one ordering or a tie-break, so the graded list is
   traceable to you.
3. Dates: write `{90_DAYS_AGO}` where a query needs a "recently updated"
   cutoff. The scout replaces it with today's date minus 90 days
   (YYYY-MM-DD) before running, so the strategy never goes stale.

Rust labelling, so the queries do not miss the ecosystem: tokio, axum,
clap and rust-analyzer mark bugs `C-bug` and easy work `E-easy` /
`E-help-wanted`; ripgrep and diesel use the plain `bug`, `good first
issue` and `help wanted` labels. `good first issue` is rare here, so no
query relies on it alone. rust-lang/rust is left out on purpose: it is a
compiler monorepo, and its `E-easy` label mostly marks tracking issues.
-->

# Search strategy (Rust): where your scout looks, and why

## Queries

Every query asks for the same JSON fields (the ranking filters need them)
and ends with `-- -linked:pr` so issues that already have a linked pull
request are left out.

# Profile: "rust" + "mid-size Rust libraries and tools" + "small bug fixes" (named repos, C-bug label)
gh search issues --repo tokio-rs/tokio,tokio-rs/axum,clap-rs/clap,rust-lang/rust-analyzer --label C-bug --language rust --state open --limit 500 --no-assignee --updated ">{90_DAYS_AGO}" --json title,repository,labels,assignees,commentsCount,createdAt,updatedAt,url -- -linked:pr

# Profile: "rust" + "easy difficulty" (rust-analyzer marks easy work E-easy; rare elsewhere, so this query is scoped to one repo)
gh search issues --repo rust-lang/rust-analyzer --label E-easy --language rust --state open --limit 500 --no-assignee --updated ">{90_DAYS_AGO}" --json title,repository,labels,assignees,commentsCount,createdAt,updatedAt,url -- -linked:pr

# Profile: "rust" + "easy difficulty" (good-first-issue labelled issues in the named repos; rare in this ecosystem but the best signal)
gh search issues --repo tokio-rs/tokio,tokio-rs/axum,clap-rs/clap,rust-lang/rust-analyzer,BurntSushi/ripgrep,diesel-rs/diesel --label "good first issue" --language rust --state open --limit 500 --no-assignee --updated ">{90_DAYS_AGO}" --json title,repository,labels,assignees,commentsCount,createdAt,updatedAt,url -- -linked:pr

# Profile: "rust" + "unclaimed work" (help wanted label, same repos; gh ANDs repeated labels, so each label needs its own query)
gh search issues --repo tokio-rs/tokio,tokio-rs/axum,clap-rs/clap,rust-lang/rust-analyzer,BurntSushi/ripgrep,diesel-rs/diesel --label "help wanted" --language rust --state open --limit 500 --no-assignee --updated ">{90_DAYS_AGO}" --json title,repository,labels,assignees,commentsCount,createdAt,updatedAt,url -- -linked:pr

# Profile: "rust" + "easy difficulty" (tokio-style repos mark wanted help E-help-wanted instead of help wanted)
gh search issues --repo tokio-rs/tokio,tokio-rs/axum,clap-rs/clap,rust-lang/rust-analyzer --label E-help-wanted --language rust --state open --limit 500 --no-assignee --updated ">{90_DAYS_AGO}" --json title,repository,labels,assignees,commentsCount,createdAt,updatedAt,url -- -linked:pr

# Profile: "rust" + "mid-size Rust libraries and tools" + "small bug fixes" (broader orgs, C-bug label)
gh search issues --owner tokio-rs,clap-rs --label C-bug --language rust --state open --limit 500 --no-assignee --updated ">{90_DAYS_AGO}" --json title,repository,labels,assignees,commentsCount,createdAt,updatedAt,url -- -linked:pr

# Profile: "rust" + "small bug fixes" (ripgrep and diesel use the plain bug label, not C-bug)
gh search issues --repo BurntSushi/ripgrep,diesel-rs/diesel --label bug --language rust --state open --limit 500 --no-assignee --updated ">{90_DAYS_AGO}" --json title,repository,labels,assignees,commentsCount,createdAt,updatedAt,url -- -linked:pr

## Ranking filters

Applied in the order written, using only the fields the searches returned.

- drop any result with an assignee (the queries already pass `--no-assignee`; recheck the field)
- drop any result not updated in the last 90 days (supports "an active repo project")
- drop any result with more than 15 comments (long threads are rarely "small" or "easy")
- drop any result that is a tracking issue (its labels include `C-tracking-issue`, or its title starts with `Tracking issue` or `Tracking Issue`; profile: "not a new feature" and "small bug fixes")
- drop any result whose title starts with `Feature` or `[Feature`, or case-insensitively with `feat(`, `feat:`, `[feat`, `enhancement` or `[enhancement` (profile: "not a new feature")
- drop any result whose labels include `question`, `feature`, `feature request` or `discussion`
- drop any result whose labels include `documentation`, `docs` or any label containing `doc`, unless its title also contains a code or test word (`test`, `bug`, `fix`, `error`, `crash`, `fails`)
- drop any result whose title or labels name a non-Linux platform without also naming Linux (`windows`, `win32`, `wsl`, `macos`, `osx`, `android`, `ios`; profile: "avoid any issue that is Windows-only or macOS-only")
- order what remains, in this priority: (1) a bug label (`C-bug` or `bug`) together with a beginner label (`E-easy`, `E-help-wanted`, `good first issue`, `help wanted`); (2) a bug label alone; (3) a beginner label without a bug label; (4) a help label alone; within the same tier, fewest comments first, then most recently updated
- tie-break: if still tied, prefer the repo with the most total results across all queries (a busy repo is more likely to answer questions)
- spread the top of the list across repos: take each repo's best-ranked issue first, then its second, and so on (round-robin), so one busy repo cannot fill every graded slot

## How many to grade

Grade the top **5** ranked results per scan. Grading costs model time
(roughly $0.20 per candidate), so a scan of five is about $1 and you can
iterate the strategy several times cheaply. You need one good issue, not
ten. If you raise this number, say why in a sentence and name the cost
you are accepting.
