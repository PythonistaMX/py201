"""Pruebas de humo de las bibliotecas del curso y de un Django mínimo con SQLite."""

import importlib

import django
import pytest
from django.conf import settings


@pytest.mark.parametrize("nombre", ["django", "requests"])
def test_importa_paquete(nombre):
    importlib.import_module(nombre)


def test_django_con_sqlite_en_memoria(monkeypatch):
    monkeypatch.setenv("DJANGO_SECRET_KEY", "solo-para-pruebas")
    if not settings.configured:
        settings.configure(
            SECRET_KEY="solo-para-pruebas",
            INSTALLED_APPS=[
                "django.contrib.contenttypes",
                "django.contrib.auth",
            ],
            DATABASES={
                "default": {
                    "ENGINE": "django.db.backends.sqlite3",
                    "NAME": ":memory:",
                }
            },
        )
        django.setup()
    from django.db import connection

    with connection.cursor() as cursor:
        cursor.execute("SELECT 1")
        assert cursor.fetchone()[0] == 1
