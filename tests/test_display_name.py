from cursor_chat_recovery import operations


def test_display_name_decodes_percent_encoded_path():
    ident = operations.WorkspaceIdentifier(
        id="ws-1",
        uri="file:///d%3A/Projects/%E8%80%B6%E7%A8%A3%E5%8A%A0%E5%A3%B3",
        scheme="file",
        is_remote=False,
        remote_host=None,
        config_path=None,
    )
    assert operations._display_name(ident) == "耶稣加壳"


def test_display_uri_decodes_path():
    assert operations.display_uri("file:///d%3A/Projects/x") == "file:///d:/Projects/x"
    assert operations.display_uri(None) == ""
