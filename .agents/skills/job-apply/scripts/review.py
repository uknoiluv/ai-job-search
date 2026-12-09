#!/usr/bin/env python3
"""Run an independent Codex reviewer on an inline packet, without repo access.

Requires Python 3.10+ and Codex CLI with permission-profile support (tested on
0.174.0). The caller assembles the canonical Step 3 packet and saves stdout only
on success. No user config, project trust, permissions, or profile files change.
"""
import argparse
from pathlib import Path
import subprocess
import sys
import tempfile

SETTINGS = (
    'approval_policy="never"',
    'default_permissions="job-review"',
    'permissions.job-review.filesystem={":root"="deny",":minimal"="read",":tmpdir"="deny",":slash_tmp"="deny","/private/tmp"="deny","/private/var/tmp"="deny"}',
    'permissions.job-review.network.enabled=false',
    'project_doc_max_bytes=0',
    'web_search="live"',
    'agents.enabled=false',
    'skills.include_instructions=false',
    'skills.bundled.enabled=false',
    'features.shell_tool=false',
    'features.apps=false',
    'features.plugins=false',
    'features.view_image=false',
    'features.browser_use=false',
    'features.computer_use=false',
    'features.image_generation=false',
    'features.hooks=false',
    'features.memories=false',
    'features.goals=false',
    'features.request_permissions_tool=false',
)


def command(workdir):
    argv = ['codex', 'exec', '--ignore-user-config', '--ignore-rules',
            '--ephemeral', '--skip-git-repo-check', '--strict-config',
            '--color', 'never', '-C', str(workdir)]
    for setting in SETTINGS:
        argv.extend(['-c', setting])
    return argv + ['-']


def review(packet):
    if not packet.strip():
        raise ValueError('Review packet is empty')
    with tempfile.TemporaryDirectory(prefix='job-review-') as workdir:
        result = subprocess.run(command(workdir), input=packet, text=True,
                                capture_output=True, timeout=600)
    if result.returncode:
        raise RuntimeError('Reviewer failed; no review accepted.\n' + result.stderr)
    if not result.stdout.strip():
        raise RuntimeError('Reviewer returned no feedback')
    return result.stdout


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('packet', type=Path, help='UTF-8 packet prepared by the parent agent')
    args = parser.parse_args()
    try:
        output = review(args.packet.read_text(encoding='utf-8'))
    except (OSError, ValueError, RuntimeError, subprocess.TimeoutExpired) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print(output, end='')
    return 0


if __name__ == '__main__':
    sys.exit(main())
