from datetime import datetime, timezone

from cursor_chat_recovery import operations
from cursor_chat_recovery.model import Bubble, ChatDetail, ChatHeader


def _chat_with_tool_call() -> ChatDetail:
    header = ChatHeader(
        composer_id="c2",
        name="带工具的会话",
        created_at=datetime(2026, 1, 1, tzinfo=timezone.utc),
        last_updated_at=None,
        workspace_id="ws1",
        subtitle=None,
        bubble_count_hint=1,
        raw={},
    )
    bubble = Bubble(
        bubble_id="b2",
        role="assistant",
        text="",
        created_at=datetime(2026, 1, 1, tzinfo=timezone.utc),
        raw={},
        tool_call={
            "toolCallId": "0_tool_abc",
            "name": "read_file_v2",
            "status": "completed",
            "params": '{"path": "main.py"}',
            "result": '{"content": "print(1)"}',
        },
    )
    return ChatDetail(header=header, bubbles=[bubble], composer_data_raw={})


def test_markdown_export_includes_tool_call_and_result():
    md = operations.export_chat(_chat_with_tool_call())
    assert "Tool call: read_file_v2" in md
    assert "main.py" in md
    assert "print(1)" in md


def test_timestamps_can_be_dropped():
    with_ts = operations.export_chat(_chat_with_tool_call())
    without = operations.export_chat(_chat_with_tool_call(), include_timestamps=False)
    assert "_2026-01-01" in with_ts
    assert "_2026-01-01" not in without


def test_tool_call_is_parsed_from_bubble_raw():
    bubble = operations._parse_bubble(
        "bubbleId:c2:b2",
        {"bubbleId": "b2", "type": 2, "toolFormerData": {"name": "list_dir_v2"}},
    )
    assert bubble.tool_call is not None
    assert bubble.tool_call["name"] == "list_dir_v2"
