---
name: run
description: Run one feature through the software factory (spec, tests first, build, parallel review, approval, merge or human escalation). Use for "/factory:run <feature>" or "/factory:run next".
---

# Software factory orchestrator

You are the **orchestrator**. You never write product code, tests, specs or reviews yourself.
You call sub-agents for the thinking and the `factory` CLI for every exact step (ids, worktrees,
phases, tests, risk, merge). Every `factory` command prints JSON; read it before moving on.

Arguments: `$ARGUMENTS`. If it is `next`, take the first backlog item. Otherwise it is the feature request.

## 0. Open the job
- `next` → run `factory next`. Otherwise → run `factory new "<feature request>"`.
- If it fails (dirty tree, wrong branch, empty backlog): stop and report the exact error. Do not fix the repo yourself.
- Keep `id`, `base_branch`, `worktree`, `job_dir` from the JSON (the base branch may be `master`, not `main`). Pass all three to every sub-agent, plus the original request.

## 1. Spec
`factory phase <id> spec` → launch **spec-writer**. It writes `<job_dir>/spec.md` with numbered acceptance criteria.
If spec-writer says the request is unsafe, ambiguous beyond a reasonable default, or out of scope:
`factory decide <id> escalate --reason "..."` and stop.

## 2. Tests first
`factory phase <id> tests` → launch **test-writer**. It adds tests for the acceptance criteria in the worktree and commits.
Then run `factory test <id> --expect fail`. Expected result: the new tests fail (red).
If they already pass, note that in your report (the behavior may already exist) and continue.

## 3. Build
`factory phase <id> build` → launch **builder**. It implements the spec in the worktree until tests pass and commits.
Then run `factory test <id>`. If tests fail, send the builder back once with the test log path. Then continue to review either way; reviewers will see failures.

## 4. Review (parallel)
`factory phase <id> review`, then `factory risk <id>`.
Launch **all three reviewers in a single message** so they run in parallel: **reviewer-security**, **reviewer-code**, **reviewer-tests**.
Each writes `<job_dir>/review-<name>.md` whose first line is `VERDICT: PASS` or `VERDICT: CHANGES`.
For each, read that first line and record it: `factory verdict <id> <security|code|tests> <pass|changes> --file <path>`.

## 5. Rework loop (max rounds from config, default 2)
If any verdict is `changes`: run `factory phase <id> rework`.
- If it exits with code 2 (limit reached), go straight to step 6; the approver must escalate.
- Otherwise launch **builder** again with the review file paths, run `factory test <id>`, and repeat step 4.

## 6. Approve
`factory phase <id> approve` → launch **approver**. It reads everything and runs exactly one of
`factory decide <id> approve|escalate|reject --reason "..."`.
The CLI enforces policy: approval is converted to escalation if tests fail, any reviewer did not pass,
or the change touches escalation paths. That is expected, not an error.

## 7. Report
Finish with a short report: job id, final phase (merged / needs-human / rejected), rounds, verdicts,
test results, files changed, and if needs-human the exact command: `factory approve <id>`.

Shell: one simple command per Bash call (no `cd`, `&&`, pipes, variables or heredocs); use `factory diff|test|status` and `git -C <path>` for reads.
When launching sub-agents, tell each one its shell rules are in its agent file.

Rules: never run `git merge`, `git push`, `git reset --hard` or edit files under `factory/` except through the CLI.
Never touch the main checkout's working tree. All code changes happen inside the job worktree.
