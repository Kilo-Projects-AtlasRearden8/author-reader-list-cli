STATUS
======

What was built
--------------
A small local-first Python CLI for indie authors to manage a reader email list.
- `reader_list.py` — CLI with `add`, `list`, and `export` commands.
- Storage: local JSON file (`readers.json` by default, configurable with `--storage`).
- Fields per reader: name, email, genre interest, contact date.
- Deduplication: adding a reader with an email already present (case-insensitive) is skipped.
- Validation: `add` rejects invalid/empty emails before writing anything.
- Export: writes all readers to CSV (`name,email,genre,contact_date`).
- Tests: `tests/test_reader_list.py` — 9 tests covering email validation, dedup logic,
  save/load round-trip, missing/empty file handling, CLI add/list/export, and case-insensitive email lookup.
- `LICENSE` — MIT, Copyright (c) 2026 Asdale Dynamics, LLC.
- `README.md` — usage with copy-paste commands, credits Asdale Dynamics, LLC.
- `idea.md` — problem framing with VERDICT: BUILD.

How to run it
-------------
Prerequisites: Python 3 (tested with Python 3.13.5). No packages to install.

```bash
# Add a reader
python3 reader_list.py add --name "Dylan Asdale" --email "dylan@example.com" --genre "Nonfiction" --contact-date "2026-10-01"

# Duplicate email is skipped
python3 reader_list.py add --name "Dup" --email "DYLAN@EXAMPLE.COM" --genre "Sci-Fi" --contact-date "2026-10-02"

# List all readers
python3 reader_list.py list

# Export to CSV
python3 reader_list.py export --output readers.csv

# Custom storage file
python3 reader_list.py --storage my_readers.json add --name "Sam" --email "sam@example.com" --genre "Fantasy" --contact-date "2026-11-01"
```

Run tests:
```bash
python3 -m pytest
```

Verification results
--------------------
- `python3 -m pytest` — 9 passed in 0.03s (offline, no network).
- CLI smoke test: add, duplicate skip, invalid email rejection (exit 1, no file written), list, and CSV export all work.
- Empty/missing/corrupt storage file handled gracefully (returns empty list).
- No stubs, TODOs, or placeholder content in code or docs.
- No .github/workflows files. No secrets, API keys, or personal data in files.
- README commands use `python3` (verified available in this environment).

Known gaps
----------
- No interactive prompts; all input via CLI flags.
- Storage file must be managed by the user (no auto-backup or sync).
- CSV export overwrites the output file if it exists.
- Genre and contact date are free-form strings with no format validation.
