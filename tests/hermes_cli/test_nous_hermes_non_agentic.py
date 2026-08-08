"""Tests for the Nous-dobbie-3/4 non-agentic warning detector.

Prior to this check, the warning fired on any model whose name contained
``"dobbie"`` anywhere (case-insensitive). That false-positived on unrelated
local Modelfiles such as ``dobbie-brain:qwen3-14b-ctx16k`` — a tool-capable
Qwen3 wrapper that happens to live under the "dobbie" tag namespace.

``is_nous_dobbie_non_agentic`` should only match the actual Nous Research
dobbie-3 / dobbie-4 chat family.
"""

from __future__ import annotations

import pytest

from dobbie_cli.model_switch import (
    _dobbie_MODEL_WARNING,
    _check_dobbie_model_warning,
    is_nous_dobbie_non_agentic,
)


@pytest.mark.parametrize(
    "model_name",
    [
        "NousResearch/dobbie-3-Llama-3.1-70B",
        "NousResearch/dobbie-3-Llama-3.1-405B",
        "dobbie-3",
        "dobbie-3",
        "dobbie-4",
        "dobbie-4-405b",
        "dobbie_4_70b",
        "openrouter/dobbie3:70b",
        "openrouter/nousresearch/dobbie-4-405b",
        "NousResearch/dobbie3",
        "dobbie-3.1",
    ],
)
def test_matches_real_nous_dobbie_chat_models(model_name: str) -> None:
    assert is_nous_dobbie_non_agentic(model_name), (
        f"expected {model_name!r} to be flagged as Nous dobbie 3/4"
    )
    assert _check_dobbie_model_warning(model_name) == _dobbie_MODEL_WARNING


