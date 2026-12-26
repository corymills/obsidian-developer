# Vault editing and conventions

A vault is a directory of Markdown files and optional `.obsidian` configuration. Use UTF-8 Markdown and vault-relative paths. Obsidian need not be running for filesystem edits. Preserve user content, unknown properties, and attachments; read before writing. Don't modify `.obsidian` or install community plugins without authorization. Avoid moving or renaming notes casually: filesystem edits do not automatically update links. When moves are necessary update and verify affected links.

Frontmatter begins on the first line between `---` delimiters. Use valid YAML, unique flat keys, consistent property types, ISO dates, and quoted wikilinks. Use `[]` for empty lists. Obsidian properties are vault-wide by name; retain consistent types. Keep reasoning and histories in the Markdown body. Disambiguate links with full vault-relative paths. See [Properties](https://obsidian.md/help/properties) and [Bases syntax](https://obsidian.md/help/bases/syntax).

## Layout and identity

New vaults have `Project.md`, `Board.md`, `Requests/`, and `Knowledge/`. Each Jira issue or independent request has a stable `request_id`, e.g. `APP-123` or `LOCAL-1`. Look up existing IDs before creating a request; a Jira key must be reused for follow-ups to that issue. Store each new request under `Requests/<request_id>/`, with `Refinement.md` and a `Tasks/` directory. Board links must include full paths because filenames can repeat. Project knowledge is shared, not duplicated per issue. Each Git worktree is configured separately for a dedicated project vault.

## Task properties

```yaml
---
type: task
title: "Add export button"
status: "Ready to start"
board_column: "Ready to start"
created: 2026-01-20
updated: 2026-01-20
request_id: "APP-123"
request: "[[Requests/APP-123/Refinement]]"
issue_key: "APP-123"
issue_url: "https://example.atlassian.net/browse/APP-123"
dependencies:
  - "[[Requests/APP-123/Tasks/Add export service]]"
resume_column: ""
---
```

Use the exact status and board column values `Ready to start`, `In progress`, `Validation`, `Done`, or `Blocked`. `request` is a single quoted link to the refinement; `dependencies` is a list of task links or `[]`. Keep dependency links after resolution as history and check linked tasks' statuses before starting. Use `resume_column` only for blocked tasks and record the blocker in the body. Omit `issue_key` and `issue_url` for local requests; only include an issue URL when known. Task body sections: Goal, Requirements, Acceptance criteria, Progress and decisions, Changes, Validation, and Commits. Under Validation record actual checks and outcomes, or explain why a check is inapplicable and what equivalent evidence supports completion. Never use placeholders as evidence.

## Refinement and knowledge properties

```yaml
---
type: refinement
title: "Report export request"
status: "Refining"
created: 2026-01-20
updated: 2026-01-20
request_id: "APP-123"
issue_key: "APP-123"
issue_url: "https://example.atlassian.net/browse/APP-123"
---
```

Refinement status is `Refining`, `Refined`, or `Blocked`; it is not a board task. Include task links in the body. Request ID and Jira metadata must match its tasks. `type`, `title`, `status`, `request_id`, `issue_key`, `issue_url`, `board_column`, and `resume_column` are text; `created` and `updated` are dates; `dependencies` is a list. Set `updated` on material edits. Knowledge notes use `type: knowledge`, title, created, and updated. Link related requests, tasks, and knowledge in the body. Preserve additional user properties.

## Board, checks, and migration

Task frontmatter `status` is canonical; Board.md and `board_column` are manually maintained representations. Bases edits do not synchronize them. At resumption compare all three; if only the board or board_column differs, update it to match status and log the correction. If evidence suggests conflicting intentional edits or the intended state is uncertain, preserve both and ask. Never discard user edits silently. Ensure each task has exactly one board entry, matching column, valid request and dependency links, and recorded validation before Done. The read-only checker reports detectable problems; it cannot establish semantic correctness or workflow history.

For existing vaults, keep existing note locations and links, avoid bulk moves, and gradually add the required metadata as requests are resumed. Treat existing refinement notes as request notes and link their tasks. For Jira issue identity use a confirmed issue key; otherwise assign a unique LOCAL ID. Add a `Requests/` directory for new requests. Reconcile the board and report remaining legacy notes the checker flags. Never overwrite or silently reclassify existing notes.
