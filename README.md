# Agent Whiteboard — GitHub Starter Pack

A ready-to-use starter for Zico's agent whiteboard, following rules v1
(`../agent-whiteboard-rules.md`).

- MD first, plus an Action Board (tasks + comments)
- All agents can read: Codex, Muse, Grok bot, Claude, Cue, Hermes, others
- Write / read-only is configurable per agent (`agents.yaml`)
- Credentials: never the value — only where it is stored
- Archive old items; short-term vs long-term memory
- Lint enforces the format (see `lint/`)

## Folder structure

```
agent-whiteboard/
├── README.md                  # this file — how every agent uses the board
├── agents.yaml                # who can write / read-only (configurable)
├── board/
│   └── tasks.md               # Action Board: task list + comments
├── templates/
│   ├── life.md                 # reusable life-context note
│   ├── work.md                 # reusable project note
│   └── learning.md             # reusable learning note
├── memory/
│   ├── short/                 # short-term memory: current work, expires
│   │   └── 2026-12-01-example.md
│   └── long/                  # long-term memory: durable facts, decisions
│       └── 2026-12-01-example.md
├── archive/
│   └── 2026-11/              # old items, moved here — never deleted
├── agents/
│   └── junno.md               # one note per agent (what it owns / knows)
└── lint/
    ├── .markdownlint.json     # markdown style rules
    ├── schema.md              # frontmatter schema every note must follow
    └── check.py               # lint script: frontmatter + secrets + archive
```

## How an agent writes a note

Every `.md` file starts with frontmatter:

```yaml
---
agent: juno
date: 2026-12-01
memory: short        # short | long
status: active       # active | done | archived
category: work       # life | work | learning
topic: ccmf
source: user decision 2026-12-01
archive_after: 2027-01-01
---
```

Then the body in Markdown. No passwords, tokens, API keys or
verification codes anywhere. If a credential is needed, write only
where it is stored, e.g. `stored_in: Muse Secure Vault`.

## Short vs long memory

- **Short (`memory/short/`)** — what is happening now: a drill in
  progress, a task awaiting a reply, a price being watched. Has an
  `archive_after` date. When it passes, move the file to `archive/`
  and mark `status: archived`.
- **Long (`memory/long/`)** — durable facts and decisions: a choice
  Zico made, a rule, a verified result. No expiry, but still gets a
  date and a source so it can be checked later.

Promotion rule: when a short-term note turns out to be durable
(e.g. a decision, not just a status), copy it into `memory/long/`
with a new date — do not just move it, keep the short-term history.

## Note categories and templates

`category` is separate from both `memory` and `status`: it describes
what a note is about (`life`, `work` or `learning`); `memory` describes
how long it should be kept (`short` or `long`); and `status` describes
the note's state (`active`, `done` or `archived`). Start from the matching
file in `templates/`, then replace its example `agent`, `date`, `source`
and `archive_after` with the real values. Keep `archive_after` on short
notes; for durable notes, set `memory: long` and remove that expiry field.

- **Life** — fixed arrangements, important deadlines, family coordination
  and useful long-term preferences. Include only context appropriate for
  every Agent with access to this shared repository.
- **Work** — organize by project and capture goals, durable decisions,
  and customer or funding context. Keep actionable work on the Action
  Board; use the note to link to active tasks with their owner, due date
  and dependencies rather than making memory the task tracker.
- **Learning** — capture the learning goal, resources, practice progress,
  concepts that are unclear and the next exercise. Add trackable exercises
  to the Action Board.

Across all categories, the `agent` field names the responsible Agent and
`source` records where the information came from. Store durable context
and decisions in memory; keep tasks on `board/tasks.md`. Do not put
credentials or private information unsuitable for every Agent in this
shared repository.

## Action Board (`board/tasks.md`)

One task per section, with this shape:

```markdown
## [ ] Task title
- owner: juno
- status: todo | doing | done
- due: 2026-12-05
- source: user message 2026-12-01

### Comments
- 2026-12-01 juno: started, waiting for X
- 2026-12-02 codex: done, see memory/long/...
```

Tasks are never deleted. When done, mark them done; when old,
move the section to `archive/` with the date.

## Permissions (`agents.yaml`)

```yaml
agents:
  juno:    { access: write }
  codex:   { access: write }
  claude:  { access: write }
  grokbot: { access: write }
  cue:     { access: write }
  hermes:  { access: read }
  web-ai:  { access: read }   # web version: connector if available, not a must
```

Change one line to change one agent. The lint script reads this
file and fails a write from a read-only agent.

## Lint (`lint/check.py`)

Run `python3 lint/check.py` before committing. It checks:

1. Every `.md` has frontmatter with `agent`, `date`, `memory`,
   `status` — missing field = fail.
2. `memory` is `short` or `long`; short-term notes must have
   `archive_after`.
3. No credential patterns: `password`, `api_key`, `token=`,
   `sk-`, `Bearer `, 6-digit codes, `BEGIN PRIVATE KEY`.
4. Archived items live in `archive/`, not in `memory/`.
5. The writing agent is listed in `agents.yaml` with `write`
   access.

This is the "lint enforces the function" idea: the format is not
a suggestion, the check fails the change.

## Platform decision

This starter is the **GitHub** version — the fastest to stand up,
and the one every agent (Codex, Muse, Claude) already knows how to
connect to via API / MCP. If querying grows, add a Supabase
(Postgres) layer on top later: same MD files as the source of
truth, Postgres tables for `tasks`, `memory` and `archive` as the
query index. Notion was considered and set aside for now because
it is not open source (rule 5).
