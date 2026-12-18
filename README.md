# eda-workflow-automation

A command-line tool that summarizes aggregated engineering regression logs.

Input is CSV with columns run_id,stage,status,duration_seconds.
It validates records, groups by stage, counts pass/fail/skip, and reports total duration.

```sh
python3 tool.py example.csv
```

Exit status 1 indicates at least one failing record. Invalid input is rejected.

## Development

Python 3.9+. Run `python3 -m unittest discover -s tests -v`.

This is a newly developed independent portfolio example using synthetic engineering data.
