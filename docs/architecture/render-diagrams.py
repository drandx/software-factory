"""software-factory: architecture views of the agentic software factory from
"Building a software factory with Claude Code" (YouTube ctoaIC4LHmI).

Describes the system as demoed in the video (not something we built).
Red dashed = proposed next steps the author mentioned, not built in the demo.
Run: python3 render-diagrams.py   (needs Google Chrome for PNG rendering)
"""
from _canvas import Canvas, ICONS, BLUE, PURPLE, GREEN, SLATE, ORANGE, AMBER, RED, INK, TINT

ICONS.update({
    'branch': 'M6 3v12M18 9a3 3 0 1 0 0-6 3 3 0 0 0 0 6ZM6 21a3 3 0 1 0 0-6 3 3 0 0 0 0 6ZM18 9a9 9 0 0 1-9 9',
    'eye': 'M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12ZM12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6Z',
    'pen': 'M4 20h4L20 8l-4-4L4 16ZM14 6l4 4',
    'code': 'M8 6l-6 6 6 6M16 6l6 6-6 6',
    'terminal': 'M3 4h18v16H3ZM7 9l3 3-3 3M12 15h5',
})

SRC = 'Source: YouTube ctoaIC4LHmI "Building a software factory with Claude Code" • as demoed • drawn 10 Dec 2026'
P = 'software-factory-'


def chip(c, x, y, w, h, text, color, size=19, dash=False, fill='#FFFFFF'):
    c.rect(x, y, w, h, fill, color, r=10, sw=1.5, dash=dash)
    c.txt(x + w / 2, y + h / 2 + size * 0.35, text, size, 600, INK, 'middle')


# ---------------- View 1: C4 containers ----------------
c = Canvas(2400, 1640)
c.txt(50, 66, 'Agentic software factory: containers', 42, 700)
c.txt(50, 108, SRC, 22, fill=SLATE)

c.group(40, 140, 2320, 230, 'People and triggers', 'users', BLUE)
c.card(90, 235, 1050, 115, 'Developer (you)', ['Runs Claude Code sessions in tmux; approves escalated jobs'], 'person', BLUE, size=21)
c.rect(1260, 235, 1050, 115, '#FFFFFF', RED, r=16, sw=2, dash=True)
c.icon(1280, 253, 'globe', RED, TINT[RED])
c.txt(1338, 283, 'Other triggers (proposed)', 25, 700, RED)
c.txt(1282, 327, 'GitHub Issues, Slack, Sentry bug reports start jobs', 21, fill=SLATE)

c.group(40, 410, 2320, 240, 'Interfaces', 'terminal', ORANGE)
c.card(90, 505, 1050, 125, 'Claude Code CLI', ['/factory <feature>  •  /factory next  •  /factory approve <id>'], 'terminal', ORANGE, size=21)
c.card(1260, 505, 1050, 125, 'Factory dashboard', ['local web page: phase per job, needs-human column, details'], 'chart', ORANGE, size=21)

c.group(40, 690, 2320, 560, 'Software factory (inside your repo)', 'gear', SLATE, '.claude/ + factory/ folders')
c.card(80, 790, 560, 220, 'Orchestrator', ['/factory skill', '(.claude/skills/factory)', 'main Claude Code session', 'runs the loop, tracks phases'], 'gear', SLATE, size=20)
c.card(780, 790, 780, 220, 'Sub-agents (.claude/agents)', ['spec writer  •  builder  •  approver', 'reviewers: security, UX, UI design, code', 'each one = a markdown agent file', 'with its own model and prompt'], 'bot', SLATE, size=20)
c.cyl(1700, 790, 620, 140, 'factory/ state (markdown)', 'backlog.md + one folder per job • gitignored', GREEN)
c.cyl(1700, 1060, 620, 140, 'Git repository', 'main + one worktree / branch per job', AMBER)
c.card(80, 1060, 1100, 160, 'Rules baked into the skill', ['max 2 rework rounds  •  clean working tree before a job', 'approver escalates billing and course-access changes'], 'shield', SLATE, size=20)

c.group(40, 1290, 1560, 230, 'Anthropic models (Claude plan, not API billing)', 'cloud', PURPLE)
c.card(80, 1385, 720, 115, 'Claude Opus 5.5', ['orchestrator (high effort), spec, builder, approver'], 'cloud', PURPLE, size=20)
c.card(840, 1385, 720, 115, 'Claude Sonnet 5.5', ['some reviewers; also tried as a fast orchestrator'], 'cloud', PURPLE, size=20)

c.rect(1640, 1290, 720, 230, TINT[RED], RED, r=24, dash=True)
c.icon(1662, 1310, 'clock', RED)
c.txt(1720, 1342, 'Proposed next (not built)', 26, 700, RED)
c.txt(1670, 1400, 'Sentry + CPU/memory watch after deploy', 21, fill=INK)
c.txt(1670, 1436, 'roll back a feature that breaks things', 21, fill=INK)
c.txt(1670, 1472, 'back up factory/ state to cloud storage', 21, fill=INK)

c.edge('M600 350 V503', BLUE, 'commands', 600, 395, w=4)
c.edge('M1100 350 V392 H1785 V503', BLUE, 'watches progress', 1440, 400, w=4)
c.edge('M600 630 V788', ORANGE, 'runs /factory skill', 600, 676, w=4)
c.edge('M640 900 H778', SLATE, 'delegates', 710, 908, w=4)
c.edge('M1560 860 H1698', GREEN, 'writes', 1630, 868, w=4, both=True)
c.edge('M2010 630 V788', GREEN, 'reads files', 2010, 676, w=3, dash=True)
c.edge('M1560 960 H1640 V1130 H1698', AMBER, 'commits, merges', 1640, 1048, w=4)
c.edge('M1300 1010 V1288', PURPLE, 'model calls', 1300, 1265, w=4, both=True)
c.txt(50, 1575, 'Legend: blue = people • orange = interfaces • slate = factory runtime • green = state files • amber = git • purple = models • red dashed = proposed', 22, fill=SLATE)
c.txt(50, 1612, 'Everything is plain files in the repo: one skill, a handful of agent markdown files, a markdown backlog and a small dashboard.', 22, 600)
c.save(P + 'c4', 'Software factory: C4 containers')

# ---------------- View 2: sequence ----------------
parts = [('Developer', 'person', BLUE), ('Orchestrator', 'gear', SLATE), ('Spec writer', 'pen', ORANGE),
         ('Builder', 'code', ORANGE), ('Review panel (x4)', 'shield', ORANGE), ('Approver', 'gate', ORANGE),
         ('factory/ files', 'file', GREEN), ('Git (worktree, main)', 'branch', AMBER)]
s = Canvas(2400, 1440)
s.txt(50, 66, 'Software factory: one feature, end to end', 42, 700)
s.txt(50, 108, SRC, 22, fill=SLATE)
xs = [150 + i * 300 for i in range(len(parts))]
for x, (name, k, col) in zip(xs, parts):
    s.rect(x - 130, 150, 260, 90, '#FFFFFF', col, r=14, sw=2)
    s.icon(x - 22, 160, k, col, TINT[col], size=36)
    s.txt(x, 225, name, 20, 700, anchor='middle')
    s.s.append(f'<path d="M{x} 240 V1250" stroke="#CBD5E1" stroke-width="2" stroke-dasharray="6 6"/>')


def msg(n, a, b, y, text, col=SLATE, dash=False):
    xa, xb = xs[a], xs[b]
    d = 1 if xb > xa else -1
    s.edge(f'M{xa + 6*d} {y} H{xb - 6*d}', col, dash=dash, w=3)
    s.badge(min(xa, xb) + 26, y, n, col)
    s.txt((xa + xb) / 2 + 20, y - 24, text, 19, 600, col, 'middle')


s.rect(1060, 272, 1280, 44, TINT[AMBER], AMBER, r=10, sw=1)
s.txt(1700, 301, 'Precondition: clean working tree • each job gets its own git worktree + branch', 19, 600, INK, 'middle')
msg(1, 0, 1, 360, '/factory "Unpaywall the course pages"', BLUE)
msg(2, 1, 2, 440, 'write the spec', SLATE)
msg(3, 2, 6, 520, 'spec.md with acceptance criteria', GREEN)
msg(4, 1, 3, 600, 'build it from the spec', SLATE)
msg(5, 3, 7, 680, 'commits on the job branch', AMBER)
msg(6, 1, 4, 760, 'review in parallel: security, UX, UI, code', SLATE)
msg(7, 4, 6, 840, 'verdicts: pass or changes needed', GREEN)
msg(8, 1, 3, 920, 'rework with feedback (max 2 rounds, only if needed)', ORANGE, dash=True)
msg(9, 1, 5, 1000, 'merge or escalate?', SLATE)
msg(10, 5, 1, 1080, 'escalate: needs human (or approve)', SLATE, dash=True)
msg(11, 0, 1, 1160, '/factory approve <id>', BLUE)
msg(12, 1, 7, 1240, 'merge job branch into main', AMBER)
s.rect(50, 1290, 2300, 110, TINT[RED], RED, r=14, sw=2, dash=True)
s.txt(80, 1335, 'Proposed (not built): jobs start from GitHub Issues, Slack or Sentry; after deploy the factory watches errors and CPU/memory', 21, 600, RED)
s.txt(80, 1372, 'and can roll a bad feature back. Steps 11 and 12 happen automatically when the approver does not escalate.', 21, 600, RED)
s.save(P + 'sequence', 'Software factory: sequence')

# ---------------- View 3: detailed infographic ----------------
d = Canvas(2800, 1860)
d.txt(50, 66, 'How his software factory works: one feature down the line', 43, 700)
d.txt(50, 108, SRC + ' • red dashed = proposed', 22, fill=SLATE)

# Inputs
d.group(40, 150, 430, 1030, 'You', 'users', BLUE, 'human in the loop')
d.card(70, 250, 370, 200, 'Developer', ['3 Claude Code sessions', 'in tmux, one per job', 'picks orchestrator model'], 'person', BLUE, size=20)
d.card(70, 480, 370, 250, 'Commands', ['/factory <feature>', '/factory next', '/factory approve <id>'], 'terminal', BLUE, 'skill commands', size=20)
d.rect(70, 760, 370, 200, '#FFFFFF', RED, r=16, sw=2, dash=True)
d.icon(90, 778, 'globe', RED, TINT[RED])
d.txt(148, 808, 'Other intake', 25, 700, RED)
d.txt(92, 852, 'GitHub Issues, Slack,', 20, fill=SLATE)
d.txt(92, 883, 'Sentry bugs', 20, fill=SLATE)
d.txt(92, 930, 'proposed, not built', 18, 600, RED)

# Factory
d.group(510, 150, 1620, 1030, 'Your repo: the factory floor', 'gear', SLATE, '.claude/skills/factory  +  .claude/agents/*.md  +  factory/')
d.card(550, 250, 1540, 130, 'Orchestrator: /factory skill in the main Claude Code session', ['Opens the job, calls each station in order, records every phase in factory/ files (Opus 5.5 high effort in the demo)'], 'gear', SLATE, size=20)
d.card(550, 460, 270, 340, 'Spec writer', ['Opus 5.5', 'turns the request', 'into spec.md with', 'acceptance criteria'], 'pen', ORANGE, size=20)
d.card(880, 460, 270, 340, 'Builder', ['Opus in the demo', 'builds the whole', 'feature on its', 'own job branch'], 'code', ORANGE, size=20)
d.rect(1210, 460, 520, 340, TINT[ORANGE], ORANGE, r=16, sw=2)
d.icon(1228, 476, 'shield', ORANGE)
d.txt(1286, 505, 'Review panel', 25, 700)
d.txt(1286, 532, 'parallel • Opus or Sonnet', 18, fill=SLATE)
for (x, y, name, k) in [(1230, 555, 'Security', 'key'), (1480, 555, 'UX', 'eye'), (1230, 675, 'UI design', 'monitor'), (1480, 675, 'Code review', 'code')]:
    d.rect(x, y, 230, 105, '#FFFFFF', ORANGE, r=12, sw=1.5)
    d.icon(x + 14, y + 30, k, ORANGE, TINT[ORANGE], size=44)
    d.txt(x + 70, y + 60, name, 22, 700)
d.card(1790, 460, 300, 340, 'Approver', ['Opus 5.5', 'reads spec, build', 'and all verdicts', 'merge or escalate?'], 'gate', ORANGE, size=20)

# state + git sub-areas
d.rect(550, 920, 720, 230, TINT[GREEN], GREEN, r=18, sw=2)
d.icon(568, 936, 'file', GREEN)
d.txt(626, 968, 'factory/ state: plain markdown', 24, 700)
d.txt(626, 996, 'gitignored, read by agents and the dashboard', 18, fill=SLATE)
for i, t in enumerate(['backlog.md', '<job>/spec.md', 'build notes', 'review verdicts', 'phase + status']):
    chip(d, 570 + (i % 3) * 230, 1020 + (i // 3) * 62, 215, 48, t, GREEN, size=18)
d.rect(1310, 920, 780, 230, TINT[AMBER], AMBER, r=18, sw=2)
d.icon(1328, 936, 'branch', AMBER)
d.txt(1386, 968, 'Git: isolation and merge', 24, 700)
d.txt(1386, 996, 'parallel jobs never share a checkout', 18, fill=SLATE)
chip(d, 1330, 1030, 330, 52, 'worktree: branch factory/<id>', AMBER, size=18)
chip(d, 1760, 1030, 310, 52, 'main', AMBER, size=20)
chip(d, 1700, 1092, 370, 46, 'needs human → /factory approve', RED, size=17, dash=True)

# Right column
d.group(2170, 150, 590, 420, 'Models', 'cloud', PURPLE, 'on the Claude plan, not API tokens')
d.card(2200, 260, 530, 140, 'Claude Opus 5.5', ['orchestrator, spec, builder,', 'approver, some reviewers'], 'cloud', PURPLE, size=20)
d.card(2200, 415, 530, 140, 'Claude Sonnet 5.5', ['some reviewers; fast', 'orchestrator experiment'], 'cloud', PURPLE, size=20)
d.group(2170, 610, 590, 570, 'Dashboard', 'chart', BLUE, 'observability for the whole line')
d.card(2200, 720, 530, 430, 'Factory dashboard', ['local web page', 'one row per job and phase', 'needs-human column', 'review results appear live', 'click a job: spec, build,', 'verdicts, approver reason'], 'chart', BLUE, size=20)

# flows
d.edge('M440 315 H548', BLUE, w=5, num=1, nx=494, ny=315)
for x in (685, 945, 1600, 1940):
    d.edge(f'M{x} 380 V458', SLATE, w=2.5, dash=True)
d.edge('M820 630 H878', BLUE, w=5, num=2, nx=849, ny=630)
d.edge('M1150 630 H1208', BLUE, w=5, num=3, nx=1179, ny=630)
d.edge('M1730 630 H1788', BLUE, w=5, num=5, nx=1759, ny=630)
d.edge('M1350 458 V420 H1080 V458', ORANGE, 'rework, max 2 rounds', 1215, 428, w=4, num=4, nx=1350, ny=420)
d.edge('M685 800 V918', GREEN, 'every station writes its file', 685, 862, w=3, dash=True)
d.edge('M1015 800 V870 H1495 V1028', AMBER, 'commits', 1250, 878, w=4)
d.edge('M1660 1056 H1758', AMBER, w=4)
d.edge('M1940 800 V1028', GREEN, 'auto-merge', 1940, 900, w=5, num=6, nx=1940, ny=960)
d.edge('M2090 315 H2198', PURPLE, w=3, dash=True)
d.txt(2144, 300, 'calls', 17, 600, PURPLE, 'middle')
d.edge('M900 1150 V1205 H2465 V1182', GREEN, 'dashboard reads factory/ files', 1700, 1213, w=3, dash=True)

# bottom panels
d.group(40, 1250, 940, 480, 'One job, step by step', 'queue', SLATE)
steps = ['You run /factory <feature> (or /factory next)', 'Spec writer hands spec.md to the builder',
         'Builder finishes; four reviewers check it at once', 'Changes needed? Back to the builder (max 2 rounds)',
         'All verdicts go to the approver', 'Auto-merge to main, or wait for /factory approve']
cols = [BLUE, BLUE, BLUE, ORANGE, BLUE, GREEN]
for i, t in enumerate(steps):
    d.badge(90, 1360 + i * 58, i + 1, cols[i])
    d.txt(124, 1368 + i * 58, t, 22)
d.group(1020, 1250, 900, 480, 'Guardrails seen in the demo', 'shield', AMBER)
for i, t in enumerate(['Clean working tree before a job can start', 'backlog.md edits no longer block merges (fixed live)',
                       'Approver escalates billing and course-access changes', 'Max 2 rework rounds, then a human decides',
                       'factory/ state is gitignored: back it up yourself', 'Smart model orchestrates, workers can be cheaper']):
    d.txt(1060, 1368 + i * 58, '•  ' + t, 22)
d.rect(1960, 1250, 800, 480, TINT[RED], RED, r=24, dash=True)
d.icon(1982, 1270, 'clock', RED)
d.txt(2040, 1302, 'Proposed next (not built)', 28, 700, RED)
for i, t in enumerate(['GitHub Issues or Slack as job intake', 'Sentry bugs flow straight into jobs',
                       'Watch CPU/memory after deploy', 'Roll back a feature that breaks prod', 'Cloud backup of factory/ state']):
    d.txt(2000, 1368 + i * 58, '•  ' + t, 22)
d.txt(50, 1790, 'Flows: blue = work handoff (numbered) • slate dashed = orchestrator control • orange = rework loop • green dashed = state files', 22, fill=SLATE)
d.txt(50, 1826, 'amber = git commits / merge • purple dashed = model calls • red dashed = proposed • orange cards = sub-agents', 22, fill=SLATE)
d.save(P + 'infographic', 'Software factory: detailed infographic')
