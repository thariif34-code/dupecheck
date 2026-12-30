"""Find duplicate files by content without modifying any files."""
import argparse
import hashlib
import os
from collections import defaultdict
from pathlib import Path


def digest(path):
    h = hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def find_duplicates(root):
    sizes = defaultdict(list)
    errors = []
    for directory, _, files in os.walk(root, followlinks=False, onerror=lambda e: errors.append(str(e))):
        for name in files:
            path = Path(directory) / name
            try:
                if not path.is_symlink() and path.is_file():
                    sizes[path.stat().st_size].append(path)
            except OSError as exc:
                errors.append(f'{path}: {exc}')
    groups = []
    for paths in sizes.values():
        if len(paths) < 2:
            continue
        hashes = defaultdict(list)
        for path in paths:
            try:
                hashes[digest(path)].append(path)
            except OSError as exc:
                errors.append(f'{path}: {exc}')
        groups.extend(sorted(group) for group in hashes.values() if len(group) > 1)
    return sorted(groups, key=lambda group: str(group[0])), errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    args = parser.parse_args()
    if not args.directory.is_dir():
        parser.error('directory must exist')
    groups, errors = find_duplicates(args.directory)
    for number, group in enumerate(groups, 1):
        print(f'Group {number}:')
        for path in group:
            print(f'  {path}')
    for error in errors:
        print(f'Warning: {error}', file=__import__('sys').stderr)
    return 1 if errors else 0


if __name__ == '__main__':
    raise SystemExit(main())
