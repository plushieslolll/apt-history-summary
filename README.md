# apt-history-summary

Summarize Debian and Ubuntu package changes from APT history logs.

Read /var/log/apt/history.log on stdin. Lists recorded actions, including any in incomplete transactions.

## Try it

Requires Python 3.10+ with no third-party packages. Run from the downloaded repository.

```sh
python3 apt-history-summary.py < example.txt
```

```text
2026-01-01  12:00:00 Upgrade 2 foo bar
```

Replace example.txt with your own input or pipe text to the script.

## JSON Lines

Write package actions and package lists as newline-delimited JSON for use in scripts. The default text output stays unchanged.

```sh
python3 apt-history-summary.py --jsonl < example.txt
```

First output record

```json
{"date": "2026-01-01  12:00:00", "action": "Upgrade", "packages": ["foo", "bar"]}
```

## Test

Run `python3 test_cli.py` to check the command line examples.
