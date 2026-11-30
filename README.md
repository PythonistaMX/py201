[![imagenes](imagenes/pythonista.png)](https://pythonista.mx)

# py201 Introducción a Django.

## Temario:

* Introducción.
* Introducción a Django.
* Configuración de un proyecto.
* MVC, MVT y API REST.
* Estructura de una aplicación básica.
* Peticiones y respuestas.
* Gestión de URLs.
* JSON y Django.
* Servidor de operaciones con HTTP.
* Cliente de operaciones con HTTP.
* Configuración de bases de datos.
* Introducción a modelos.
* Operaciones básicas con modelos.
* Servidor API REST básico.
* Cliente API REST.
* Modelos y el shell de Django.
* Plantillas de Django.
* El lengiaje de plantillas de Django.
* Contenido estático.
* Formas en Django.
* Seguridad y autenticación básica.
* Panel de administración.
* Despliegue de un proyecto.
* Despliegue en AWS.

## Entorno de trabajo

El curso se practica en un [contenedor de desarrollo](https://containers.dev/) (`.devcontainer/`) o en GitHub Codespaces, con Python 3.15 y las dependencias fijadas en `requirements.txt`. La integración continua ejecuta pytest en Python 3.13, 3.14 y 3.15.

Para trabajo local sin contenedor:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Por omisión, los ejemplos de base de datos usan SQLite. Si una lección requiere MySQL, defínelo en un archivo `.env` a partir de `.env.example`. El contenedor no levanta un servicio de MySQL.

Las claves de Django (`DJANGO_SECRET_KEY`) y las contraseñas de base de datos (`MYSQL_PASSWORD`) no se versionan. Copia `.env.example` a `.env`, genera una clave (por ejemplo con `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"`) y pégala en `DJANGO_SECRET_KEY`. No subas el archivo `.env` al repositorio. Si falta la clave, la aplicación no arranca.

## Descarga de los apuntes.

Para descargar los apuntes ejecute el siguiente comando:
```
git clone https://github.com/PythonistaMX/py201.git
```

<p style="text-align: center"><a rel="license" href="http://creativecommons.org/licenses/by/4.0/"><img alt="Licencia Creative Commons" style="border-width:0" src="https://i.creativecommons.org/l/by/4.0/80x15.png" /></a><br />Esta obra está bajo una <a rel="license" href="http://creativecommons.org/licenses/by/4.0/">Licencia Creative Commons Atribución 4.0 Internacional</a>.</p>
<p style="text-align: center">&copy; José Luis Chiquete Valdivieso. 2019.</p>
