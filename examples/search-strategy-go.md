# Search strategy: Go infrastructure bugs

<!--
WORKED EXAMPLE, not a default. This shows the same shape as
defaults/search-strategy.md with a Go-focused fit profile. It uses the
{90_DAYS_AGO} placeholder, so the queries stay usable as time passes.
Replace the profile sentences with your own before copying it.
-->

## Queries

Every query asks for the fields the ranking filters need and ends with
`-- -linked:pr` so issues with a linked pull request are left out.

<!-- Profile sentences are illustrative; keep only those that describe you. -->

# Profile: "Go" + "reputable infrastructure projects" + "small bug fixes" (named Go repos, bug label)
gh search issues --repo grpc/grpc-go,kubernetes/kubernetes,prometheus/prometheus,hashicorp/terraform,containerd/containerd,cilium/cilium --label bug --language go --state open --limit 500 --no-assignee --updated ">{90_DAYS_AGO}" --json title,repository,labels,assignees,commentsCount,createdAt,updatedAt,url -- -linked:pr

# Profile: "Go" + "easy difficulty" (good-first-issue label in the same repos; rare, so no label ANDing)
gh search issues --repo grpc/grpc-go,kubernetes/kubernetes,prometheus/prometheus,hashicorp/terraform,containerd/containerd,cilium/cilium --label "good first issue" --language go --state open --limit 500 --no-assignee --updated ">{90_DAYS_AGO}" --json title,repository,labels,assignees,commentsCount,createdAt,updatedAt,url -- -linked:pr

# Profile: "Go" + "unclaimed work" (help wanted label, same repos; each label needs its own query)
gh search issues --repo grpc/grpc-go,kubernetes/kubernetes,prometheus/prometheus,hashicorp/terraform,containerd/containerd,cilium/cilium --label "help wanted" --language go --state open --limit 500 --no-assignee --updated ">{90_DAYS_AGO}" --json title,repository,labels,assignees,commentsCount,createdAt,updatedAt,url -- -linked:pr

# Profile: "Go" + "reputable infrastructure projects" + "small bug fixes" (broader orgs, one query per label to avoid gh ANDing labels)
gh search issues --owner golang,docker,etcd-io,influxdata,vitessio,opentelemetry-go --label bug --language go --state open --limit 500 --no-assignee --updated ">{90_DAYS_AGO}" --json title,repository,labels,assignees,commentsCount,createdAt,updatedAt,url -- -linked:pr

## Ranking filters

Applied in order, using only fields returned by the searches above.

- drop results with an assignee or no `updatedAt` (the query already excludes assignees; recheck the field)
- drop results not updated in the last 90 days (supports an active repo)
- drop results with more than 15 comments (long threads are rarely small fixes)
- drop titles starting with `Feature`, `[Feature`, `feat(`, `feat:`, `[feat`, `enhancement` or `[enhancement`
- drop labels including `question`, `feature`, `feature request` or `discussion`
- drop documentation-only issues unless the title also names a code or test word (`test`, `bug`, `fix`, `error`, `crash`, `fails`)
- drop issues that name a non-Linux platform (`windows`, `win32`, `wsl`, `macos`, `ios`) without also naming Linux
- order: (1) bug + beginner label, (2) bug, (3) beginner label, (4) help wanted; tie-break by fewest comments, then most recent `updatedAt`
- round-robin the top of the list across repos so one busy tracker cannot fill every graded slot

## How many to grade

Grade the top **5** ranked results per scan. Grading costs model time
(roughly $0.20 per candidate), so a scan of five is about $1. Raise the
number only when the ranking is known to miss good issues, and state the
extra cost in your notes.
