#!/usr/bin/env python3
"""Summarize Debian and Ubuntu package changes from APT history logs"""
import sys
import re

if sys.argv[1:] in (["-h"], ["--help"]):
    print("Usage: python3 apt-history-summary.py < history.log")
    print(__doc__)
    print('Read /var/log/apt/history.log on stdin. Lists recorded actions, including any in incomplete transactions.')
    print('Example: python3 apt-history-summary.py < example.txt')
    sys.exit(0)

date = 'unknown'
for row in sys.stdin:
    key, _, text = row.partition(':')
    if key == 'End-Date':
        date = 'unknown'
    if key == 'Start-Date':
        date = text.strip() or 'unknown'
    if key in {'Install','Upgrade','Remove','Purge','Downgrade'}:
        packages = re.findall(r'(?:^|, )([a-z0-9+.-]+)(?::[\w-]+)? \(',text.strip())
        print(date,key,len(packages),*packages)
