import shutil
import sqlite3


def _copy_without(tmp_path, source, drop_keys, add_version_key=False):
    """Copy a fixture and reshape ItemTable the way a newer Cursor build does."""
    work = tmp_path / "state.vscdb"
    shutil.copy(source, work)
    con = sqlite3.connect(work)
    for key in drop_keys:
        con.execute("DELETE FROM ItemTable WHERE key=?", (key,))
    if add_version_key:
        con.execute(
            "INSERT INTO ItemTable (key, value) VALUES (?, ?)",
            ("composer.composerHeaders.version", "1796960814446-53"),
        )
    con.commit()
    con.close()
    return work


def test_new_build_without_gate_key_uses_the_typed_table(table_db, tmp_path):
    from cursor_chat_recovery import schema, storage

    work = _copy_without(
        tmp_path,
        table_db,
        ["composer.composerHeaders.tableGateEnabled", "composer.composerHeaders"],
        add_version_key=True,
    )
    with storage.Storage.open_readonly(work) as s:
        assert s.header_table_mode() is True
        report = schema.detect_mismatch(s.connection)
        headers = s.read_headers()
    assert report.ok, report.missing
    assert report.samples["header_source"] == "table"
    assert len(headers["allComposers"]) == 3


def test_blob_still_wins_when_only_the_gate_key_is_missing(table_db, tmp_path):
    from cursor_chat_recovery import storage

    work = _copy_without(
        tmp_path, table_db, ["composer.composerHeaders.tableGateEnabled"]
    )
    with storage.Storage.open_readonly(work) as s:
        assert s.header_table_mode() is False
