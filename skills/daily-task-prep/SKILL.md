---
name: daily-task-prep
description: "Prepare the human's task list for the day using `~/.openclaw/workspace/tasks/current.md` plus visible calendars. Use when a cron or direct request asks to prepare today's tasks before the human starts work; when recurring weekday tasks, due-today backlog items, and human-owned meetings/calls should be added to `## Today`; or when the task list needs a safe early-morning refresh without overwriting manual priorities."
---

# Daily Task Prep

Use `~/.openclaw/workspace/tasks/current.md` as the canonical live task file.

## Goal

Quietly prepare today's `## Today` section before the human starts work.

## Core rules

- Preserve existing manually added open tasks in `## Today` unless they are obviously stale.
- On weekdays, treat `## Every weekday` as the recurring seed list.
- Promote items due today from `## Backlog with due date` into `## Today`, and remove the backlog copy in the same edit.
- Add human-owned meetings and calls for today to `## Today`.
- Do not duplicate tasks that already exist with equivalent wording.
- Update the file's `Last updated` timestamp.
- Stay silent unless something needs human attention.
