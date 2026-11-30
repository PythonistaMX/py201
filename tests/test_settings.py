"""Las muestras leen la clave y la contraseña desde el entorno."""

import importlib.util
import os
from pathlib import Path

import pytest

REPOSITORIO = Path(__file__).resolve().parents[1]
SETTINGS = sorted((REPOSITORIO / "src").glob("*/settings.py"))


@pytest.mark.parametrize("ruta", SETTINGS, ids=lambda p: p.parent.name)
def test_secret_key_desde_entorno(ruta, monkeypatch):
    monkeypatch.setenv("DJANGO_SECRET_KEY", "from-env-test")
    monkeypatch.setenv("MYSQL_PASSWORD", "from-env-mysql")
    modulo = f"settings_{ruta.parent.name}"
    spec = importlib.util.spec_from_file_location(modulo, ruta)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    assert mod.SECRET_KEY == "from-env-test"
    default = getattr(mod, "DATABASES", {}).get("pythonista")
    if default is not None and "PASSWORD" in default:
        assert default["PASSWORD"] == "from-env-mysql"
