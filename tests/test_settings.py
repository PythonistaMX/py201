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


def test_src24_marcador_no_se_usa_como_clave(monkeypatch):
    """Sin DJANGO_SECRET_KEY, el marcador de secreto.txt no se convierte en SECRET_KEY."""
    monkeypatch.delenv("DJANGO_SECRET_KEY", raising=False)
    ruta = REPOSITORIO / "src" / "24" / "settings.py"
    spec = importlib.util.spec_from_file_location("settings_24_marcador", ruta)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    assert mod.SECRET_KEY == "dev-only-not-a-secret"
    assert mod._clave_desde_archivo(ruta.parent / "secreto.txt") is None


def test_src24_archivo_local_es_respaldo(tmp_path):
    """Un archivo local con un valor propio (no el marcador) sí sirve de respaldo."""
    archivo = tmp_path / "secreto.txt"
    archivo.write_text("# comentario\nclave-local-de-prueba\n", encoding="utf-8")
    ruta = REPOSITORIO / "src" / "24" / "settings.py"
    spec = importlib.util.spec_from_file_location("settings_24_helpers", ruta)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    assert mod._clave_desde_archivo(archivo) == "clave-local-de-prueba"


def test_src24_carga_dotenv_sin_pisar_entorno(tmp_path, monkeypatch):
    """El .env rellena DJANGO_SECRET_KEY solo si aún no está en el entorno."""
    env = tmp_path / ".env"
    env.write_text("DJANGO_SECRET_KEY=desde-dotenv\n", encoding="utf-8")
    ruta = REPOSITORIO / "src" / "24" / "settings.py"
    spec = importlib.util.spec_from_file_location("settings_24_dotenv", ruta)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    monkeypatch.delenv("DJANGO_SECRET_KEY", raising=False)
    mod._cargar_archivo_env(env)
    assert os.environ["DJANGO_SECRET_KEY"] == "desde-dotenv"
    monkeypatch.setenv("DJANGO_SECRET_KEY", "ya-estaba")
    env.write_text("DJANGO_SECRET_KEY=no-debe-usarse\n", encoding="utf-8")
    mod._cargar_archivo_env(env)
    assert os.environ["DJANGO_SECRET_KEY"] == "ya-estaba"
