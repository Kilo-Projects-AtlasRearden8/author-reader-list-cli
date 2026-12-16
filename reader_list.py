"""Local-first CLI for indie authors to manage a reader email list."""

import argparse
import csv
import json
import os
import sys
from dataclasses import asdict, dataclass, field
from typing import List


DEFAULT_STORAGE = "readers.json"


def is_valid_email(email: str) -> bool:
    email = email.strip()
    if not email or "@" not in email:
        return False
    local, _, domain = email.partition("@")
    return bool(local) and bool(domain) and "." in domain


@dataclass
class Reader:
    name: str
    email: str
    genre: str
    contact_date: str


@dataclass
class ReaderList:
    readers: List[Reader] = field(default_factory=list)

    def add(self, reader: Reader) -> bool:
        for existing in self.readers:
            if existing.email.lower() == reader.email.lower():
                return False
        self.readers.append(reader)
        return True

    def find_by_email(self, email: str) -> Reader | None:
        for reader in self.readers:
            if reader.email.lower() == email.lower():
                return reader
        return None

    def to_dict(self) -> dict:
        return {"readers": [asdict(reader) for reader in self.readers]}

    @classmethod
    def from_dict(cls, data: dict) -> "ReaderList":
        return cls(
            readers=[
                Reader(
                    name=item["name"],
                    email=item["email"],
                    genre=item.get("genre", ""),
                    contact_date=item.get("contact_date", ""),
                )
                for item in data.get("readers", [])
            ]
        )


def load(path: str) -> ReaderList:
    if not os.path.exists(path):
        return ReaderList()
    try:
        with open(path, "r", encoding="utf-8") as handle:
            data = json.load(handle)
    except (json.JSONDecodeError, ValueError):
        return ReaderList()
    return ReaderList.from_dict(data)


def save(path: str, reader_list: ReaderList) -> None:
    with open(path, "w", encoding="utf-8") as handle:
        json.dump(reader_list.to_dict(), handle, indent=2)


def export_csv(path: str, reader_list: ReaderList) -> None:
    with open(path, "w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["name", "email", "genre", "contact_date"])
        for reader in reader_list.readers:
            writer.writerow(
                [reader.name, reader.email, reader.genre, reader.contact_date]
            )


def cmd_add(args: argparse.Namespace) -> int:
    if not is_valid_email(args.email):
        print(f"Invalid email: {args.email}")
        return 1
    reader_list = load(args.storage)
    reader = Reader(
        name=args.name,
        email=args.email,
        genre=args.genre,
        contact_date=args.contact_date,
    )
    if not reader_list.add(reader):
        print(f"Duplicate email skipped: {args.email}")
        return 1
    save(args.storage, reader_list)
    print(f"Added: {args.name} <{args.email}>")
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    reader_list = load(args.storage)
    if not reader_list.readers:
        print("No readers yet.")
        return 0
    for reader in reader_list.readers:
        print(
            f"{reader.name} | {reader.email} | {reader.genre} | {reader.contact_date}"
        )
    return 0


def cmd_export(args: argparse.Namespace) -> int:
    reader_list = load(args.storage)
    export_csv(args.output, reader_list)
    print(f"Exported {len(reader_list.readers)} readers to {args.output}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Manage a local reader email list (indie authors)."
    )
    parser.add_argument(
        "--storage",
        default=DEFAULT_STORAGE,
        help="JSON storage file path (default: readers.json)",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a reader")
    add_parser.add_argument("--name", required=True)
    add_parser.add_argument("--email", required=True)
    add_parser.add_argument("--genre", default="")
    add_parser.add_argument("--contact-date", default="")
    add_parser.set_defaults(func=cmd_add)

    list_parser = subparsers.add_parser("list", help="List all readers")
    list_parser.set_defaults(func=cmd_list)

    export_parser = subparsers.add_parser("export", help="Export readers to CSV")
    export_parser.add_argument("--output", required=True)
    export_parser.set_defaults(func=cmd_export)

    return parser


def main(argv: List[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
