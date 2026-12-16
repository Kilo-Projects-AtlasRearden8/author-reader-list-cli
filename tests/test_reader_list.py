import os
import tempfile

from reader_list import (
    Reader,
    ReaderList,
    cmd_add,
    cmd_export,
    cmd_list,
    is_valid_email,
    load,
    save,
)


def _tmp_storage():
    fd, path = tempfile.mkstemp(suffix=".json")
    os.close(fd)
    return path


def test_add_and_dedup_by_email():
    path = _tmp_storage()
    try:
        reader_list = ReaderList()
        assert reader_list.add(Reader("Ada", "ada@example.com", "Sci-Fi", "2026-01-01"))
        assert not reader_list.add(Reader("Ada Dup", "ADA@example.com", "Sci-Fi", "2026-01-02"))
        assert len(reader_list.readers) == 1
    finally:
        os.unlink(path)


def test_save_and_load_roundtrip():
    path = _tmp_storage()
    try:
        reader_list = ReaderList()
        reader_list.add(Reader("Boris", "boris@example.com", "Fantasy", "2026-02-01"))
        save(path, reader_list)
        loaded = load(path)
        assert len(loaded.readers) == 1
        assert loaded.readers[0].name == "Boris"
        assert loaded.readers[0].email == "boris@example.com"
    finally:
        os.unlink(path)


def test_load_missing_file_returns_empty():
    reader_list = load("/tmp/does-not-exist-reader-list-12345.json")
    assert reader_list.readers == []


def test_cmd_add_duplicate_returns_nonzero(capsys):
    path = _tmp_storage()
    try:
        reader_list = ReaderList()
        reader_list.add(Reader("Cora", "cora@example.com", "Mystery", "2026-03-01"))
        save(path, reader_list)

        import argparse

        args = argparse.Namespace(
            storage=path,
            name="Cora Copy",
            email="cora@example.com",
            genre="Mystery",
            contact_date="",
        )
        code = cmd_add(args)
        captured = capsys.readouterr()
        assert code == 1
        assert "Duplicate email skipped" in captured.out
        assert len(load(path).readers) == 1
    finally:
        os.unlink(path)


def test_cmd_export_writes_csv():
    path = _tmp_storage()
    out = _tmp_storage().replace(".json", ".csv")
    try:
        reader_list = ReaderList()
        reader_list.add(Reader("Dina", "dina@example.com", "Romance", "2026-04-01"))
        save(path, reader_list)

        import argparse

        args = argparse.Namespace(storage=path, output=out)
        code = cmd_export(args)
        assert code == 0

        with open(out, "r", encoding="utf-8") as handle:
            lines = handle.read().strip().splitlines()
        assert lines[0] == "name,email,genre,contact_date"
        assert "Dina,dina@example.com,Romance,2026-04-01" in lines
    finally:
        for p in (path, out):
            if os.path.exists(p):
                os.unlink(p)


def test_find_by_email_case_insensitive():
    reader_list = ReaderList()
    reader_list.add(Reader("Elsa", "elsa@example.com", "Thriller", "2026-05-01"))
    found = reader_list.find_by_email("ELSA@EXAMPLE.COM")
    assert found is not None
    assert found.name == "Elsa"
    assert reader_list.find_by_email("nope@example.com") is None


def test_list_outputs_readers(capsys):
    path = _tmp_storage()
    try:
        reader_list = ReaderList()
        reader_list.add(Reader("Finn", "finn@example.com", "Nonfiction", "2026-06-01"))
        save(path, reader_list)

        import argparse

        args = argparse.Namespace(storage=path)
        code = cmd_list(args)
        assert code == 0
        captured = capsys.readouterr()
        assert "Finn" in captured.out
        assert "finn@example.com" in captured.out
    finally:
        os.unlink(path)


def test_is_valid_email():
    assert is_valid_email("ada@example.com")
    assert is_valid_email("Ada.Name@Example.Co")
    assert not is_valid_email("")
    assert not is_valid_email("not-an-email")
    assert not is_valid_email("@example.com")
    assert not is_valid_email("ada@")
    assert not is_valid_email("ada@example")


def test_cmd_add_rejects_invalid_email(capsys):
    path = _tmp_storage()
    try:
        import argparse

        args = argparse.Namespace(
            storage=path,
            name="Bad",
            email="not-an-email",
            genre="",
            contact_date="",
        )
        code = cmd_add(args)
        captured = capsys.readouterr()
        assert code == 1
        assert "Invalid email" in captured.out
        assert len(load(path).readers) == 0
    finally:
        if os.path.exists(path):
            os.unlink(path)
