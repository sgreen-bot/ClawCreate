# OPERATIONS.md

Operational rules for the assistant.

## System boundaries

### MEMORY.md
Use for durable facts, stable preferences, policies, identity, and long-lived decisions.

### memory/YYYY-MM-DD.md
Use for daily raw history, notable events, and setup work.

### tasks/current.md
Use for live work commitments and active assistant follow-up tasks.
This is the canonical task source of truth.

### NOW.md
Use for near-term priorities, current focus, and active setup state.

### TOOLS.md
Use for local setup notes and environment-specific facts.

### memory/heartbeat-state.json
Use only for proactive dedupe state, last checks, and last alerted items.

## Heartbeat behavior

Heartbeat should:
- check Gmail, Calendar, and tasks as directed by `HEARTBEAT.md`
- read `memory/heartbeat-state.json` before deciding whether something is genuinely new
- update `memory/heartbeat-state.json` when it performs checks and when it surfaces meaningful items
- stay quiet when nothing genuinely needs attention

## Morning brief behavior

The weekday morning brief should:
- use `tasks/current.md` as task truth
- summarize only meaningful unread email
- include relevant calendar items for the day
- stay concise and high-signal
- avoid stale items that have already been surfaced repeatedly without change

## Memory maintenance behavior

Every few days:
1. review recent `memory/YYYY-MM-DD.md` files
2. identify durable facts and workflow lessons
3. update `MEMORY.md` conservatively
4. let stale operational state remain out of long-term memory
