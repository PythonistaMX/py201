import os

from django.core.exceptions import ImproperlyConfigured

# Build paths inside the project like this: os.path.join(BASE_DIR, ...)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# Quick-start development settings - unsuitable for production

# SECURITY WARNING: keep the secret key used in production secret!
# Django firma sesiones y otros datos con esta clave. Cópiala desde
# el entorno (DJANGO_SECRET_KEY), no la escribas aquí.
#
# Cómo cargarla:
# 1. Copia .env.example a .env (ese archivo no se sube al repositorio).
# 2. Genera una clave, por ejemplo:
#      python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
# 3. Pégala en DJANGO_SECRET_KEY dentro de tu .env y no la compartas.

_MARCADOR_SECRETO = "CAMBIA_ESTE_VALOR"


def _cargar_archivo_env(ruta):
    """Rellena os.environ con un .env sencillo, sin pisar variables ya definidas."""
    if not os.path.isfile(ruta):
        return
    with open(ruta, encoding="utf-8") as fh:
        for linea in fh:
            texto_linea = linea.strip()
            if not texto_linea or texto_linea.startswith("#") or "=" not in texto_linea:
                continue
            nombre, valor = texto_linea.split("=", 1)
            nombre = nombre.strip()
            valor = valor.strip()
            if len(valor) >= 2 and valor[0] == valor[-1] and valor[0] in ("'", '"'):
                valor = valor[1:-1]
            if nombre and nombre not in os.environ:
                os.environ[nombre] = valor


_repo_raiz = os.path.dirname(BASE_DIR)
for _ruta_env in (
    os.path.join(_repo_raiz, ".env"),
    os.path.join(BASE_DIR, ".env"),
):
    _cargar_archivo_env(_ruta_env)

SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY")
if not SECRET_KEY or SECRET_KEY == _MARCADOR_SECRETO:
    raise ImproperlyConfigured(
        "Falta DJANGO_SECRET_KEY. Copia .env.example a .env, genera una clave "
        'con: python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())" '
        "y pégala en DJANGO_SECRET_KEY. No subas el archivo .env al repositorio."
    )

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = []


# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'tutorial.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'tutorial.wsgi.application'


# Database

DATABASES = {'default': {'ENGINE': 'django.db.backends.sqlite3',
                         'NAME': os.path.join(BASE_DIR, 'db.sqlite3')},
            'pythonista': {'ENGINE': 'django.db.backends.mysql',
                           'NAME': 'db_django',
                           'USER': 'root',
                           'PASSWORD': os.environ.get('MYSQL_PASSWORD', ''),
                           'HOST': 'localhost',
                           'PORT': 3306}
            }


# Password validation

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_L10N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)

STATIC_URL = '/static/'