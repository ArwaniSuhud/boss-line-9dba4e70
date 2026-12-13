# Boss Line: The Overnight Breakthrough

A one-line entry for the make.fun competition
[One Line to Your Boss You'd Never Send](https://make.fun/c/u-jackxyz72-one-line-to-your-boss-you-d-never-send-9dba4e70).

`main.py` (pure Python standard library) writes the line to
`/output/entry.txt` — or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
environment variable is set — as UTF-8 text within the 200-character limit,
with mode `0644`.

Run it locally:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/boss-line-out python3 -P -s main.py
cat /tmp/boss-line-out/entry.txt
```

Licensed under the MIT License; see `LICENSE`.
