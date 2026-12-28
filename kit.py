"""Offline, project-only distribution of the Ambition skill suite."""
import argparse
import hashlib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
COMMANDS = ('ambition', 'ambition-reframe', 'ambition-discover', 'ambition-plan', 'ambition-model',
            'ambition-build', 'ambition-fix', 'ambition-design', 'ambition-audit-ui', 'ambition-optimize',
            'ambition-verify', 'ambition-deliver', 'ambition-maintain', 'ambition-handoff',
            'ambition-closeout', 'ambition-setup', 'ambition-baseline', 'ambition-learn', 'ambition-swarm')
FILES = tuple(Path(name, 'SKILL.md') for name in COMMANDS) + (
    Path('ambition/references/contract.md'), Path('ambition/references/index.md'),
    Path('ambition/references/rebuild.md'), Path('ambition-reframe/examples.md'),
    Path('ambition-design/references/layout.md'),
    Path('ambition-design/references/visual-system.md'),
    Path('ambition-model/references/brief.md'),
    Path('ambition-model/references/data-and-validation.md'),
    Path('ambition-model/references/training-and-data.md'),
    Path('ambition-model/references/on-device.md'),
    Path('ambition-model/references/cross-check.md'),
    Path('ambition-model/references/model-card.md'),
    Path('ambition-audit-ui/references/baseline.md'),
    Path('ambition-audit-ui/references/device-matrix.md'),
    Path('ambition-audit-ui/references/personas.md'),
    Path('ambition-audit-ui/references/click-log.md'),
    Path('ambition-audit-ui/references/checklist.md'),
    Path('ambition-audit-ui/references/review-index.md'),
    Path('ambition-audit-ui/references/report.md'),
    Path('ambition-baseline/references/schema.md'),
    Path('ambition-baseline/references/aesthetics.md'),
    Path('ambition-learn/references/ledger.md'),
    Path('ambition-learn/references/map.md'),
) + tuple(Path(name, 'LICENSE') for name in COMMANDS)


def parse_manifest(text):
    rows = tuple(line.split('  ', 1) for line in text.splitlines())
    if len(rows) != len(FILES) or any(len(row) != 2 for row in rows):
        raise ValueError('Incomplete checksum manifest. Obtain a fresh copy of the kit.')
    if any(not re.fullmatch('[0-9a-f]{64}', digest) for digest, _ in rows):
        raise ValueError('Invalid SHA-256 digest format.')
    hashes = {name: digest for digest, name in rows}
    if set(hashes) != {path.as_posix() for path in FILES}:
        raise ValueError('The checksum manifest does not match this kit.')
    return {path: hashes[path.as_posix()] for path in FILES}


def local_file(base, relative):
    path = base
    for part in relative.parts:
        path = path / part
        if path.is_symlink() or getattr(path, 'is_junction', lambda: False)():
            raise ValueError(f'Refusing a linked path: {path}')
        if not path.exists():
            continue
        expected = path.is_file if path == base / relative else path.is_dir
        if not expected():
            raise ValueError(f'Unexpected file or directory type: {path}')
    return path


def source_file(rel):
    path = local_file(HERE, Path('skills') / rel)
    if not path.is_file():
        raise ValueError(f'Missing skill source: {path}. Restore the complete skills/ directory.')
    return path


def payload():
    hashes = parse_manifest(local_file(HERE, Path('SHA256SUMS')).read_text('utf-8'))
    contents = {rel: source_file(rel).read_bytes() for rel in hashes}
    for rel, data in contents.items():
        if hashlib.sha256(data).hexdigest() != hashes[rel]:
            raise ValueError(f'Source checksum mismatch: {rel}')
    return contents


def distribute(project, install):
    if not project.is_dir() or project == Path.home().resolve():
        raise ValueError(f'Expected an existing project directory other than your home directory: {project}')
    root = Path('.claude/skills')
    contents = payload()
    targets = {local_file(project, root / rel): data for rel, data in contents.items()}
    for target, data in targets.items():
        if target.exists() and target.read_bytes() != data:
            raise ValueError(f'File differs: {target}. Compare and back up your existing version first.')
    for target, data in targets.items():
        if install and not target.exists():
            local_file(project, target.relative_to(project))
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open('xb') as stream:
                stream.write(data)
        if target.read_bytes() != data:
            raise ValueError(f'Verification failed: {target}')
    print(f'Verified {len(COMMANDS)} skills and {len(contents)} files: {project / root}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=('install', 'check'))
    parser.add_argument('project', type=Path, help='Root of an existing project')
    args = parser.parse_args()
    try:
        distribute(args.project.resolve(), args.action == 'install')
    except (OSError, ValueError) as error:
        print(f'Operation failed: {error}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
