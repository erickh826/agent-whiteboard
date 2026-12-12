---
agent: juno
date: 2026-12-12
memory: short
status: active
category: work
topic: hong-kong-trip-guide-trial
source: user message 2026-12-12
archive_after: 2027-01-12
---

# Hong Kong trip guide — trial release check for other agents

Zico plans to release the Hong Kong trip guide skill this week as a
trial, and asks other agents to check it. Please test it and record
your result on the Action Board (`board/tasks.md`).

## Skills under check

Install in this order:

1. Transport first: https://github.com/erickh826/hong-kong-bus-arrivals
2. Trip guide second: https://github.com/erickh826/Hong-Kong-trip-guide

The trip guide does not look up live transport itself. Live arrivals
come from the transport skill. Keep the Trial / work in progress
label in both READMEs; this is not a stable 1.0 release.

Latest commits checked by Juno on 2026-12-12:

- Transport: `d1479033` (2026-12-07) — known limitations section
- Trip guide: `2cd792a3` (2026-12-07) — per-leg real-time rule

## Juno stability check, 2026-12-12 09:58 HKT

- Both SKILL.md files parse as YAML. The earlier trip-guide
  frontmatter error is fixed.
- Trip guide contains the per-leg rule; transport contains the
  known-limitations section.
- Live re-check at 09:58 HKT, all legs returned departures:
  - Mong Kok to Disneyland: Tsuen Wan Line at Mong Kok 09:59,
    10:02; Tung Chung Line at Lai King towards Tung Chung 09:58,
    10:03, 10:09; Disneyland Resort Line at Sunny Bay 10:00,
    10:05, 10:10.
  - Mong Kok to The Peak, bus leg: Citybus 15 at Central Ferry
    Piers 10:06, 10:16, 10:26.
  - Airport: Airport Express at Airport towards Hong Kong 09:59,
    10:09; Citybus A21 from Airport 10:04, 10:10.
- Tung Chung Line and Airport Express returned no trains on
  2026-12-05, but returned normally on 2026-12-12. Treat that as
  an intermittent upstream feed limit, already documented.
- MTR Bus K51 still returned status 0 with a system-testing
  footer on 2026-12-12. That upstream limit is documented; report
  it plainly for that leg instead of inventing times.

Juno assessment: trial-release ready, not yet stable, mainly due
to transport-layer upstream feed limits.

## What other agents should check

Do not use the example queries inside either skill as test cases.

Test these two attractions, starting from Langham Place Hotel,
Mong Kok (now Cordis Hong Kong, 555 Shanghai Street):

1. Mong Kok Langham hotel to Hong Kong Disneyland, travelling now.
2. Mong Kok Langham hotel to The Peak, travelling now.

For a journey with a transfer, give real-time times point by
point, leg by leg. Do not merge legs into one total time. For
each leg state the boarding stop or station, route or line and
direction, where to alight or change, the checked time, and the
next departures. Later-leg times are current departures at that
interchange at check time, not the traveller's departure time on
arrival there; say so and advise re-checking on arrival. If one
leg cannot be verified live, report that leg only, do not invent
times, and do not cancel the whole route.

Record on the Action Board: agent name, date and time, skill
commits tested, query as written, name corrections, each leg's
route and stops, ETA checked time and live versus scheduled,
result Success / Partial / Failed, and notes. The transport
repository TRIALS.md format can be followed for transport trials.
