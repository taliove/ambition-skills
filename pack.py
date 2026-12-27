"""Build a deterministic standalone bundle from an explicit allowlist."""
import argparse
import hashlib
import re
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from kit import FILES, HERE, local_file, payload, source_file

COMPARISON = ('README.md', 'runs.json', 'pelicans.svg', 'pelicans.png',
              'ds-svg-off.svg', 'gpt-svg-off.svg', 'gpt-svg-on.svg', 'sonnet-svg-off.svg',
              'r2-gpt-svg-off.svg', 'r2-gpt-svg-on.svg', 'r2-sonnet-svg-off.svg',
              'r3-ds-svg-off.svg', 'r3-ds-svg-on.svg', 'r3-gpt-svg-off.svg',
              'r3-gpt-svg-on.svg', 'r3-sonnet-svg-off.svg', 'r3-sonnet-svg-on.svg')
SUPPORT = ('LICENSE', 'README.md', 'README.zh-CN.md', 'kit.py', 'pack.py', 'test_kit.py', 'SHA256SUMS',
           'evals/OUTCOMES.md', 'evals/outcomes.json',
           'evals/routes.md', 'evals/evals.json', 'evals/pelican.py', 'evals/fixture/events.py',
           'evals/fixture/model_sources.csv',
           'evals/baselines.json', 'evals/releases.json') + tuple(
               f'evals/preview-2/{name}' for name in COMPARISON)

PREVIEW_ASSET = b'https://github.com/taliove/ambition-skills/releases/download/v0.1.0-preview.2/pelicans.png'
PANEL_ASSET = re.compile(
    rb'https://github\.com/taliove/ambition-skills/releases/download/[^/)\s]+/pelicans\.png')


def checksums():
    return ''.join(f'{hashlib.sha256(source_file(path).read_bytes()).hexdigest()}  '
                   f'{path.as_posix()}\n' for path in FILES)


def pack(destination):
    latest = ('evals/latest/report.json', 'evals/latest/pelicans.png')
    extra = latest if any(local_file(HERE, Path(name)).exists() for name in latest) else ()
    docs = {name: local_file(HERE, Path(name)).read_bytes() for name in SUPPORT + extra}
    skills = {f'skills/{path.as_posix()}': data for path, data in payload().items()}
    with ZipFile(destination, mode='x') as archive:
        for name, data in sorted({**docs, **skills}.items()):
            if name in ('README.md', 'README.zh-CN.md'):
                data = data.replace(PREVIEW_ASSET, b'evals/preview-2/pelicans.png')
                data = PANEL_ASSET.sub(b'evals/latest/pelicans.png', data)
            item = ZipInfo(f'ambition-kit/{name}')
            item.create_system = 3
            item.external_attr = 0o100644 << 16
            archive.writestr(item, data, compress_type=ZIP_DEFLATED)
    print(f'{hashlib.sha256(destination.read_bytes()).hexdigest()}  {destination}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group(required=True)
    options.add_argument('--checksums', action='store_true', help='print candidate SHA256SUMS')
    options.add_argument('destination', type=Path, nargs='?')
    args = parser.parse_args()
    try:
        if args.checksums:
            print(checksums(), end='')
        else:
            pack(args.destination)
    except (OSError, ValueError) as error:
        print(f'Packaging failed: {error}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
