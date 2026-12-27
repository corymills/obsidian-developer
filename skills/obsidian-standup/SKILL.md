---
name: obsidian-standup
description: Prepare and save a developer stand-up update from the configured Obsidian project vault and Kanban board.
---

# Obsidian stand-up

Resolve the project and vault using the shared `../obsidian-workflow/SKILL.md` conventions. Verify `Project.md` identifies the project. If no vault is configured or access is unavailable, explain what is missing; do not invent an update or initialize a vault. Do not send the update to other people.

## Determine the reporting window

Use the local clock and its UTC offset. Search all `Standups/` notes with `type: standup` and a valid offset-bearing `provided_at` timestamp; find the latest timestamp not in the future. The default window starts immediately after that timestamp and ends at the current time. This captures activity since the previous saved stand-up was provided, regardless of how many days have passed. State both boundaries and timezone. If there is no prior valid stand-up, default to the last 14 calendar days through the present, explicitly state that this is the first recorded update and that earlier activity is outside the window. If records are malformed, future-dated, or ambiguous, disclose them rather than guessing.

Honor an explicitly requested reporting period or timezone for that report. It still becomes the latest provided stand-up by its actual `provided_at` timestamp, not by its historical period end. Compare timestamps as instants; include events strictly after the start and at or before the end to avoid duplicate boundary events. Do not treat the window as time worked.

## Assemble and record the update

Read `Project.md`, `Board.base`, relevant request and task notes, timestamped activity, blockers and dependency notes. Search all task notes, including Done tasks and legacy locations. Use actual evidence and timestamps to determine work completed during the window. Check current status and identify reasonable next work from in-progress, validation, and unblocked ready tasks; distinguish documented plans from inferences. Associate each item with its request ID or Jira key and link the task or request where useful. Include relevant spikes, validation, decisions, and commits if recorded.

Prepare a concise developer stand-up from the agent's perspective with **Completed**, **Next**, and **Blockers**. Include meaningful progress even if a task remains open. State that no blockers are recorded only after reviewing relevant records. Do not claim personal attribution without evidence. Do not treat file modification times or current Done status as proof of when work occurred. Flag undated entries, missing offsets, conflicting records, and inconsistent task statuses. If no dated activity is available, say so and give a clearly labeled current board snapshot. Never assert checks passed without evidence.

Before responding, save the exact substantive update as a unique Markdown note in `Standups/`, creating the folder and a discoverable `Standups/Index.md` linked from `Project.md` if needed. Never overwrite an existing note. Use frontmatter `type: standup`, `title`, `created`, `updated`, `provided_at`, `period_start`, and `period_end`; dates use ISO dates and timestamps are quoted ISO 8601 values with their actual UTC offsets. Set `provided_at` to the actual current time immediately before recording and presenting the update. Include the window, timezone, previous stand-up link when available, task and request links, uncertainty, and the completed/next/blockers text. Append the note link to the index. Existing user content must be preserved.

If writing fails, still provide the update and clearly say it was not saved; do not claim the reporting checkpoint was advanced. The next stand-up must use the latest valid saved `provided_at`, so disclose that unsaved updates may cause repeated coverage. If the update cannot be presented after saving, correct or remove the unprovided checkpoint when possible and disclose the limitation. Never fabricate the time an update was provided.
