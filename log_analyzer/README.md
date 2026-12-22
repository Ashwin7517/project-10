# Access Log Analyzer

Parse common-format HTTP access logs and summarize status codes, paths, and top IPs.

## Run

```sh
python3 log_analyzer.py access.log --top 5
```

## Test

```sh
python3 -m unittest discover -p 'test_*.py'
```

Part of the project-10 collection.
