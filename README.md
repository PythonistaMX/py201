[![imagenes](imagenes/pythonista.png)](https://pythonista.mx)

# py201 Introducción a Django

Este curso enseña **Django 6.1.3**, un marco de trabajo (*framework*) para construir aplicaciones web con Python. El hilo conductor es un catálogo de refacciones de un taller de bicicletas.

Los apuntes vigentes son doce cuadernos (*notebooks*) en la raíz del repositorio. El material de la versión anterior está en la carpeta [`legado/`](legado/README.md) y no forma parte del curso vigente.

## Temario

1. [Introducción a HTTP](01_introduccion_a_http.ipynb) (*HyperText Transfer Protocol*, protocolo de transferencia de hipertexto): cómo un cliente pide un recurso a un servidor y recibe una respuesta, antes de instalar Django.
2. [Proyecto y configuración](02_proyecto_y_configuracion.ipynb): se instala Django, se crea un proyecto y una aplicación, y se lee la configuración esencial, incluida la clave secreta desde una variable de entorno.
3. [MVT, URLs, vistas, patrones y request](03_mvt_urls_vistas_patrones_y_request.ipynb): el ciclo de una petición, desde la *URL* (*Uniform Resource Locator*, la dirección de un recurso en la web) hasta la vista, en el esquema *MVT* (Modelo-Vista-Plantilla).
4. [JSON y una API mínima](04_json_y_una_api_minima.ipynb): las rutas leen y devuelven *JSON* (*JavaScript Object Notation*, un formato de texto para intercambiar datos) de un producto, a través de una *API* (*Application Programming Interface*, interfaz de programación de aplicaciones) mínima. La lectura es pública.
5. [Modelos y migraciones](05_modelos_y_migraciones.ipynb): el catálogo pasa de una lista en memoria a un modelo que Django guarda en SQLite (una base de datos en un archivo), con validaciones y migraciones.
6. [Consultas, shell y API persistente](06_consultas_shell_y_api_persistente.ipynb): se consulta y modifica el catálogo con el *ORM* (*Object-Relational Mapping*, la capa de Django para trabajar con la base de datos desde Python) y se vuelve a exponer la API, ahora guardada en la base.
7. [Plantillas y contenido estático](07_plantillas_y_contenido_estatico.ipynb): el listado y la ficha se ven en *HTML* (*HyperText Markup Language*, el lenguaje con el que se escriben las páginas web), con plantillas, herencia y un archivo de estilo.
8. [Formularios y CSRF](08_formularios_y_csrf.ipynb) (*Cross-Site Request Forgery*, falsificación de peticiones entre sitios): se explica la protección CSRF y, después, el primer envío de un formulario de producto.
9. [Autenticación desde cero y usuarios de Django](09_autenticacion_desde_cero_y_usuarios.ipynb): se distingue autenticar de autorizar, se ven sesiones, cookies y el *hash* de contraseñas, y luego los usuarios de Django y las vistas protegidas.
10. [Tokens, JWT y OAuth 2.0](10_jwt_y_oauth_2_0.ipynb): la API del catálogo se protege con un *JWT* (*JSON Web Token*, un pase de acceso firmado). *OAuth 2.0* es el protocolo con el que se pide y se emite ese pase.
11. [Panel de administración](11_panel_de_administracion.ipynb): se usa el panel que Django trae de fábrica, con el modelo de producto registrado.
12. [Pruebas con pytest-django](12_pruebas_con_pytest_django.ipynb): se comprueba el catálogo, la lectura pública, las escrituras, la sesión y los tokens. Este curso ya no incluye una lección de despliegue.

## Entorno de trabajo

El curso se practica en un [contenedor de desarrollo](https://containers.dev/) ([`.devcontainer/devcontainer.json`](.devcontainer/devcontainer.json)) o en GitHub Codespaces, con Python 3.15 y las dependencias fijadas en [`requirements.txt`](requirements.txt). La integración continua ejecuta pytest (una herramienta de pruebas automáticas) en Python 3.13, 3.14 y 3.15.

Para trabajo local sin contenedor:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Por omisión, los ejemplos de base de datos usan SQLite. Si una lección requiere MySQL, defínelo en un archivo `.env` a partir de [`.env.example`](.env.example). El contenedor no levanta un servicio de MySQL.

Las claves de Django (`DJANGO_SECRET_KEY`) y las contraseñas de base de datos (`MYSQL_PASSWORD`) no se versionan. Copia `.env.example` a `.env`, genera una clave (por ejemplo con `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"`) y pégala en `DJANGO_SECRET_KEY`. No subas el archivo `.env` al repositorio. Si falta la clave, la aplicación no arranca.

## Cómo ejecutar las pruebas

Con el entorno activado y las dependencias instaladas:

```bash
python -m pytest -q
```

pytest valida la estructura de los cuadernos, sin ejecutarlos, y corre las pruebas de humo y de configuración. Las pruebas no necesitan un archivo `.env` real: ellas mismas definen una clave falsa, solo para las pruebas.

## Descarga de los apuntes

Para descargar los apuntes, ejecute el siguiente comando:

```bash
git clone https://github.com/PythonistaMX/py201.git
```

<p style="text-align: center"><a rel="license" href="http://creativecommons.org/licenses/by/4.0/"><img alt="Licencia Creative Commons" style="border-width:0" src="https://i.creativecommons.org/l/by/4.0/80x15.png" /></a><br />Esta obra está bajo una <a rel="license" href="http://creativecommons.org/licenses/by/4.0/">Licencia Creative Commons Atribución 4.0 Internacional</a>.</p>
<p style="text-align: center">&copy; José Luis Chiquete Valdivieso. 2019.</p>
