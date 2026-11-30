"""Las pruebas no dependen de un archivo .env real."""

import pytest


@pytest.fixture(autouse=True)
def clave_de_prueba(monkeypatch):
    monkeypatch.setenv("DJANGO_SECRET_KEY", "solo-para-pruebas")
