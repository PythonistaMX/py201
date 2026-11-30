import os

# Build paths inside the project like this: os.path.join(BASE_DIR, ...)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/2.2/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!
# La clave se lee de DJANGO_SECRET_KEY (por ejemplo, en un archivo .env
# que no se versiona). El archivo secreto.txt del repositorio es solo un
# marcador; si alguien guarda una clave local ahí, se usa como respaldo.

_MARCADOR_SECRETO = "CAMBIA_ESTE_VALOR"
_VALOR_DESARROLLO = "dev-only-not-a-secret"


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


def _clave_desde_archivo(ruta):
    """Lee la primera línea útil de un archivo de clave. Ignora comentarios y el marcador."""
    if not os.path.isfile(ruta):
        return None
    with open(ruta, encoding="utf-8") as fh:
        for linea in fh:
            texto_linea = linea.strip()
            if not texto_linea or texto_linea.startswith("#"):
                continue
            if texto_linea == _MARCADOR_SECRETO:
                return None
            return texto_linea
    return None


_dir_settings = os.path.dirname(os.path.abspath(__file__))
_repo_raiz = os.path.dirname(BASE_DIR)
for _ruta_env in (
    os.path.join(_repo_raiz, ".env"),
    os.path.join(BASE_DIR, ".env"),
):
    _cargar_archivo_env(_ruta_env)

SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY")
if not SECRET_KEY:
    for _ruta_clave in (
        os.path.join(_dir_settings, "secreto.txt"),
        os.path.join(BASE_DIR, "secreto.txt"),
    ):
        SECRET_KEY = _clave_desde_archivo(_ruta_clave)
        if SECRET_KEY:
            break
    else:
        SECRET_KEY = _VALOR_DESARROLLO

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = False

ALLOWED_HOSTS = ['localhost', '127.0.0.1', '[::1]']


# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'api',
    'main'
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
        'DIRS': [BASE_DIR + '/templates/'],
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
# https://docs.djangoproject.com/en/2.2/ref/settings/#databases

DATABASES = {'default': {'ENGINE': 'django.db.backends.mysql',
                           'NAME': 'db_django',
                           'USER': 'root',
                           'PASSWORD': os.environ.get('MYSQL_PASSWORD', ''),
                           'HOST': 'localhost',
                           'PORT': 3306}}


# Password validation
# https://docs.djangoproject.com/en/2.2/ref/settings/#auth-password-validators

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
# https://docs.djangoproject.com/en/2.2/topics/i18n/

LANGUAGE_CODE = 'es-mx'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_L10N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/2.2/howto/static-files/

LOGIN_REDIRECT_URL = '/django/api/'
LOGIN_URL = '/django/accounts/login'
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR + '/static/'
STATICFILES_FINDERS = ['django.contrib.staticfiles.finders.FileSystemFinder',
'django.contrib.staticfiles.finders.AppDirectoriesFinder',]