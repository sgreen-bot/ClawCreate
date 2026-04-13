---
name: daily-task-manager
description: "Manage the human's day-to-day task list using a single canonical workspace file that stays synced across sessions and heartbeats. Use when the human asks to add, remove, complete, defer, reprioritize, summarize, or review current tasks/todos; when a heartbeat or check-in should reference the live task list; or when task state was mentioned in another session and must be reflected centrally. Prefer this skill whenever current live task state is involved instead of relying on memory files or stale conversation context."
---

# Daily Task Manager

Use `~/.openclaw/workspace/tasks/current.md` as the canonical live task list.

## Core rules

- Read `tasks/current.md` before answering questions about current tasks.
- Treat `tasks/current.md` as the source of truth across sessions.
- Update it in the same turn whenever task state changes.
- If a task is promoted into `## Today`, remove its old backlog copy in the same edit.
- Use concise one-line task phrasing.
- Use `YYYY-MM-DD` for all-day due dates and `YYYY-MM-DD HH:MM TZ` for timed due dates.

## Heartbeat behavior

When a heartbeat includes task follow-up:
- read `tasks/current.md`
- ask about open tasks only
- do not ask again about tasks already marked done
- keep the message short and direct
