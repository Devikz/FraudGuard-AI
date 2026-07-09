from unittest.mock import MagicMock, patch
from uuid import UUID

import pytest

from app.core.config import get_settings
from app.services.tracing_service import TracingService


@pytest.fixture(autouse=True)
def clear_settings_cache() -> None:
    get_settings.cache_clear()


def _mock_settings(**overrides: object) -> MagicMock:
    settings = MagicMock()
    settings.langsmith_configured = overrides.get("langsmith_configured", False)
    settings.langsmith_api_key = overrides.get("langsmith_api_key")
    settings.langsmith_endpoint = overrides.get(
        "langsmith_endpoint", "https://api.smith.langchain.com"
    )
    settings.langsmith_project = overrides.get("langsmith_project", "FraudGuard-AI")
    return settings


@patch("app.services.tracing_service.get_settings")
def test_fallback_trace_when_langsmith_key_blank(mock_get_settings: MagicMock) -> None:
    mock_get_settings.return_value = _mock_settings(langsmith_configured=False)
    service = TracingService()
    session = service.start_investigation("txn_demo")

    assert session.trace_id.startswith("demo-investigation-")
    assert session._configured is False


@patch("app.services.tracing_service.get_settings")
def test_start_trace_fallback_prefix(mock_get_settings: MagicMock) -> None:
    mock_get_settings.return_value = _mock_settings(langsmith_configured=False)
    service = TracingService()
    trace_id = service.start_trace("investigation")
    assert trace_id.startswith("demo-investigation-")


@patch("langsmith.run_trees.RunTree")
@patch("langsmith.Client")
@patch("app.services.tracing_service.get_settings")
def test_configured_mode_creates_langsmith_run(
    mock_get_settings: MagicMock,
    mock_client_cls: MagicMock,
    mock_run_tree_cls: MagicMock,
) -> None:
    mock_get_settings.return_value = _mock_settings(
        langsmith_configured=True,
        langsmith_api_key="test-key",
    )

    mock_client = MagicMock()
    mock_client_cls.return_value = mock_client

    mock_parent = MagicMock()
    mock_parent.id = UUID("12345678-1234-5678-1234-567812345678")
    mock_child = MagicMock()
    mock_parent.create_child.return_value = mock_child
    mock_run_tree_cls.return_value = mock_parent

    service = TracingService()
    session = service.start_investigation("txn_live")

    assert session.trace_id == "12345678-1234-5678-1234-567812345678"
    assert session._configured is True
    mock_client_cls.assert_called_once_with(
        api_key="test-key",
        api_url="https://api.smith.langchain.com",
        auto_batch_tracing=False,
    )
    mock_run_tree_cls.assert_called_once()
    mock_parent.add_metadata.assert_called_once_with({"transaction_id": "txn_live"})
    mock_parent.post.assert_called_once()

    with session.step("fraud_scoring", "tool", inputs={"transaction_id": "txn_live"}) as finish:
        finish(outputs={"risk_level": "high"})

    mock_parent.create_child.assert_called_once()
    mock_child.post.assert_called_once()
    mock_child.end.assert_called_once()
    mock_child.patch.assert_called_once()

    session.finish(
        metadata={"transaction_id": "txn_live", "risk_level": "high"},
        outputs={"recommendation": "block"},
    )
    mock_parent.end.assert_called_once()
    mock_parent.patch.assert_called_once()


@patch("langsmith.run_trees.RunTree", side_effect=RuntimeError("langsmith unavailable"))
@patch("langsmith.Client")
@patch("app.services.tracing_service.get_settings")
def test_configured_mode_falls_back_on_client_error(
    mock_get_settings: MagicMock,
    mock_client_cls: MagicMock,
    mock_run_tree_cls: MagicMock,
) -> None:
    mock_get_settings.return_value = _mock_settings(
        langsmith_configured=True,
        langsmith_api_key="test-key",
    )

    service = TracingService()
    session = service.start_investigation("txn_fallback")

    assert session.trace_id.startswith("demo-investigation-")
    assert session._configured is False
