# openclaw-operator-template

A fast-start operator pack for standing up a highly capable OpenClaw assistant on a fresh machine.

This template is built from a real working setup, not just a conceptual demo. It is designed to help you bring up an assistant that has:

- durable long-term memory
- a near-term operating picture
- a canonical live task file
- proactive heartbeat behavior
- weekday morning brief scaffolding
- Gmail and Calendar integration expectations via `gog`
- reusable task-management and executive-assistant skills

## What this is

This is a template and operating system for a personalized OpenClaw assistant.
It is intended to be copied, customized, and installed for a specific human.

## What this is not

This is not a replacement for OpenClaw itself.
It assumes OpenClaw is already installed and that the base channels/model setup can be completed.

## Repo layout

```text
openclaw-operator-template/
├── README.md
├── INSTALL.md
├── cron/
│   └── jobs.template.json
├── scripts/
│   └── apply-template.py
├── skills/
│   ├── daily-task-manager/
│   │   └── SKILL.md
│   ├── daily-task-prep/
│   │   └── SKILL.md
│   └── executive-assistant/
│       └── SKILL.md
└── workspace/
    ├── AGENTS.md
    ├── SOUL.md
    ├── USER.md.template
    ├── IDENTITY.md.template
    ├── MEMORY.md.template
    ├── NOW.md
    ├── OPERATIONS.md
    ├── HEARTBEAT.md
    ├── TOOLS.md
    ├── tasks/
    │   └── current.md
    └── memory/
        ├── .gitkeep
        └── heartbeat-state.json
```

## Design principles

- `MEMORY.md` stores durable truths.
- `NOW.md` stores the near-term operating picture.
- `tasks/current.md` stores live task commitments.
- `memory/YYYY-MM-DD.md` stores daily notes.
- `memory/heartbeat-state.json` stores dedupe and proactive state.
- Heartbeat should stay quiet when there is nothing genuinely worth surfacing.
- Morning brief should be concise, high-signal, and grounded in current file state.

## Recommended integrations

- Gmail via `gog`
- Google Calendar via `gog`
- Telegram or another direct channel for fast interaction
- Email as a practical intake path for files/instructions

## Fastest path

1. Install OpenClaw and confirm the model/channel basics work.
2. Configure `gog` for Gmail + Calendar.
3. Copy the template workspace files into the new assistant workspace.
4. Replace placeholders for the new human, assistant, timezone, email, and channels.
5. Install the included skills.
6. Import or recreate the cron jobs from `cron/jobs.template.json`.
7. Validate heartbeat, morning brief, task flow, and email/calendar access.

See `INSTALL.md` for the full checklist.
