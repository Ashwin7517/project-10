# Backup Rotator

Keep a rotating set of numbered backups of a file, pruning the oldest automatically.

## Run

```sh
python3 backup_rotator.py config.yaml --keep 5
```

## Test

```sh
python3 -m unittest discover -p 'test_*.py'
```

Part of the project-10 collection.
