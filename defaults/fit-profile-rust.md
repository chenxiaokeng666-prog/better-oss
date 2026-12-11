<!--
EXAMPLE: this is the Rust example fit profile. Copy it to
~/.claude/better-oss/fit-profile.md (`/better-oss:init` does this) and
rewrite it for yourself: your languages, the kinds of repos you like,
what to avoid, how much time you have, and your platform. issue-scout
and issue-select read it to rank issues the rubric already accepts; it
never changes a verdict. Delete this comment when you are done.

Before using it, rewrite: the repo lists (use repos you know and can
build), the labels (every ecosystem labels beginner work differently;
the ones here are the Rust ecosystem's real ones), the platform line,
and the time budget.
-->

# Fit profile (Rust)

I write rust. Avoid other languages. I like working with mid-size Rust
libraries and tools that keep a maintained beginner label, a
CONTRIBUTING.md, CI, and recent releases, and where maintainers answer
questions: tokio, axum, clap, rust-analyzer, ripgrep, and diesel. I look
for issues labelled E-easy, E-help-wanted, good first issue, help wanted,
or C-bug / bug. Note the labels differ by repo: tokio, axum, clap and
rust-analyzer mark bugs C-bug and easy work E-easy, while ripgrep and
diesel use the plain bug, good first issue and help wanted labels, so a
strategy that only searches one spelling misses most of the ecosystem.
Avoid rust-lang/rust itself: the compiler monorepo is far bigger than a
first contribution, and its E-easy label mostly marks tracking issues.
I want small bug fixes that I can finish in two weeks or less with easy
difficulty, not a new feature. I develop on Linux, so avoid any issue
that is Windows-only or macOS-only; an issue that also reproduces on
Linux is fine. Many repos on my list do not maintain a good first issue
label, or have heavy PR competition, so the cleanest path to a merge is
an isolated fix: a self-contained bug fix, a schema or input validation
tweak, or a test gap, touching one module and needing no design
discussion. A docs gap counts only when the ticket also needs a test or
code change; documentation-only tickets (docs, docstring, README or
typo-only) are excluded.
