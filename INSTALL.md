# INSTALL.md

## Goal

Bring a new OpenClaw assistant online quickly on a fresh machine, with the same core operating model as this template.

## Prerequisites

- OpenClaw installed and working
- model auth working
- at least one direct interaction channel working (webchat, Telegram, etc.)
- `gog` installed and authenticated for the assistant's Google account if Gmail/Calendar are desired

## Recommended install order

### 1. Base OpenClaw install

Confirm:
- `openclaw status`
- model access works
- the gateway is healthy

### 2. Google Workspace access

Configure `gog` for:
- Gmail
- Calendar

Recommended path:
- assistant-specific Google account with least necessary access
- shared calendar access instead of broad access to the human's main mailbox where possible

### 3. Copy workspace files

Copy the contents of `workspace/` into the target assistant workspace.

Template files that require customization:
- `USER.md.template` -> `USER.md`
- `IDENTITY.md.template` -> `IDENTITY.md`
- `MEMORY.md.template` -> `MEMORY.md`

Keep and customize:
- `AGENTS.md`
- `SOUL.md`
- `NOW.md`
- `OPERATIONS.md`
- `HEARTBEAT.md`
- `TOOLS.md`
- `tasks/current.md`
- `memory/heartbeat-state.json`

### 4. Install skills

Copy the included skills into the OpenClaw skills directory or other configured skills path:
- `skills/daily-task-manager`
- `skills/daily-task-prep`
- `skills/executive-assistant`

### 5. Replace placeholders

Replace all obvious placeholders:
- human name
- human preferred address
- assistant name
- assistant persona
- timezone
- assistant email
- primary human email
- organization/business name
- preferred update channels
- any Sheets/Docs/Drive references

### 6. Set up proactive jobs

Import or recreate cron jobs from `cron/jobs.template.json`.

Recommended starting jobs:
- weekday morning brief
- daily OpenClaw update check (notify, do not auto-install by default)

### 7. Validate end to end

A real installation should prove all of these:
- Gmail read works
- Gmail send works if desired
- Calendar visibility works
- `tasks/current.md` is treated as live task truth
- morning brief is concise and useful
- heartbeat stays quiet when nothing changed
- repeated items are suppressed through `memory/heartbeat-state.json`

## Recommended first-day checks

- Send a test email into the assistant inbox
- Verify attachment download into the workspace
- Verify today's calendar can be read
- Add one real task to `tasks/current.md`
- Trigger a heartbeat and ensure it behaves sensibly

## Notes

Do not blindly overwrite an existing mature workspace. Merge carefully when migrating an assistant that already has identity, memory, and task state.
