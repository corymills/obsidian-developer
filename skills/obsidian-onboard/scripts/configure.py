#!/usr/bin/env python3
"""Manage per-worktree vault location in Git's administrative directory."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
import tempfile

parser = argparse.ArgumentParser()
parser.add_argument('--project', required=True)
action = parser.add_mutually_exclusive_group(required=True)
action.add_argument('--vault')
action.add_argument('--show', action='store_true')
parser.add_argument('--replace', action='store_true')
args = parser.parse_args()
try:
    project = Path(subprocess.check_output(
        ['git', '-C', args.project, 'rev-parse', '--show-toplevel'],
        text=True, stderr=subprocess.PIPE).strip()).resolve()
    config = Path(subprocess.check_output(
        ['git', '-C', str(project), 'rev-parse', '--git-path', 'obsidian-developer-vault'],
        text=True, stderr=subprocess.PIPE).strip())
    if not config.is_absolute():
        config = project / config
    config = config.resolve()
    if args.show:
        if not config.is_file():
            raise ValueError('project is not onboarded')
        print(f'Project: {project}\nVault: {config.read_text(encoding="utf-8").strip()}\nConfiguration: {config}')
        sys.exit(0)
    path = Path(args.vault).expanduser()
    if not path.is_absolute():
        raise ValueError('vault must be an absolute path')
    vault = path.resolve()
    if vault == project or project in vault.parents:
        raise ValueError('vault must be outside the project')
    if '\n' in str(vault) or '\r' in str(vault):
        raise ValueError('vault path cannot contain newlines')
    marker = vault / 'Project.md'
    if not marker.is_file():
        raise ValueError('vault must contain an initialized Project.md')
    expected = f'Project root: `{project}`'
    if expected not in marker.read_text(encoding='utf-8').splitlines():
        raise ValueError('Project.md does not identify this project root')
    if not os.access(vault, os.R_OK | os.W_OK | os.X_OK):
        raise ValueError('vault is not readable and writable in this environment')
    if config.exists() and config.read_text(encoding='utf-8').strip() != str(vault) and not args.replace:
        raise ValueError('a different vault is already configured; use --replace only after approval')
    fd, temp = tempfile.mkstemp(prefix='.obsidian-developer-', dir=config.parent, text=True)
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as f:
            f.write(str(vault) + '\n')
        os.replace(temp, config)
    finally:
        if os.path.exists(temp):
            os.unlink(temp)
    print(f'Project: {project}\nVault: {vault}\nConfiguration: {config}')
except (OSError, ValueError, subprocess.CalledProcessError) as e:
    print(f'Error: {e}', file=sys.stderr)
    sys.exit(1)
