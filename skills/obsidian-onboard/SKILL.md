---
name: obsidian-onboard
description: Onboard a development project to Obsidian Developer by selecting a vault and saving its path outside tracked files.
---

# Onboard an Obsidian Developer project

Use this skill when asked to onboard or configure a project for Obsidian Developer. Identify the project root with `git rev-parse --show-toplevel`. If it is not a Git working tree, explain that this onboarding method requires one; do not initialize a repository without authorization. The path is stored in this worktree's Git administrative directory, not in a tracked project file. Linked Git worktrees have independent settings.

Ask the user for the absolute path to the project-specific Obsidian vault. Do not assume or choose it. Recommend a separate vault outside the project by default, but allow a vault inside the project when the user explicitly requests it. Explain that an in-project vault may be tracked by Git and that this path setting does not grant filesystem access. Ask the user to make the vault writable in the Codex session if necessary. If the user selects a nonempty vault, inspect `Project.md` and ensure it identifies this project before associating it; do not overwrite existing contents. If the vault is new or empty, use the initializer in the neighboring `obsidian-development/scripts/init_vault.py` skill directory to initialize it. Obtain required access before writing; do not silently fall back to a different vault location.

Run `python3 <this-skill-directory>/scripts/configure.py --project <project-root> --vault <absolute-vault-path>` after confirming the vault is correct and initialized. The script validates the vault and project marker and writes the local path. If an existing configuration points elsewhere, report it and ask before changing it; use `--replace` only after the user requests or approves the change. Git metadata may be protected by the active sandbox: if writing it is blocked, request approved access or give the user the exact command to run locally. Do not claim onboarding is complete until the write and subsequent read-back succeed.

Verify with `python3 <this-skill-directory>/scripts/configure.py --project <project-root> --show`. Report the project, vault, configuration location, and whether access was verified. After onboarding, offer to run `obsidian-discovery` to survey the project and build an initial knowledge map; do not assume the user wants a repository survey. For future work use the `obsidian-development` skill. Never write this machine-specific path to a tracked file.
