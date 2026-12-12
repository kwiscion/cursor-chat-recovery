"""The messages Cursor sent to the model.

Cursor keeps the raw tool payload on the bubble, but the agent only ever saw
a processed version of it. Those live in the content-addressed agentKv blobs
as OpenAI-style messages and can be joined back to a bubble by toolCallId.
"""
from __future__ import annotations

import json

from cursor_chat_recovery.storage import Storage


def tool_results_seen_by_model(storage_: Storage) -> dict[str, str]:
    """Map toolCallId to the tool result the model actually received."""
    seen: dict[str, str] = {}
    rows = storage_.connection.execute(
        "SELECT value FROM cursorDiskKV WHERE key LIKE 'agentKv:blob:%'"
    ).fetchall()
    for (value,) in rows:
        text = value.decode("utf-8", "replace") if isinstance(value, bytes) else str(value)
        if '"tool-result"' not in text:
            continue
        try:
            data = json.loads(text)
        except json.JSONDecodeError:
            continue
        for message in data if isinstance(data, list) else [data]:
            if not isinstance(message, dict):
                continue
            content = message.get("content")
            if not isinstance(content, list):
                continue
            for part in content:
                if not isinstance(part, dict) or part.get("type") != "tool-result":
                    continue
                call_id = part.get("toolCallId")
                if call_id:
                    seen[str(call_id)] = str(part.get("result") or "")
    return seen
