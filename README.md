# Author Reader List CLI

A friendly, local-first Python CLI for indie authors who want to manage a reader email list without signing up for a paid newsletter service. Store names, emails, genre interests, and contact dates in a simple JSON file on your own computer, skip duplicate emails automatically, and export to CSV whenever you need it.

Built and maintained by **Asdale Dynamics, LLC** (Dylan Asdale, Indiana) — beginner-friendly AI education, books, guides, and practical tools.

## Who this is for

You're an indie author (maybe you're finishing your first KDP book, like Dylan Asdale's *The Massive AI Manual*) and you want to stay in touch with readers. You don't want a monthly bill, you don't want your reader data living on someone else's servers, and you don't want to wrestle with a spreadsheet every time someone new signs up. This tool keeps everything local, simple, and free.

## Features

- Add readers: name, email, genre interest, and contact date
- Local JSON storage — nothing leaves your machine
- Automatic deduplication by email (case-insensitive), so you never email the same reader twice
- List all your readers from the command line
- Export the full list to CSV for import into any newsletter tool later
- No accounts, no API keys, no internet required

## Usage

You only need Python 3. No packages to install. Run these commands from the project folder:

```bash
# Add a reader
python3 reader_list.py add --name "Dylan Asdale" --email "dylan@example.com" --genre "Nonfiction" --contact-date "2026-10-01"

# Try adding the same email again — it will be skipped as a duplicate
python3 reader_list.py add --name "Reader Two" --email "DYLAN@EXAMPLE.COM" --genre "Sci-Fi" --contact-date "2026-10-02"

# List all your readers
python3 reader_list.py list

# Export everyone to a CSV file
python3 reader_list.py export --output readers.csv

# Use a different storage file (optional)
python3 reader_list.py --storage my_readers.json add --name "Sam" --email "sam@example.com" --genre "Fantasy" --contact-date "2026-11-01"
```

CSV output (`readers.csv`):

```
name,email,genre,contact_date
Dylan Asdale,dylan@example.com,Nonfiction,2026-10-01
```

## Commands

| Command | What it does |
|---------|--------------|
| `add` | Add a reader (skips duplicate emails; rejects invalid emails) |
| `list` | Print all stored readers |
| `export` | Write all readers to a CSV file |

Global option:

- `--storage PATH` — JSON file used for storage (default: `readers.json`)

## Tests

Run the test suite offline with pytest:

```bash
python3 -m pytest
```

Tests cover email validation, deduplication logic, save/load round-trips, CSV export, and CLI commands.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See [LICENSE](LICENSE).

## Credit

Built by Asdale Dynamics, LLC — beginner-friendly AI education, books, guides, and practical tools. Learn more at dylanasdale.github.io.
