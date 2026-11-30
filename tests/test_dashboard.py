"""Optional dashboard smoke tests; install .[dev,dashboard] to execute."""
from pathlib import Path

import pytest

pytest.importorskip("streamlit")
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]


def test_dashboard_renders_both_market_datasets():
    app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=30).run()
    assert not app.exception, [str(error) for error in app.exception]
    app.radio[0].set_value("Template (empty)").run()
    assert not app.exception, [str(error) for error in app.exception]