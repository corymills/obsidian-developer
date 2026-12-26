# Vault editing and properties

An Obsidian vault is a directory of Markdown files and optional Obsidian configuration. Open the designated directory as a vault in Obsidian. Work within that directory, using normal UTF-8 Markdown and relative vault paths. Obsidian need not be running to edit notes. Do not change `.obsidian` settings or install community plugins without user authorization. Preserve existing notes, unknown frontmatter, attachments, formatting, and user edits; read before writing. Avoid renaming or moving notes casually: Obsidian can update links when it performs a rename, but filesystem edits do not guarantee that. If a move is needed, update affected links and check them.

Start frontmatter at the very beginning of a Markdown file, between `---` lines. Use valid YAML, unique keys, consistent names and types, and flat properties. Obsidian property types are vault-wide by name: do not assign a different type to the same property in different notes. Quote wikilinks in YAML, including each list item; use vault-relative paths to disambiguate. Use ISO dates (`YYYY-MM-DD`) for date properties. Keep long reasoning and histories in the Markdown body, not properties. Use `[]` for an empty link list. Do not invent nested properties or rely on arbitrary Markdown formatting in property values. Use links in prose as `[[Tasks/example|Readable title]]`. Make links point to actual files, and review links after changes.

## Shared schema

These properties are the canonical structured metadata for notes created by this workflow. Preserve additional user properties. `type` is text; `created` and `updated` are dates. Set `updated` when materially editing a note. Use local calendar dates; do not fabricate past dates. `title` is text. `tags`, if used, is a YAML list of strings and should retain its standard Obsidian meaning.

Task example (replace all placeholders with real values):

```yaml
---
type: task
title: "Add report export"
status: "Ready to start"
board_column: "Ready to start"
created: 2026-01-20
updated: 2026-01-20
refinement: "[[Refinements/2026-01-20-report-export]]"
dependencies:
  - "[[Tasks/export-service]]"
resume_column: ""
---
```

`status` and `board_column` are text and have exactly the same value: `Ready to start`, `In progress`, `Validation`, `Done`, or `Blocked`. `refinement` is one quoted link; `dependencies` is a list of links to blocking tasks, or `[]`. `resume_column` is empty except when blocked, when it records the previous column. Explain the blocker and resolution in the body. Dependency links remain as historical context after completion; check the linked notes' statuses to determine if they still block. Include goal, detailed requirements, acceptance criteria, progress and decisions, changes, validation results, and commits in body sections.

Refinement example:

```yaml
---
type: refinement
title: "Report export request"
status: "Refining"
created: 2026-01-20
updated: 2026-01-20
---
```

Refinement status is `Refining`, `Refined`, or `Blocked`. It is not a board task. Link resulting tasks in its body. Knowledge notes use `type: knowledge`, title, created and updated; link related tasks and knowledge in the body. Don't assign task-only fields to knowledge notes merely to fill a template.

## Board reconciliation and Bases

Task frontmatter is the canonical status record. `Board.md` is a manually maintained Kanban representation; it does not synchronize automatically when a note or a Bases view is edited. On resumption compare task properties and board entries before acting. If status was changed in a Bases view and board_column or the board still has the previous value, update both to match status and explain the correction in the task log. If only the board differs, reconcile it to the task properties and explain the correction in the task log. If evidence suggests conflicting intentional edits or the intended status cannot be determined, preserve both and ask rather than silently discard a user's change. Validate exactly one board entry per task, matching status and board_column, and ensure dependencies and refinement links resolve. Update both representations during every transition; if interrupted, repair the mismatch next time.

Obsidian Bases can filter note properties such as `type`, group by `status`, and display links and dates. These flat, consistently typed properties are intended for those views. Bases views can edit properties but won't automatically update our Markdown board or the duplicated board_column: reconcile them on the next workflow invocation. Do not imply that a Base or Kanban plugin is installed or that live synchronization exists. Avoid creating `.base` files unless requested; the notes remain usable without a Base.

Official references: https://obsidian.md/help/properties, https://obsidian.md/help/bases, https://obsidian.md/help/bases/syntax, https://obsidian.md/help/links.
