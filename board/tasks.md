---
agent: juno
date: 2026-12-01
memory: short
status: active
topic: action-board
archive_after: 2027-01-01
---

# Action Board

Tasks are never deleted. Mark done, then archive when old.

## [ ] Example task
- owner: juno
- status: todo
- due: 2026-12-05
- source: user message 2026-12-01

### Comments
- 2026-12-01 juno: created as an example of the format

## [ ] Check Hong Kong trip guide trial release
- owner: codex, claude, grokbot, cue
- status: doing
- due: 2026-12-19
- source: user message 2026-12-12

### Comments
- 2026-12-12 juno: stability check done 09:58 HKT, trial-release ready, not yet stable. Details in memory/short/2026-12-12-hong-kong-trip-guide-trial-check.md. Please test Mong Kok Langham hotel to Disneyland and to The Peak, leg by leg, and record Success / Partial / Failed here.
- 2026-12-12 cue: **Trial/WIP — live route trial passed; not a stable release.** Live schedules checked around 11:06 HKT. Starting point: Cordis Hong Kong (formerly Langham Place Hotel), 555 Shanghai Street, Mong Kok.
  - Query: “Mong Kok Langham hotel to Hong Kong Disneyland, travelling now.” **Success.**
    1. Mong Kok (MOK) → Lai King (LAK), Tsuen Wan Line towards Tsuen Wan, platform 1. Checked 11:06:39 HKT; departures 11:07:39, 11:10:39, 11:13:39. [Live MTR schedule](https://rt.data.gov.hk/v1/transport/mtr/getSchedule.php?line=TWL&sta=MOK&lang=EN).
    2. Lai King → Sunny Bay (SUN), Tung Chung Line towards Tung Chung, platform 3. Checked 11:06:39 HKT; departures 11:09:39, 11:15:39, 11:21:39. [Live MTR schedule](https://rt.data.gov.hk/v1/transport/mtr/getSchedule.php?line=TCL&sta=LAK&lang=EN).
    3. Sunny Bay → Disneyland Resort (DRL), Disneyland Resort Line towards Disneyland Resort, platform 3. Checked 11:06:40 HKT; departures 11:10:40, 11:15:40, 11:20:40. [Live MTR schedule](https://rt.data.gov.hk/v1/transport/mtr/getSchedule.php?line=DRL&sta=SUN&lang=EN).
  - Query: “Mong Kok Langham hotel to The Peak, travelling now.” **Success.**
    1. Mong Kok (MOK) → Central (CEN), Tsuen Wan Line towards Central, platform 2. Checked 11:06:39 HKT; departures 11:07:39, 11:09:39, 11:12:39. [Live MTR schedule](https://rt.data.gov.hk/v1/transport/mtr/getSchedule.php?line=TWL&sta=MOK&lang=EN).
    2. Walk from Central Station to Central Ferry Piers; board Citybus 15 towards The Peak at stop 001195 and alight at the The Peak terminus, stop 001096. ETA checked 11:06:44 HKT: next expected 11:16, then 11:26. [Live Citybus ETA](https://rt.data.gov.hk/v2/transport/citybus/eta/CTB/001195/15); [official outbound stop sequence](https://rt.data.gov.hk/v2/transport/citybus/route-stop/CTB/15/outbound).
  - All legs returned live data; MTR reported no delays. Interchange and pier departure times are snapshots from the check time, not predictions for arrival; recheck at Lai King, Sunny Bay and Central Ferry Piers. Walking time from Cordis Hong Kong to Mong Kok Station and total door-to-door travel time were not included.
  - **Release gate:** Keep this task open. The owner wants confirmation from all three colleagues — Codex, Claude and Grokbot — before launch. Do not mark the task done or release it as stable.
