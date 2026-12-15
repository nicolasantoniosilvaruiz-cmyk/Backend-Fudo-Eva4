# Fudo REST - Backend de la evaluación final

Proyecto de Programación Back End (TI3041, INACAP). Implementa una API con Django REST Framework para la carta digital del restaurante ficticio Fudo Bistro y las operaciones de cocina mediante JWT.

## Tecnologías y estructura

- Python 3.14.5, versión utilizada en la verificación local.
- Django 5.2, Django REST Framework, SimpleJWT, django-cors-headers y Pillow. Las versiones exactas están en `requirements.txt`.
- SQLite como base de datos.
- Frontend Vite entregado por el docente, ejecutado en un proceso independiente.

```text
EVA_4/
├── backend/
│   ├── config/
│   ├── menu/
│   │   ├── migrations/
│   │   ├── admin.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── urls.py
│   │   └── views.py
│   ├── media/
│   ├── db.sqlite3
│   ├── manage.py
│   ├── requirements.txt
│   └── prompts_ia.md
└── fudo-frontend-vite/
```

La carpeta del frontend corresponde al repositorio [ematias10/fudo-frontend-vite](https://github.com/ematias10/fudo-frontend-vite). Su HTML, CSS y JavaScript se conservan como fueron entregados.

## Instalar y ejecutar el backend

Desde PowerShell, situarse en la carpeta que contiene `manage.py` y ejecutar:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py check
```

La entrega conserva `db.sqlite3` poblada y `media/` con el logo y las fotografías. Las migraciones actualizan la estructura y mantienen los registros existentes.

Para disponer de un usuario propio de revisión, crear un superusuario:

```powershell
.\.venv\Scripts\python.exe manage.py createsuperuser
```

Iniciar Django y mantener esta terminal abierta:

```powershell
.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000
```

Admin se encuentra en <http://127.0.0.1:8000/admin/>. Las consultas públicas pueden comprobarse en <http://127.0.0.1:8000/api/restaurante/>, <http://127.0.0.1:8000/api/categorias/> y <http://127.0.0.1:8000/api/platos/>.

## Ejecutar el frontend

Se necesita Node.js y npm. Abrir otra terminal desde la carpeta del backend y ejecutar:

```powershell
cd ..
if (!(Test-Path .\fudo-frontend-vite)) {
    git clone https://github.com/ematias10/fudo-frontend-vite.git
}
cd fudo-frontend-vite
npm.cmd ci
npm.cmd run dev
```

Verificar que el `.env` del cliente contenga:

```dotenv
VITE_API_BASE_URL=http://127.0.0.1:8000
```

Abrir <http://localhost:5173/>. Los dos servidores deben permanecer en ejecución. Vite utiliza el puerto estricto 5173 y Django el 8000. Django autoriza los orígenes `http://localhost:5173` y `http://127.0.0.1:5173` mediante CORS.

## Modelos y datos de demostración

| Modelo | Contenido |
| --- | --- |
| `InfoRestaurante` | Nombre, dirección, teléfono, horario, logo y estado abierto/cerrado. |
| `CategoriaMenu` | Nombre, icono, orden y estado activo. |
| `Plato` | Código único, nombre, descripción, precio, imagen, disponibilidad, indicador vegano y categoría. |

La relación de `Plato` a `CategoriaMenu` utiliza `on_delete=CASCADE` y `related_name="platos"`. El modelo del restaurante es independiente. Los tres modelos están registrados en Django Admin con búsquedas y filtros.

La carga inicial contiene un restaurante ficticio, tres categorías y ocho platos con fotografías. Se distribuyen en tres hamburguesas, tres ensaladas/bowls y dos postres. Los datos de contacto son de demostración. Las fotografías iniciales proceden de Unsplash y el logo es un diseño tipográfico de ejemplo.

`MEDIA_ROOT` apunta a `media/` y `MEDIA_URL` a `/media/`. Django sirve estos archivos durante el desarrollo con `DEBUG=True`.

## Contrato de API

| Método | Ruta | Acceso y respuesta esperada |
| --- | --- | --- |
| GET | `/api/restaurante/` | Público. Objeto JSON del restaurante, 200. |
| GET | `/api/categorias/` | Público. Lista de categorías activas, ordenadas, 200. |
| GET | `/api/platos/` | Público. Lista de platos disponibles y agotados, 200. |
| GET | `/api/platos/<id>/` | Público. Detalle de un plato, 200. |
| POST | `/api/token/` | Usuario y contraseña de Django. Devuelve `access` y `refresh`, 200. |
| POST | `/api/token/refresh/` | Recibe `refresh` y devuelve un nuevo `access`, 200. |
| POST | `/api/platos/` | JWT requerido. Crea un plato, 201. |
| PATCH | `/api/platos/<id>/` | JWT requerido. Actualización parcial, 200. |
| DELETE | `/api/platos/<id>/` | JWT requerido. Eliminación, 204 con cuerpo vacío. |

Las operaciones protegidas requieren la cabecera `Authorization: Bearer <access_token>`. El inicio de sesión se realiza desde **Acceso Cocina** con las credenciales del usuario creado en Django.

El alta admite JSON y `multipart/form-data`. Este último permite adjuntar una fotografía en el campo `imagen`. `categoria` recibe el ID de la categoría. Las respuestas de platos incluyen `categoria_nombre` como campo de solo lectura y URLs absolutas de imágenes. Los listados se entregan como arrays JSON y el restaurante como un único objeto.

Se emplean `ModelSerializer`, `JWTAuthentication` e `IsAuthenticatedOrReadOnly`. La consulta de platos utiliza `select_related("categoria")`.

## Validaciones y errores

- El precio debe ser mayor que cero.
- El código de plato debe ser único.
- Los códigos terminados en `-TST` se rechazan con `Codigo reservado para pruebas internas`.
- La categoría indicada debe existir y el archivo adjunto debe ser una imagen válida.
- Los datos inválidos responden 400 y las operaciones de escritura sin autenticación válida responden 401.
- Consultar un plato inexistente responde 404. Modificarlo o eliminarlo con un token válido también responde 404.
- Si todavía no existe un restaurante, su consulta responde 404.

El cliente entregado renueva automáticamente el acceso mediante `/api/token/refresh/` cuando una operación autenticada responde 401 y reintenta la solicitud.

## Verificaciones de revisión

1. Comprobar que Django y Vite arrancan y la carta muestra restaurante, logo, horario, teléfono e imágenes.
2. Probar las categorías y el filtro de platos veganos.
3. Cambiar `abierto_ahora` desde Admin, recargar Vite y comprobar la etiqueta abierto/cerrado.
4. Iniciar sesión en **Acceso Cocina** y comprobar el modo cocina.
5. Alternar la disponibilidad de un plato, recargar y comprobar la persistencia. Restaurar su estado al terminar.
6. Intentar crear un plato con código terminado en `-TST` y comprobar el mensaje de validación y el estado 400.
7. Crear un plato temporal con código permitido y fotografía. Comprobar POST 201 y que la imagen se conserve después de recargar.
8. Cancelar su eliminación y comprobar que permanece. Confirmar después y comprobar DELETE 204.
9. Cerrar la sesión de cocina y comprobar que los controles de escritura desaparecen y la carta sigue visible.
10. En DevTools, revisar Network/Fetch-XHR, los métodos HTTP, los estados y la cabecera `Authorization` de las solicitudes protegidas.

Los tokens, sus errores y la protección de POST/PATCH/DELETE se comprobaron mediante solicitudes de prueba. También se realizaron verificaciones manuales desde Vite y DevTools, reportadas como satisfactorias por el estudiante.

Comandos de revisión técnica desde el backend:

```powershell
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py showmigrations menu
.\.venv\Scripts\python.exe manage.py makemigrations --check --dry-run
.\.venv\Scripts\python.exe manage.py shell -c "from menu.models import InfoRestaurante, CategoriaMenu, Plato; print('Restaurantes:', InfoRestaurante.objects.count()); print('Categorias:', CategoriaMenu.objects.count()); print('Platos:', Plato.objects.count())"
```

## Archivos de entrega

Se conservan el código Django, las migraciones, `requirements.txt`, `prompts_ia.md`, este README, `db.sqlite3` poblada y `media/`. `.gitignore` excluye el entorno virtual, las cachés de Python, los archivos `.env` y los archivos temporales de SQLite. La base principal queda expresamente incluida para la revisión académica.

La bitácora `prompts_ia.md` documenta las solicitudes reales de apoyo y el alcance de la asistencia utilizada durante el desarrollo.
