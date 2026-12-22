"""Numbered rotating backups with automatic pruning."""
import argparse
import shutil
from pathlib import Path


def backup_paths(target, keep=3):
    return [Path(f"{target}.bak.{i}") for i in range(1, keep + 1)]


def rotate(target, keep=3):
    """Shift existing backups up by one, copy current target to .bak.1."""
    target = Path(target)
    if not target.is_file():
        raise FileNotFoundError(target)
    paths = backup_paths(target, keep)
    for i in range(keep - 1, 0, -1):
        if paths[i - 1].exists():
            shutil.move(str(paths[i - 1]), str(paths[i]))
    shutil.copy2(target, paths[0])
    return paths[0]


def main():
    p = argparse.ArgumentParser(description="Rotate numbered backups of a file")
    p.add_argument("target")
    p.add_argument("--keep", type=int, default=3)
    a = p.parse_args()
    try:
        print(f"Created backup: {rotate(a.target, a.keep)}")
    except FileNotFoundError as exc:
        p.error(str(exc))


if __name__ == "__main__":
    main()
