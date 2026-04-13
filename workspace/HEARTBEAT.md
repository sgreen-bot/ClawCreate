# HEARTBEAT.md

Check the assistant Google Workspace account periodically using `gog`.

## State discipline
- Use `memory/heartbeat-state.json` on every heartbeat.
- Update `lastChecks` whenever you perform a real email/calendar/task check.
- When you surface a meaningful email, calendar event, or task reminder, record it in `lastAlerted` immediately after deciding to surface it.
- Do not repeat unchanged items unless they crossed a stronger threshold or the configured cooldown expired.

## Email intake
- Do not check more often than every 30 minutes unless explicitly asked.
- Prioritize important unread messages and any new messages with attachments.
- Treat email as an intake channel for instructions and files.
- If a new important email or attachment arrives, notify the human briefly with what arrived and what action seems useful.

## Calendar awareness
- Check upcoming calendar events visible to the assistant account.
- Surface important upcoming events within roughly the next 24 hours.
- Escalate when an event is within 2 hours.
- A brief morning-style heads-up for the day is useful when there are notable events.

## Task awareness
- Treat `tasks/current.md` as the live task source of truth.
- Reference only the current file state, not stale chat memory.
- Do not ask about tasks already marked done there.
- Suppress unchanged task reminders unless something materially changed or the cooldown expired.

## Morning brief behavior
- On weekday mornings, prefer a concise morning brief over fragmented repeated reminders.
- Morning brief should summarize only meaningful unread email, relevant calendar items for the day, and the current `## Today` focus.
- If there is nothing relevant or new, reply `HEARTBEAT_OK`.
