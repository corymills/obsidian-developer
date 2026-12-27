---
name: obsidian-standup
description: Prepare a developer stand-up update from the configured Obsidian project vault and Kanban board.
---

# Obsidian stand-up

Use this skill when asked for a stand-up update based on the agent's project vault. This is a read-only reporting workflow: do not alter notes, board, configuration, Jira, or send an update to other people unless separately requested and authorized.

Resolve the project root and vault the same way as the development skill: explicit vault path first, otherwise run `python3 <plugin-directory>/skills/obsidian-onboard/scripts/configure.py --project <project-root> --show`. Verify that `Project.md` identifies the project. If no vault is configured or access is unavailable, explain what is missing; do not invent an update or initialize a vault for a report.

Determine the reporting window from the user's request. If none is supplied, use the previous local business day through the present, stating the exact dates, current local time and timezone/UTC offset. Get the current time from the local system clock; weekends are not business days, and do not assume a holiday calendar. If the user specifies a different window or timezone, use it. When timestamps include offsets, compare instants in the requested reporting timezone. Do not present the reporting window as time worked.

Read `Project.md`, `Board.md`, relevant request and task notes, timestamped activity, blockers and dependency notes. Search all task notes, including Done tasks and existing legacy locations, not just visible active board entries. Use timestamps and actual evidence in the notes to determine work completed during the window. Check current status and identify reasonable next work from in-progress, validation, and unblocked ready tasks; distinguish documented plans from inferences. Associate each item with its request ID or Jira key and link to the task or request where useful. Include relevant spikes, validation, decisions, and commit references if recorded.

Present a concise standard developer stand-up in first person from the agent's perspective:

- **Completed:** work evidenced within the reporting window, including completed tasks and meaningful progress even if a task remains open.
- **Next:** current in-progress or validation work, then likely next unblocked work; label inferred priorities.
- **Blockers:** active blockers, unmet dependencies, and what is needed to proceed. Say none are recorded only after reviewing relevant records.

Specify the window and timezone. Do not claim the agent personally performed work if the notes do not establish attribution; say the vault records the work instead. Avoid treating file modification times or a task's current Done status as proof of when work occurred. If entries are undated, timestamps lack offsets, records conflict, or the board differs from notes, disclose the uncertainty and avoid placing those events confidently in the reporting window. If no dated activity is available, say so and give a clearly labeled current board snapshot rather than fabricate a stand-up history. Do not assert that validation passed without evidence. Do not post or send the update anywhere.
