# Author Reader List CLI

A tiny, local-first Python CLI for indie authors who want to manage a reader email list without paying for a newsletter service. Store names, emails, genre interests, and contact dates in a local JSON file, deduplicate by email automatically, and export to CSV whenever you need it.

Built and maintained by **Asdale Dynamics, LLC** (Dylan Asdale, Indiana).

## Features

- Add readers: name, email, genre interest, contact date
- Local JSON storage — nothing leaves your machine
- Automatic deduplication by email (case-insensitive)
- List all readers from the command line
- Export the full list to CSV for import into any newsletter tool
- No accounts, no API keys, no internet required

## Usage

Install nothing beyond Python 3. Run from the project folder:

```bash
# Add a reader
python reader_list.py add --name "Dylan Asdale" --email "dylan@example.com" --genre "Nonfiction" --contact-date "2026-10-01"

# Add another reader (duplicate email is skipped)
python reader_list.py add --name "Reader Two" --email "dylan@example.com" --genre "Sci-Fi" --contact-date "2026-10-02"

# List all readers
python reader_list.py list

# Export to CSV
python reader_list.py export --output readers.csv

# Use a different storage file
python reader_list.py --storage my_readers.json add --name "Sam" --email "sam@example.com" --genre "Fantasy" --contact-date "2026-11-01"
```

CSV output (`readers.csv`):

```
name,email,genre,contact_date
Dylan Asdale,dylan@example.com,Nonfiction,2026-10-01
```

## Commands

| Command | Purpose |
|---------|---------|
| `add` | Add a reader (skips duplicate emails) |
| `list` | Print all stored readers |
| `export` | Write all readers to a CSV file |

Global option:

- `--storage PATH` — JSON file used for storage (default: `readers.json`)

## Tests

Run the test suite offline with pytest:

```bash
python -m pytest
```

Tests cover deduplication logic, save/load round-trips, CSV export, and CLI commands.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See [LICENSE](LICENSE).

## Credit

Built by Asdale Dynamics, LLC — beginner-friendly AI education, books, guides, and practical tools. Learn more at dylanasdale.github.io.
