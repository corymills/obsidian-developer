# Obsidian Developer

A Codex plugin skill for refining development requests, tracking execution in an Obsidian Kanban board, and recording reusable project knowledge. The agent chooses and evolves the vault structure; the skill establishes the minimum records and workflow.

## Install from GitHub

Add the private repository as a Codex marketplace, using HTTPS and a GitHub account authorized to read it:

```sh
codex plugin marketplace add https://github.com/corymills/obsidian-developer.git
codex plugin add obsidian-developer@obsidian-developer
```

Private repository access requires Git credentials available to Codex. Restart the desktop app or start a new conversation if the skills are not visible. The local marketplace setup remains an alternative.

## Onboard a project

Invoke the **obsidian-onboard** skill from the project and give it an absolute vault path when prompted. It initializes a new or empty vault and saves its path in a file in the current Git worktree's administrative directory, outside tracked files. Existing vaults must have a `Project.md` identifying the same project. Linked worktrees have separate settings, so onboard each one. The project must already be a Git working tree.

Codex must have permission to write both the vault and the Git administrative directory. Some sandboxes protect `.git`; if so, the agent will explain the access needed or provide a command to run locally. The setting does not grant vault access. A supplied vault path overrides the saved setting for the current request without changing it.

## Manual setup

Choose a separate, dedicated vault outside the project by default. If you explicitly prefer a vault inside the project working directory, provide that absolute path instead; its contents may be tracked by Git. For example:

```sh
python3 /path/to/obsidian-developer/skills/obsidian-development/scripts/init_vault.py \
  --project "$PWD" --vault /absolute/path/to/vault
```

Run this from the development project, replacing the script path with the location of this plugin. The initializer accepts an absolute vault path, including an explicitly chosen path inside the project, and refuses to overwrite a nonempty directory. Open that folder as a vault in Obsidian. `Board.base` is an Obsidian Bases Kanban view. Enable the Bases core plugin and use Obsidian 1.14 or later for the native Kanban view.

For manual setup, provide the absolute vault path when invoking the skill. Configure the Codex session's writable roots or sandbox permissions to include the vault, or approve access if your environment requests it. If access is unavailable, the agent must stop vault-dependent work and explain the limitation.

## Use

Install or load this folder as a local Codex plugin using the plugin mechanism available in your Codex environment, then invoke **Obsidian Developer** or its `obsidian-development` skill with a development request. Plugin installation and local plugin loading depend on the Codex client; this repository does not install itself. Alternatively, install the `skills/obsidian-development` directory as a Codex skill using your environment's supported skill installation mechanism.

Example: “Use Obsidian Developer for this project. The vault is `/absolute/path/to/vault`. Add an export button to the report page.”

The agent is encouraged to use Mermaid diagrams in vault notes where flowcharts, sequence diagrams, or other visuals clarify the explanation. Diagrams are supported by explanatory text and kept current with the documented behavior.

The [vault conventions](skills/obsidian-development/references/vault-conventions.md) define YAML properties for tasks, refinements, and knowledge notes, including status, dates, and links for future Bases views. Task `status` is the canonical board column. The Bases view groups tasks by that property, so changing a task status changes its displayed column.

The skill creates a refinement note, plans and links task notes, maintains the board and progress, validates work, and updates durable knowledge. It records commits if made but does not independently authorize commits. Existing vaults are not automatically adopted by the initializer; point the skill at a dedicated vault and have it inspect and adapt existing content deliberately.

The workflow applies when invoked, not automatically to all requests or sessions. The vault contains project information: choose its location, backups, and access controls accordingly.

## Stand-up updates

Invoke `obsidian-standup` in an onboarded project for a developer update saved in the vault. By default it covers the time since the previous saved stand-up; the first update covers the last 14 calendar days and reports completed work, next steps, and blockers. You can request a different date range. Activity entries record actual times with UTC offsets; older undated notes remain uncertain rather than being assigned invented times. The skill does not send the report to anyone.

## Retrospectives

Invoke `obsidian-retrospective` for a blameless review of a sprint, request, or date range. It examines the vault and available supporting evidence, proposes improvements to development, ticket inputs, and the plugin, and saves a linked retrospective note when the vault is writable. Its actions are recommendations; it does not change project code, skills, tickets, or board tasks unless separately requested.

## More workflows

Invoke these skills by name when useful:

- `obsidian-resume`: select and continue actionable work from the board.
- `obsidian-handoff`: prepare context for another developer or agent.
- `obsidian-readiness`: assess request clarity and identify missing inputs.
- `obsidian-improvements`: review retrospective experiments or turn selected proposals into tasks.
- `obsidian-dependencies`: review blockers, dependencies, and cycles.
- `obsidian-discovery`: build an evidence-backed project knowledge map.
- `obsidian-decisions`: document important decisions and tradeoffs.
- `obsidian-validation`: plan or perform appropriate checks.
- `obsidian-release-summary`: draft a change summary without publishing it.
- `obsidian-maintenance`: review and maintain the vault.
- `obsidian-forecast`: summarize remaining work and delivery uncertainty.

Workflow results are recorded in organized vault notes. Reports and proposals do not authorize changes to code, board status, or external systems; request those actions explicitly. These workflows do not integrate with or update Jira.

## Requests, board checks, and opt-in adoption

Each Jira issue or independent request gets a stable ID and its own refinement and task notes under `Requests/<request-id>/`. Task frontmatter links to the refinement, records the issue key when known, and lists dependencies. The project-wide board contains all tasks. Reusable knowledge belongs under `Knowledge/`. Existing vaults retain their note locations; see the migration guidance in the vault conventions to reconcile old boards and create `Board.base`. Stand-ups, retrospectives, handoffs, and other reports live in `Standups/`, `Retrospectives/`, `Handoffs/`, and `Reports/` respectively, with indexes linked from `Project.md`.

Refinement may create research-only spike tasks when an unresolved question prevents progress on a tangible task. Spikes capture evidence and recommendations, follow the same board, and can block downstream tasks; implementation work belongs in separate tasks.

The agent runs the read-only checker at session start, after major board changes, and before reporting completion:

```sh
ruby /path/to/obsidian-developer/skills/obsidian-development/scripts/check_vault.rb /absolute/path/to/vault
```

It reports invalid task statuses, missing or malformed Bases board views, missing request links, duplicate request IDs, broken dependencies, dependency cycles, and missing validation sections for Done tasks. It cannot establish whether a validation result is truthful or sufficient. Ruby and a readable vault are required.

For a project that should use this workflow by default, optionally adapt [examples/AGENTS.md](examples/AGENTS.md) into that project's `AGENTS.md`, preserving existing instructions. This is an opt-in reminder, not an enforcement mechanism. The plugin does not install hooks or modify other projects automatically.
