from cursor_chat_recovery import i18n


def test_tr_falls_back_to_english():
    i18n.set_language("en")
    assert i18n.tr("[enter] open") == "[enter] open"


def test_tr_translates_and_formats():
    i18n.set_language("zh-CN")
    assert i18n.tr("Workspaces") == "工作区"
    assert i18n.tr("{n} selected", n=3) == "已选 3 项"


def test_unknown_string_stays_english():
    i18n.set_language("zh-CN")
    assert i18n.tr("a string nobody translated") == "a string nobody translated"


def test_language_override(monkeypatch):
    i18n.set_language(None)
    monkeypatch.setenv("CCR_LANG", "zh_CN")
    i18n.reset_detection_cache()
    assert i18n.detect_language() == "zh-CN"
    monkeypatch.setenv("CCR_LANG", "en_US.UTF-8")
    i18n.reset_detection_cache()
    assert i18n.detect_language() == "en"
    i18n.reset_detection_cache()


def test_display_width_counts_cjk_as_two():
    assert i18n.display_width("abc") == 3
    assert i18n.display_width("工作区") == 6


def test_pad_aligns_by_display_width():
    assert i18n.pad("工作区", 10) == "工作区    "
    assert i18n.pad("ok", 6, ">") == "    ok"


def test_truncate_display():
    assert i18n.truncate_display("abcdef", 4) == "abc…"
    assert i18n.truncate_display("工作区列表", 6) == "工作…"


def test_workspaces_screen_renders_chinese(minimal_db, workspace_storage_dir):
    from cursor_chat_recovery.tui.app import AppState
    from cursor_chat_recovery.tui.screen_workspaces import WorkspacesScreen

    i18n.set_language("zh-CN")
    state = AppState(readonly=True, global_db=minimal_db,
                     workspace_storage=workspace_storage_dir, workspaces_config=None)
    screen = WorkspacesScreen(state)
    text = "".join(t for _, t in screen.render())
    assert screen.title() == "工作区"
    assert "最近活跃" in text
    assert "会话数" in text
    assert screen.footer_hints() == "[enter] 打开  [s] 排序  [/] 筛选  [↑/↓] 移动"


def test_chats_and_messages_render_chinese(minimal_db, workspace_storage_dir):
    from cursor_chat_recovery import operations, storage
    from cursor_chat_recovery.tui.app import AppState
    from cursor_chat_recovery.tui.screen_chats import ChatsScreen
    from cursor_chat_recovery.tui.screen_messages import MessagesScreen

    i18n.set_language("zh-CN")
    state = AppState(readonly=True, global_db=minimal_db,
                     workspace_storage=workspace_storage_dir, workspaces_config=None)
    with storage.Storage.open_readonly(minimal_db) as s:
        ws = next(
            w for w in operations.list_workspaces(s, workspace_storage_dir)
            if w.identifier.id == "ws-alpha"
        )
    chats = ChatsScreen(state, ws)
    assert "日期" in "".join(t for _, t in chats.render())

    messages = MessagesScreen(state, "c-alpha-1")
    text = "".join(t for _, t in messages.render())
    assert "用户" in text


def test_help_screen_renders_chinese(minimal_db, workspace_storage_dir):
    from cursor_chat_recovery.tui.app import AppState
    from cursor_chat_recovery.tui.dialogs import HelpScreen

    i18n.set_language("zh-CN")
    state = AppState(readonly=True, global_db=minimal_db,
                     workspace_storage=workspace_storage_dir, workspaces_config=None)
    text = "".join(t for _, t in HelpScreen(state).render())
    assert "打开本帮助" in text
    assert "移动" in text
