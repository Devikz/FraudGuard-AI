from app.core.config import Settings, get_settings


def test_langsmith_endpoint_normalizes_web_url() -> None:
    get_settings.cache_clear()
    settings = Settings.model_validate(
        {
            "LANGSMITH_ENDPOINT": "https://smith.langchain.com",
            "LANGSMITH_API_KEY": "test-key",
        }
    )
    assert settings.langsmith_endpoint == "https://api.smith.langchain.com"
