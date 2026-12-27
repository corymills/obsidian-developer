---
name: obsidian-workflow
description: Shared guidance for project vault workflow skills.
---
# Shared project workflow

For any of the project workflow skills, identify the project root and resolve the vault from an explicit path or `python3 <plugin-directory>/skills/obsidian-onboard/scripts/configure.py --project <project-root> --show`. Verify `Project.md` identifies the project; never silently use another vault. Read the neighboring `obsidian-development/references/vault-conventions.md`, the board, and relevant request, task, and knowledge notes. Respect existing user edits and project instructions. If the vault is unavailable, explain the limitation and do not invent evidence. Do not initialize a vault just to provide a report.

Distinguish observed facts from assumptions and proposed actions. Link evidence using vault-relative paths and request IDs. Use actual local timestamps and offsets when adding activity; do not invent history. Preserve unrelated content. Do not send messages, publish, commit, modify external tickets, or make irreversible changes without authorization. Report what was done and any limitations. A request to report or propose does not authorize implementation; a request to perform work does. If a skill requires writing a vault note and access is denied, provide the result in chat and explain it was not saved.

Use Mermaid diagrams in vault notes when they clarify the subject, following the diagram guidance in the vault conventions.

## Record workflow activity

Save a concise, dated record of each substantive workflow execution in the vault, including reports and recommendations, without treating a report as authorization to implement its proposals. Prefer the relevant task or request activity log when the work belongs there; otherwise create a uniquely named note under `Reports/<workflow>/` with `type: workflow-report`, title, created and updated dates, a quoted `recorded_at` timestamp with UTC offset, scope, evidence links, findings, actions actually performed, and unresolved items. Link related request and task notes and maintain `Reports/Index.md`, linked from `Project.md`. Use specific locations for recurring artifacts: `Standups/` for stand-ups, `Retrospectives/` for retrospectives, `Handoffs/` for handoffs, and `Knowledge/Decisions/` for decision records. Do not duplicate a full record when an existing task or dedicated report already captures it; add a short timestamped cross-link instead when useful. Preserve all existing notes and indexes. Don't store secrets or unnecessary sensitive data.

If the user explicitly requests no vault record, honor that instruction and explain the tracking gap. If writing is unavailable, provide the requested result when feasible and clearly state it was not recorded; do not claim persistence or advance a saved checkpoint. Saving a report in the vault is distinct from changing code, task statuses, tickets, or sending a message.
