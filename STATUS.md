STATUS
======

What was built
--------------
A small local-first Python CLI for indie authors to manage a reader email list.
- `reader_list.py` — CLI with `add`, `list`, and `export` commands.
- Storage: local JSON file (`readers.json` by default, configurable with `--storage`).
- Fields per reader: name, email, genre interest, contact date.
- Deduplication: adding a reader with an email already present (case-insensitive) is skipped.
- Export: writes all readers to CSV (`name,email,genre,contact_date`).
- Tests: `tests/test_reader_list.py` — 7 tests covering dedup logic, save/load round-trip,
  missing file handling, CLI add/list/export, and case-insensitive email lookup.
- `LICENSE` — MIT, Copyright (c) 2026 Asdale Dynamics, LLC.
- `README.md` — usage with copy-paste commands, credits Asdale Dynamics, LLC.
- `idea.md` — problem framing with VERDICT: BUILD.

How to run it
-------------
Prerequisites: Python 3 (tested with Python 3.13.5). No packages to install.

```bash
# Add a reader
python3 reader_list.py add --name "Dylan Asdale" --email "dylan@example.com" --genre "Nonfiction" --contact-date "2026-10-01"

# List all readers
python3 reader_list.py list

# Export to CSV
python3 reader_list.py export --output readers.csv

# Custom storage file
python3 reader_list.py --storage my_readers.json add --name "Sam" --email "sam@example.com" --genre "Fantasy" --contact-date "2026-11-01"
```

Verification results
--------------------
- `python3 -m pytest` — 7 passed in 0.03s (offline, no network).
- CLI smoke test: add (including duplicate skip), list, and CSV export all work.
- No stubs, TODOs, or placeholder content in code or docs.
- No .github/workflows files. No secrets, API keys, or personal data in files.

Known gaps
----------
- No interactive prompts; all input via CLI flags.
- Storage file must be managed by the user (no auto-backup or sync).
- CSV export overwrites the output file if it exists.
- Contact date and genre are free-form strings with no validation.
