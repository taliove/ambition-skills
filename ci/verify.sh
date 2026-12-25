#!/usr/bin/env bash
# Run from the repository root with a new output directory.
set -euo pipefail
out=${1:?Usage: bash ci/verify.sh NEW_OUTPUT_DIRECTORY}
mkdir -- "$out"
out=$(cd -- "$out" && pwd -P)
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT

python3 -B pack.py --checksums | diff -u SHA256SUMS -
python3 -B test_kit.py
python3 -B pack.py "$work/ambition-kit.zip"
(
    cd "$work"
    python3 -I -m zipfile -e ambition-kit.zip unpacked
    mkdir project
    kit=unpacked/ambition-kit
    python3 -B "$kit/test_kit.py"
    python3 -B "$kit/kit.py" install project
    python3 -B "$kit/kit.py" check project

    # Simulate an interrupted installation in this disposable project only.
    entry=project/.claude/skills/ambition/SKILL.md
    mv "$entry" original.md
    if python3 -B "$kit/kit.py" check project; then
        printf 'Check accepted an incomplete installation.\n' >&2
        exit 1
    fi
    test ! -e "$entry"
    python3 -B "$kit/kit.py" install project
    cmp original.md "$entry"
    python3 -B "$kit/kit.py" check project
    python3 -B "$kit/pack.py" repacked.zip
    cmp ambition-kit.zip repacked.zip
    shasum -a 256 ambition-kit.zip > ambition-kit.zip.sha256
    shasum -a 256 -c ambition-kit.zip.sha256
    mv ambition-kit.zip ambition-kit.zip.sha256 "$out/"
)
