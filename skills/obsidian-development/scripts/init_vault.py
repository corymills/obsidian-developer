#!/usr/bin/env python3
"""Initialize an external, project-specific Markdown vault without overwriting files."""
import argparse
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument('--project', required=True)
parser.add_argument('--vault', required=True)
args = parser.parse_args()
project = Path(args.project).expanduser().resolve()
raw_vault = Path(args.vault).expanduser()
if not raw_vault.is_absolute():
    parser.error('--vault must be an absolute path')
vault = raw_vault.resolve()
if not project.is_dir():
    parser.error('--project must be an existing directory')
if vault == project or project in vault.parents:
    parser.error('vault must be outside the project directory')
if vault.exists() and (not vault.is_dir() or any(vault.iterdir())):
    parser.error('vault must be a new or empty directory; existing content is never overwritten')
vault.mkdir(parents=True, exist_ok=True)
for name in ('Requests', 'Knowledge', 'Standups', 'Retrospectives', 'Handoffs', 'Reports'):
    (vault / name).mkdir(exist_ok=True)
(vault / 'Project.md').write_text(
    '# Project\n\nProject root: `' + str(project) + '`\n\n'
    '## Navigation\n\n- [[Board]]\n- Requests and tasks: `Requests/`\n'
    '- Project knowledge: `Knowledge/`\n- Stand-ups: `Standups/`\n'
    '- Retrospectives: `Retrospectives/`\n- Handoffs: `Handoffs/`\n'
    '- Workflow reports: `Reports/`\n', encoding='utf-8')
(vault / 'Board.md').write_text(
    '---\nkanban-plugin: board\n---\n\n# Development board\n\n'
    '## Ready to start\n\n## In progress\n\n## Validation\n\n'
    '## Done\n\n## Blocked\n\n%% kanban:settings\n```\n'
    '{"kanban-plugin":"board"}\n```\n%%\n', encoding='utf-8')
print(f'Initialized vault: {vault}')
