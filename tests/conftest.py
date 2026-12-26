import pytest

import agent


@pytest.fixture(autouse=True)
def _temporary_profile(tmp_path, monkeypatch):
    """Keep test runs from writing to the user's saved tastes."""
    monkeypatch.setattr(agent, "PROFILE_PATH", str(tmp_path / "style_profile.json"))
