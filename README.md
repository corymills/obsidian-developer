# Obsidian Developer

A Codex plugin skill for refining development requests, tracking execution in an Obsidian Kanban board, and recording reusable project knowledge. The agent chooses and evolves the vault structure; the skill establishes the minimum records and workflow.

## Onboard a project

Invoke the **obsidian-onboard** skill from the project and give it an absolute vault path when prompted. It initializes a new or empty vault and saves its path in a file in the current Git worktree's administrative directory, outside tracked files. Existing vaults must have a `Project.md` identifying the same project. Linked worktrees have separate settings, so onboard each one. The project must already be a Git working tree.

Codex must have permission to write both the external vault and the Git administrative directory. Some sandboxes protect `.git`; if so, the agent will explain the access needed or provide a command to run locally. The setting does not grant vault access. A supplied vault path overrides the saved setting for the current request without changing it.

## Manual setup

Choose a separate, dedicated vault for each project. For example:

```sh
python3 /path/to/obsidian-developer/skills/obsidian-development/scripts/init_vault.py \
  --project "$PWD" --vault /absolute/path/to/vault
```

Run this from the development project, replacing the script path with the location of this plugin. The initializer accepts only an absolute vault path outside the project and refuses to overwrite a nonempty directory. Open that folder as a vault in Obsidian. `Board.md` is readable as Markdown; install and enable the community Kanban plugin in Obsidian if you want its interactive board view.

For manual setup, provide the absolute vault path when invoking the skill. Configure the Codex session's writable roots or sandbox permissions to include the vault, or approve access if your environment requests it. If access is unavailable, the agent must stop vault-dependent work and explain the limitation.

## Use

Install or load this folder as a local Codex plugin using the plugin mechanism available in your Codex environment, then invoke **Obsidian Developer** or its `obsidian-development` skill with a development request. Plugin installation and local plugin loading depend on the Codex client; this repository does not install itself. Alternatively, install the `skills/obsidian-development` directory as a Codex skill using your environment's supported skill installation mechanism.

Example: “Use Obsidian Developer for this project. The vault is `/absolute/path/to/vault`. Add an export button to the report page.”

The [vault conventions](skills/obsidian-development/references/vault-conventions.md) define YAML properties for tasks, refinements, and knowledge notes, including status, dates, and links for future Bases views. Task properties are the canonical status; the Markdown board is maintained separately and reconciled when the workflow resumes. Bases edits do not automatically update the board.

The skill creates a refinement note, plans and links task notes, maintains the board and progress, validates work, and updates durable knowledge. It records commits if made but does not independently authorize commits. Existing vaults are not automatically adopted by the initializer; point the skill at a dedicated vault and have it inspect and adapt existing content deliberately.

The workflow applies when invoked, not automatically to all requests or sessions. The vault contains project information: choose its location, backups, and access controls accordingly.
