---
name: obsidian-development
description: Use when a user invokes Obsidian Developer to refine, implement, and track development requests using an external Obsidian vault.
---

# Obsidian development workflow

Use this workflow for development requests routed through this skill. The vault is the durable project record; the working project remains the source of truth for code.

Read `references/vault-conventions.md` in this skill before creating or editing vault notes. Follow its frontmatter schema, linking conventions, and reconciliation rules.

## Locate the vault

Use an explicitly supplied vault path first, then the project configuration shown by `python3 <plugin-directory>/skills/obsidian-onboard/scripts/configure.py --project <project-root> --show`. If none is available, offer the `obsidian-onboard` skill or ask for an absolute path outside the project. Treat an explicit path as a session override; do not silently change saved configuration. Do not silently choose a location. Resolve symlinks and ensure the vault is neither the project directory nor inside it. Check that it is the intended project vault using `Project.md`; do not overwrite another project's vault. If missing, initialize it with `python3 <skill-directory>/scripts/init_vault.py --project <project-root> --vault <absolute-vault-path>`. If the vault is not writable under the current sandbox, explain the restriction and request the required writable-root configuration or approved access; do not claim initialization succeeded. Do not put the vault in the repository as a workaround.

Read `Project.md`, `Board.md`, relevant refinement, task, and knowledge notes before beginning. Adapt the layout as needed, preserving discoverability and existing user content. Use unique, descriptive filenames and Obsidian wikilinks; link to exact paths when names could be ambiguous.

## Refine every request

Create a dated, uniquely named note under `Refinements/` with the refinement frontmatter from the vault conventions before substantive investigation. Record the request, context, investigation and evidence, root cause where relevant, assumptions, constraints, alternatives and tradeoffs when applicable, chosen approach and rationale, validation plan, and open questions. Do not invent alternatives or findings. Update the note as understanding changes. Ask only essential questions and continue independent work where possible.

Decide whether one task suffices or the work should be split into independently actionable tasks. Record the decomposition and dependency reasoning. Create task notes under `Tasks/` with the task frontmatter from the vault conventions, plus goal, detailed requirements, testable acceptance criteria, links to the refinement and blocking task dependencies, status, board column, progress and decisions, changes, validation, and commits. All newly refined tasks begin in Ready to start, including those with unfinished dependencies; identify those dependencies explicitly. Do not start a dependent task until its blockers are done unless the dependency is resolved or the plan is revised.

## Work and board

Maintain `Board.md` as a Markdown Obsidian Kanban board. Each task appears exactly once as `- [ ] [[Tasks/task-name|Task title]]` under Ready to start, In progress, Validation, Done, or Blocked. Keep each task's `status` and `board_column` frontmatter synchronized with its board column. For a blocked task record the reason, dependencies, and intended resume column in its note; put it in Blocked until it can resume. Reconcile the board and notes when resuming or after interruptions. Update the board and task note together at each transition.

Move a task to In progress when work starts; log substantive completed work, decisions and changes as they happen. Move it to Validation when implementation is ready for checks. Record commands and results, including failures and limitations. Move to Done only when acceptance criteria are met and appropriate validation succeeds; otherwise document the remaining work or block. Do not claim checks passed if they were not run. For every commit actually created, record its hash, exact message, and a short description in the relevant task notes. Do not create commits unless authorized or required by the project workflow. Respect project instructions, existing changes, and user scope.

## Knowledge

Maintain concise, reusable notes with the knowledge frontmatter described in the vault conventions under `Knowledge/` for verified architecture, behavior, decisions, procedures, and new or changed features. Link related notes and relevant tasks in both directions where useful. Distinguish observations from assumptions; update stale knowledge when behavior changes. Avoid copying secrets, credentials, or unnecessary sensitive data into the vault. Keep notes navigable for people and other agents; use `Project.md` as an index and extend it as the vault grows.

Report completion, verification, and any blockers or access limitations to the user. This skill is invoked per request; it does not intercept unrelated requests automatically.
