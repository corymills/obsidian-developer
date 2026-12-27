---
name: obsidian-retrospective
description: Facilitate an evidence-based development retrospective using the configured Obsidian project vault, and propose actionable improvements to the work, workflow, skills, and inputs.
---

# Obsidian retrospective

Facilitate a constructive, blameless retrospective about how development work went and how it could improve. The agent's observations are not a substitute for the perspectives of people or other agents. Do not claim consensus, assign blame, invent causes, or infer that missing records mean work did not happen.

## Scope and evidence

Resolve the project and vault as the development skill does: use an explicit vault path first, otherwise run `python3 <plugin-directory>/skills/obsidian-onboard/scripts/configure.py --project <project-root> --show`. Verify `Project.md` identifies the project. If the vault is unavailable, explain the limitation and do not invent a retrospective or initialize a vault. Read the vault conventions from the neighboring `obsidian-development` skill before writing.

Use the requested sprint, request IDs, or date range. If unspecified, review since the latest dated retrospective for this project; if none exists, review the last 14 calendar days. State the scope, exact dates, and timezone. Read the local clock; do not assume a sprint schedule. If the prior retrospective is dated after the current time, has an unclear scope, or its time is ambiguous, use the last 14 days and explain. If the user requests an issue or a different range, honor that scope instead. Review available records even if the period yields few observations, and say when evidence is insufficient.

Read `Project.md`, `Board.base`, relevant request/refinement notes and original request details available in those notes, task and spike activity, dependencies, blockers, validation, decisions, commits, knowledge notes, and relevant previous retrospective action outcomes. Consider completed and active work, including legacy locations. Inspect project files, Git history, or the installed skill instructions when useful and accessible, without assuming Jira access. Attribute factual observations to specific notes or artifacts with vault links or paths, and identify the coverage of the records. Do not treat file modification time or current Done status as proof of when work occurred. Distinguish observed facts, plausible interpretations, and proposals; explicitly note undated events, missing inputs, conflicting records, and uncertainty. Do not make up cycle times or causal relationships.

## Facilitate and improve

Summarize what went well, what was difficult, and what to change. Examine opportunities where the evidence supports them across:

- Clarity and completeness of user requests and tickets, acceptance criteria, context, examples, access, and constraints.
- Refinement, decomposition, research spikes, dependencies, board transitions, and blockers.
- Development execution, decisions, collaboration, validation, rework, and delivery.
- Vault usability, timeliness and traceability of notes, knowledge sharing, and stand-up data.
- The plugin's skills, checks, onboarding, and whether instructions matched actual behavior.

Generate practical candidate improvements, including at least one alternative when the evidence suggests a meaningful tradeoff. Do not force findings in every category. Prioritize a small number of specific experiments, each with the observed problem and evidence, proposed action, expected benefit, a suggested owner or owner to be decided, a measurable success signal, and a review point. Identify dependencies, costs, and open questions where relevant. Review previous actions where evidence exists; mark outcomes unknown when it does not. Suggest what extra information from the user or ticket would help. Use `obsidian-improvements` when the user selects retrospective proposals to become tracked work. Recommendations to change skills are proposals unless separately authorized; do not modify skills, project code, board, tickets, or create action tasks solely because a retrospective was requested. Do not send the retrospective to others.

## Record and report

When the vault is writable, save the retrospective under `Retrospectives/` with a unique date-based filename. Create the directory if needed. Never overwrite an existing note. Use valid YAML frontmatter with `type: retrospective`, a descriptive `title`, `created` and `updated` dates, and quoted text `period_start` and `period_end` timestamps with UTC offsets when known. Include the scope, evidence links, observations, uncertainties, candidate ideas, prioritized experiments, and previous-action review in readable Markdown. Follow the vault conventions for timestamps; do not fabricate event times. Link the retrospective from `Project.md` or an existing retrospective index without removing existing content. Record suggested actions in the retrospective as proposals, not completed commitments.

If the vault cannot be written, provide the retrospective in the response and state that it was not saved. Give a concise summary of what went well, improvement opportunities, and the prioritized experiments, with a link to the saved note when available. Do not claim a team discussion occurred; invite user input on unresolved tradeoffs if useful.
