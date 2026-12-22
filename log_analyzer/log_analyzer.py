"""Summarize common log format (CLF) access logs."""
import argparse
import re
from collections import Counter

LINE = re.compile(r'^(\S+) \S+ \S+ \[[^\]]+\] "([A-Z]+) (\S+) [^"]*" (\d{3}) (\d+|-)')


def parse_line(line):
    m = LINE.match(line.strip())
    if not m:
        return None
    ip, method, path, status, size = m.groups()
    return {"ip": ip, "method": method, "path": path,
            "status": int(status), "bytes": 0 if size == "-" else int(size)}


def analyze(lines):
    entries = [e for line in lines if (e := parse_line(line))]
    return {
        "requests": len(entries),
        "statuses": Counter(e["status"] for e in entries),
        "paths": Counter(e["path"] for e in entries),
        "ips": Counter(e["ip"] for e in entries),
        "bytes": sum(e["bytes"] for e in entries),
    }


def main():
    p = argparse.ArgumentParser(description="Analyze HTTP access logs")
    p.add_argument("file", help="log file or - for stdin")
    p.add_argument("--top", type=int, default=5)
    a = p.parse_args()
    import sys
    lines = sys.stdin if a.file == "-" else open(a.file, encoding="utf-8", errors="replace")
    stats = analyze(lines)
    print(f"Requests: {stats['requests']} | Bytes: {stats['bytes']}")
    print("Status codes:", dict(sorted(stats["statuses"].items())))
    print("Top paths:", stats["paths"].most_common(a.top))
    print("Top IPs:", stats["ips"].most_common(a.top))


if __name__ == "__main__":
    main()
