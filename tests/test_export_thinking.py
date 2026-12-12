from datetime import datetime, timezone

from cursor_chat_recovery import operations
from cursor_chat_recovery.model import Bubble, ChatDetail, ChatHeader


def _chat_with_thinking() -> ChatDetail:
    header = ChatHeader(
        composer_id="c1",
        name="带思考的会话",
        created_at=datetime(2026, 1, 1, tzinfo=timezone.utc),
        last_updated_at=None,
        workspace_id="ws1",
        subtitle=None,
        bubble_count_hint=1,
        raw={},
    )
    bubble = Bubble(
        bubble_id="b1",
        role="assistant",
        text="结论是这样。",
        created_at=datetime(2026, 1, 1, tzinfo=timezone.utc),
        raw={},
        thinking_summary="**Investigating**\n\n先看目录结构。",
    )
    return ChatDetail(header=header, bubbles=[bubble], composer_data_raw={})


def test_markdown_export_includes_thinking_summary():
    md = operations.export_chat(_chat_with_thinking())
    assert "Thinking summary" in md
    assert "Investigating" in md
    assert "结论是这样。" in md


def test_json_export_includes_thinking_summary():
    import json

    data = json.loads(operations.export_chat(_chat_with_thinking(), fmt="json"))
    assert data["bubbles"][0]["thinking_summary"].startswith("**Investigating**")


def test_thinking_summary_is_parsed_from_bubble_raw():
    # Cursor writes the summary as a JSON string in most builds.
    bubble = operations._parse_bubble(
        "bubbleId:c1:b1",
        {"bubbleId": "b1", "type": 2, "text": "hi", "thinking": {"text": "摘要"}},
    )
    assert bubble.thinking_summary == "摘要"


def test_thinking_summary_is_parsed_from_json_string():
    bubble = operations._parse_bubble(
        "bubbleId:c1:b1",
        {"bubbleId": "b1", "type": 2, "text": "hi", "thinking": '{"text": "摘要2"}'},
    )
    assert bubble.thinking_summary == "摘要2"
