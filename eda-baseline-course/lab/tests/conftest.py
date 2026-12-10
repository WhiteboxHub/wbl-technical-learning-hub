"""Pytest fixtures for FinPulse EDA-to-Baseline lab."""

import pytest
from fastapi.testclient import TestClient

from eda_lab.server import app


@pytest.fixture(autouse=True)
def isolated_artifacts(tmp_path, monkeypatch):
    monkeypatch.setenv("ARTIFACTS_DIR", str(tmp_path))
    monkeypatch.delenv("FAULT_MODE", raising=False)
    yield tmp_path


@pytest.fixture()
def client():
    with TestClient(app) as c:
        yield c

