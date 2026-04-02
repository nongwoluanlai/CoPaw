from copaw.app.routers.providers import (
    CreateCustomProviderRequest,
    ProviderConfigRequest,
)
from copaw.providers.store import _normalize_chat_model_name


def test_store_accepts_responses_chat_model_name() -> None:
    normalized = _normalize_chat_model_name("OpenAIResponsesChatModel")
    assert normalized == "OpenAIResponsesChatModel"


def test_router_accepts_responses_chat_model_name() -> None:
    payload = ProviderConfigRequest(
        chat_model="OpenAIResponsesChatModel",
    )
    assert payload.chat_model == "OpenAIResponsesChatModel"


def test_create_custom_provider_accepts_responses_chat_model_name() -> None:
    payload = CreateCustomProviderRequest(
        id="custom",
        name="Custom Provider",
        chat_model="OpenAIResponsesChatModel",
    )
    assert payload.chat_model == "OpenAIResponsesChatModel"
