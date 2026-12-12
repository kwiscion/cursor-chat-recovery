from pathlib import Path

import pytest

FIXTURES_DIR = Path(__file__).parent / "fixtures"


@pytest.fixture(autouse=True)
def default_language():
    """界面文案在既有测试里按英文断言，这里统一钉住语言。"""
    from cursor_chat_recovery import i18n

    i18n.set_language("en")
    yield
    i18n.set_language("en")


@pytest.fixture
def minimal_db() -> Path:
    return FIXTURES_DIR / "globalStorage_minimal.vscdb"


@pytest.fixture
def table_db() -> Path:
    return FIXTURES_DIR / "globalStorage_table_mode.vscdb"


@pytest.fixture
def drift_db() -> Path:
    return FIXTURES_DIR / "globalStorage_schema_drift.vscdb"


@pytest.fixture
def corrupt_db() -> Path:
    return FIXTURES_DIR / "globalStorage_corrupt.vscdb"


@pytest.fixture
def workspace_storage_dir() -> Path:
    return FIXTURES_DIR / "workspaceStorage"
