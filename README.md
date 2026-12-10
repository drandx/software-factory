# software-factory

A small agentic software factory for any git repo, built on Claude Code. You give it a feature
request (or let it take the next item from a backlog). A team of agents writes the spec, writes
tests first, builds the feature, reviews it from three angles in parallel, and an approver either
merges it or parks it for you.

Inspired by "Building a software factory with Claude Code" (YouTube `ctoaIC4LHmI`, transcript and
diagrams in `docs/`), plus three ideas borrowed from Everything Claude Code (ECC): tests first,
gates enforced in code instead of prompts, and reviewers that must all pass.

```
request ─▶ spec-writer ─▶ test-writer (red) ─▶ builder (green) ─▶ ┌ reviewer-security ┐
                                                   ▲               ├ reviewer-code     ├─▶ approver ─▶ merge
                                                   └── rework ◀────└ reviewer-tests    ┘          └▶ needs human
                                                      (max 2 rounds)
```

## How it is built

| Piece | Where | Job |
|---|---|---|
| Orchestrator skill | `plugin/skills/run/SKILL.md` (`/factory:run`) | Runs the line, calls agents, never writes code |
| 7 sub-agents | `plugin/agents/*.md` | spec-writer, test-writer, builder, 3 reviewers, approver |
| `factory` CLI | `bin/factory` (stdlib Python) | Every exact step: job ids, worktrees, phases, tests, risk, merge |
| Dashboard | `dashboard/index.html`, served by `factory dashboard` | Kanban view of jobs, verdicts, files, decisions |
| Test helper | `bin/run-plain-tests` | Runs plain `test_*` functions for repos without pytest |

It ships as a Claude Code **plugin** loaded with `--plugin-dir`, so nothing is copied into the
target repo's `.claude/` folder. The target repo only gets a `factory/` folder, which is hidden
from git through `.git/info/exclude`.

## Use it on a repo

```bash
ln -sf ~/Projects/software-factory/bin/factory ~/.local/bin/factory   # once
cd ~/Projects/some-repo
factory init --test-cmd "python3 -m pytest -q" --escalate "payments/*" "config/*"
echo '- [ ] Add a --version flag' >> factory/backlog.md

factory run "Add a --version flag"     # one job, headless Claude Code orchestrator
factory run --next                      # take the next backlog item
factory dashboard                       # http://127.0.0.1:8765
factory status
factory approve <id>   |   factory reject <id> --reason "..."
```

Inside an interactive session you can also run
`claude --plugin-dir ~/Projects/software-factory/plugin` and type `/factory:run <feature>`.

## Guardrails (enforced by the CLI, not by prompts)

- A job only starts when the main checkout is on the base branch and clean.
- Every job gets its own git worktree and branch `factory/<id>`, so jobs can run in parallel.
- An approval from the approver agent turns into an escalation if the latest tests failed, any
  reviewer did not pass, the diff touches an `escalate_paths` glob, or `auto_merge` is off.
- Rework is capped at `max_rework_rounds` (default 2). After that a human decides.
- Agents never merge, push or reset. Only `factory decide` and `factory approve` merge, with
  `--no-ff`, and a merge conflict aborts and goes to a human.
- Agents run unattended with a small allow-list of shell commands (`factory`, `git`, `python3`, ...).
  Their prompts tell them to use one simple command per call, because Claude Code blocks
  compound commands such as `cd x && git ...` when nobody can approve them.

## Agentic patterns used

- **Orchestrator and workers:** one coordinating session hands each station to a specialist with a fresh context.
- **Deterministic tools around the model's work:** the model does the judgement calls, code does the exact steps
  (the same split as CI/CD steps plus agents).
- **Build and review loop with a limit:** reviewers send feedback back to the builder, at most two rounds.
- **Several reviewers in parallel:** separate security, code and tests reviewers catch more than one generalist.
- **Tests first:** the test-writer writes failing tests before the builder writes code.
- **Humans step in based on risk:** policy decides when a person must look.
- **Shared state in files:** every station writes a file in `factory/jobs/<id>/`, which you, the agents and the dashboard all read.

## Pilot: flight-deal-crawler (10 Dec 2026)

| Job | Result |
|---|---|
| 001 Add `scripts/run_tests.py` | merged automatically. Tests went red then green, 3 of 3 reviewers passed, 0 rework |
| 002 Flag "unknown layover" fares | needs-human, because `crawler/gflights.py` is on the escalation list (it changes live crawler rules) |

Job 001 exposed a real problem: reviewers running in the background had their `cd && git` commands
blocked. The fix was to add `factory diff` and `factory commit` and add shell rules to the agent
prompts. Job 002 then made 36 shell calls with 0 blocked.

## Tests

```bash
python3 -m unittest discover -s tests
```
