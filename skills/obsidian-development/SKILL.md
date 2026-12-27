---
name: obsidian-development
description: Use when a user invokes Obsidian Developer to refine, implement, and track development requests using an external Obsidian vault.
---

# Obsidian development workflow

Use this workflow for requests routed through this skill. The vault is the durable project record; code remains the source of truth for implementation. Read `references/vault-conventions.md` before editing notes. Record timestamped activity and status transitions as specified there; use the actual local clock and UTC offset, never guessed times.

## Start every session

Resolve the project root. Use an explicitly supplied vault path first, then the saved project configuration shown by `python3 <plugin-directory>/skills/obsidian-onboard/scripts/configure.py --project <project-root> --show`. An explicit path is a session override, not a configuration change. If neither exists, offer `obsidian-onboard` or ask for the absolute path. Resolve symlinks, use a vault outside the project by default but allow an in-project vault explicitly selected by the user, and verify `Project.md` identifies the project. If it is unavailable or not writable, explain and resolve access before vault-dependent development; never silently use a different location or claim tracking succeeded. Initialize only a new or empty vault with `scripts/init_vault.py`.

For an existing vault without `Board.base`, follow the migration guidance in the vault conventions before relying on the board. Read `Project.md`, `Board.base`, relevant request, task, and knowledge notes before making a plan or editing code. Run `ruby <skill-directory>/scripts/check_vault.rb <absolute-vault-path>` at the start, after major board changes, and before reporting completion. Inspect and resolve findings within scope without overwriting intentional user changes; report unresolved findings. The checker is read-only and cannot prove acceptance or validation succeeded. If Ruby is unavailable, disclose that the checker could not run and manually review the same invariants.

## Identify and refine the request

Look for an existing request using its exact Jira issue key when supplied. For a known issue, reuse its refinement and tasks; do not create a duplicate. Record an issue URL only when provided or verified; do not assume Jira access or invent details. For requests without an issue key assign a unique stable `LOCAL-<number>` identifier after checking existing request IDs. Use `Requests/<request_id>/Refinement.md` and `Requests/<request_id>/Tasks/` for new requests. Preserve existing locations when resuming older work, add missing metadata and links deliberately, and avoid breaking links. See the migration guidance in the vault conventions.

Before substantive investigation create the refinement note and record the request, context, investigation and evidence, root cause where relevant, assumptions, constraints, alternatives and tradeoffs when applicable, chosen approach and rationale, validation plan, open questions, and links to resulting tasks. Do not invent findings or options. Update as understanding changes. Ask essential questions and continue independent work where possible.

Use `obsidian-readiness` when the completeness of the request needs review, and `obsidian-validation` to plan checks when useful. Record significant cross-request decisions using `obsidian-decisions`. Decide whether one task suffices or work should be split into independently actionable tasks. Record decomposition and dependency reasoning. Give each task the required frontmatter and body sections in the vault conventions: goal, detailed requirements, testable acceptance criteria, progress and decisions, changes, validation, and commits. All newly refined tasks begin in Ready to start, including those with unfinished dependencies. Link blocking dependencies and the originating refinement. Do not start until blocking dependencies are Done unless the plan explicitly resolves or revises them.

## Research spikes

During refinement, create a spike only when an unresolved research question prevents meaningful progress on a tangible solution task, and ordinary scoped refinement cannot resolve it. Do not create spikes merely to document routine investigation. Define the question, why it blocks progress, scope and stopping condition, expected evidence and findings, and acceptance criteria. Create the spike as a task with `task_kind: spike`, link it to the request, and link it as a dependency from the affected implementation tasks. If the outcome is too uncertain to define those tasks yet, record the anticipated downstream work in the refinement and create or revise tasks after the spike. Keep the request in Refining until the research has informed the solution and decomposition; the spike may proceed while refinement remains open.

A spike is research-only: inspect code, gather evidence, and analyze causes or options; make no product, code, configuration, or other implementation changes. Record findings, sources, uncertainties, conclusions, and recommendations in the spike and summarize the decision in the refinement. Update linked knowledge when appropriate. If implementation is discovered to be necessary, create or update a separate task instead. Use the same board stages: Validation verifies the research deliverables and evidence, and Done requires that the questions and acceptance criteria are addressed or the outcome and limitations are documented with next steps. Do not mark an unanswered blocking question resolved. Dependencies remain blocked until the spike is Done and its findings support the next step.

## Work the board

Use `Board.base` as the project-wide Obsidian Bases Kanban view. Task frontmatter `status` is the sole current board column; update it for each transition. Never maintain a separate Markdown board or `board_column`. The Base filters notes with `type: task` and groups them by status. Normal transitions are Ready to start → In progress → Validation → Done. Blocked is reachable from any non-Done column; record why and set resume_column to the previous column. Return from Blocked to that column after the blocker is resolved. For a reopened Done task, record why and move it to the appropriate active stage. Record and justify any exceptional or inapplicable step; never silently skip validation.

Move to In progress when task work starts and log substantive work, decisions, and changes as they happen. Move to Validation when implementation or spike research is ready for checks. Record acceptance results and commands, outcomes, failures, and limitations. Mark Done only after acceptance criteria are met and appropriate validation succeeds, or when an inapplicable check is explained and equivalent evidence supports completion. If checks cannot be completed, leave the task in Validation or Blocked with the reason. For every commit actually created, record its hash, exact message, and a short description in the relevant task notes. Commit only when authorized or required by the project workflow. Respect project instructions, existing changes, and user scope.

Record each transition in the task activity log with its actual timestamp, previous and new status, and reason. Update task frontmatter and the activity log together at each transition. The Bases view reflects the frontmatter; review it and follow the migration rules in the conventions for existing vaults. Update the request note and reusable knowledge throughout. Before responding, run the checker again, update progress, and report completed work, current task states, validation, and any remaining blockers or checker findings.

## Knowledge and scope

Maintain concise, reusable `Knowledge/` notes for verified architecture, behavior, decisions, procedures, and features. Link related notes, requests, and tasks where useful; distinguish observations from assumptions and update stale information. Do not put secrets or unnecessary sensitive data in the vault. Use `Project.md` as a navigable index.

Each configured Git worktree uses its own project-specific vault; multiple Jira issues within it are separate requests. Cross-repository shared vaults are not supported by this configuration. This skill only governs requests that invoke it or projects that opt in with instructions; it does not intercept unrelated requests automatically.
