"""Minimal i18n layer for the TUI.

The English source string is the catalog key. A missing translation therefore
degrades to English instead of raising, and adding a new string needs no key
registry anywhere else.
"""
from __future__ import annotations

import os
import sys
import unicodedata
from typing import Any

DEFAULT_LANGUAGE = "en"
LANGUAGES = ("en", "zh-CN")

ENV_VAR = "CCR_LANG"

_override: str | None = None
_detected: str | None = None
_catalogs: dict[str, dict[str, str]] = {}


def _normalize(code: str | None) -> str | None:
    if not code:
        return None
    c = code.strip().replace("_", "-").lower()
    if c.startswith("zh"):
        # 简繁暂不区分，先按简体走
        return "zh-CN"
    if c.startswith("en"):
        return "en"
    return None


def _windows_ui_language() -> str | None:
    try:
        import ctypes

        lcid = ctypes.windll.kernel32.GetUserDefaultUILanguage()
    except Exception:
        return None
    primary = lcid & 0x3FF
    if primary == 0x04:
        return "zh-CN"
    if primary == 0x09:
        return "en"
    return None


def detect_language() -> str:
    """Resolve the language from env vars, then from the OS UI language."""
    global _detected
    if _detected is not None:
        return _detected
    _detected = _detect_language()
    return _detected


def _detect_language() -> str:
    for var in (ENV_VAR, "LC_ALL", "LC_MESSAGES", "LANG"):
        lang = _normalize(os.environ.get(var))
        if lang is not None:
            return lang
    if sys.platform == "win32":
        lang = _normalize(_windows_ui_language())
        if lang is not None:
            return lang
    return DEFAULT_LANGUAGE


def reset_detection_cache() -> None:
    """Forget the cached auto-detection result."""
    global _detected
    _detected = None


def _catalog(language: str) -> dict[str, str]:
    cached = _catalogs.get(language)
    if cached is not None:
        return cached
    if language == "zh-CN":
        from cursor_chat_recovery.locales import zh_cn

        catalog: dict[str, str] = zh_cn.MESSAGES
    else:
        catalog = {}
    _catalogs[language] = catalog
    return catalog


def set_language(code: str | None) -> str | None:
    """Pin the UI language; None restores auto-detection."""
    global _override
    _override = _normalize(code)
    return _override


def get_language() -> str:
    return _override or detect_language()


def tr(message: str, /, **kwargs: Any) -> str:
    text = _catalog(get_language()).get(message, message)
    if kwargs:
        return text.format(**kwargs)
    return text


def estimate_tokens(text: str) -> int:
    """Rough token count: CJK is denser than latin/code, so count them apart."""
    cjk = sum(1 for ch in text if "\u4e00" <= ch <= "\u9fff")
    return int(cjk / 1.5 + (len(text) - cjk) / 3.6)


def char_width(ch: str) -> int:
    if unicodedata.combining(ch):
        return 0
    return 2 if unicodedata.east_asian_width(ch) in ("W", "F") else 1


def display_width(text: str) -> int:
    """Terminal columns a string occupies; CJK glyphs count as two."""
    return sum(char_width(c) for c in text)


def truncate_display(text: str, width: int) -> str:
    if display_width(text) <= width:
        return text
    out: list[str] = []
    used = 0
    for ch in text:
        w = char_width(ch)
        if used + w > width - 1:
            break
        out.append(ch)
        used += w
    return "".join(out) + "…"


def pad(text: str, width: int, align: str = "<") -> str:
    """Pad to a display width, not a character count."""
    if display_width(text) > width:
        text = truncate_display(text, width)
    fill = max(0, width - display_width(text))
    if align == ">":
        return " " * fill + text
    if align == "^":
        left = fill // 2
        return " " * left + text + " " * (fill - left)
    return text + " " * fill
