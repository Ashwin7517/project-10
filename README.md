# project-10: File Tools

Find duplicates, rotate backups, and analyze log files.

Three complete, standalone Python 3 applications. Standard library only — no dependencies to install.

| Application | What it does | Run |
| --- | --- | --- |
| [duplicate_finder](duplicate_finder/) | Scan a folder tree and group identical files by size and SHA-256 hash. | `cd duplicate_finder && python3 duplicate_finder.py --help` |
| [backup_rotator](backup_rotator/) | Keep a rotating set of numbered backups of a file, pruning the oldest automatically. | `cd backup_rotator && python3 backup_rotator.py --help` |
| [log_analyzer](log_analyzer/) | Parse common-format HTTP access logs and summarize status codes, paths, and top IPs. | `cd log_analyzer && python3 log_analyzer.py --help` |

## Test everything in this repo

```sh
for d in */; do (cd "$d" && python3 -m unittest discover -p 'test_*.py'); done
```
