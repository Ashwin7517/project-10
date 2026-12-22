"""Find duplicate files using size grouping and SHA-256 hashing."""
import argparse
import hashlib
from collections import defaultdict
from pathlib import Path


def sha256(path, block=65536):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(block), b""):
            h.update(chunk)
    return h.hexdigest()


def find_duplicates(root):
    by_size = defaultdict(list)
    for path in Path(root).rglob("*"):
        if path.is_file():
            by_size[path.stat().st_size].append(path)
    groups = defaultdict(list)
    for paths in by_size.values():
        if len(paths) < 2:
            continue
        for path in paths:
            groups[(path.stat().st_size, sha256(path))].append(path)
    return [sorted(g) for g in groups.values() if len(g) > 1]


def main():
    p = argparse.ArgumentParser(description="Find duplicate files")
    p.add_argument("directory")
    a = p.parse_args()
    groups = find_duplicates(a.directory)
    if not groups:
        print("No duplicates found")
    for group in groups:
        print(f"Duplicate group ({group[0].stat().st_size} bytes):")
        for path in group:
            print(f"  {path}")


if __name__ == "__main__":
    main()
