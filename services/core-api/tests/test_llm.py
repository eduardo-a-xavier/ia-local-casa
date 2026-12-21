import asyncio

import pytest

from app.llm.client import OllamaClient
from app.llm.tools import TOOL_REGISTRY, is_allowed


def test_only_registered_tools_are_allowed():
    assert is_allowed("turn_on_light")
    assert is_allowed("turn_off_light")
    assert not is_allowed("unlock_front_door")
    assert not is_allowed("")


def test_registry_keys_match_tool_names():
    assert all(name == tool.name for name, tool in TOOL_REGISTRY.items())


def test_ollama_client_fails_explicitly_until_phase_1():
    with pytest.raises(NotImplementedError):
        asyncio.run(OllamaClient().chat([{"role": "user", "content": "olá"}]))
