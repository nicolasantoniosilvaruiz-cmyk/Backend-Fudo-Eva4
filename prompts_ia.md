# Bitácora de uso de IA - Fudo REST

**Asignatura:** Programación Back End (TI3041), INACAP.

**Asistente utilizado:** Codex (OpenAI).

Se utilizó el asistente para organizar avances, apoyar la implementación del backend, obtener comandos de comprobación y preparar pruebas. Las entradas siguientes recogen solicitudes reales de planificación y verificación. Los campos RTCF reconstruyen el rol, la tarea, el contexto y el formato de esas solicitudes, expresadas originalmente en lenguaje natural.

La asistencia incluyó generación y modificación de código, configuración y datos de demostración. Se combinaron comprobaciones técnicas del asistente con ejecución de comandos y pruebas manuales del estudiante desde Django Admin, PowerShell, Vite y DevTools.

## 1. Organización del trabajo y seguimiento de avances

**Solicitud de la conversación:** «Okay, generame la to do list para cumplir con la evaluacion, y despues por cada punto haremos una to do list para completarlo».

- **Rol:** Asistente de planificación para un proyecto académico de Django REST Framework.
- **Tarea:** Ordenar las actividades necesarias para cumplir la guía y la rúbrica, y desglosarlas por etapa.
- **Contexto:** Evaluación final Fudo REST. El docente entrega un frontend Vite y se debe construir una API con tres modelos, imágenes, CORS y JWT. Los documentos de la evaluación están separados de la carpeta de trabajo EVA_4.
- **Formato:** Lista de tareas numerada, con casillas de seguimiento y comprobaciones al terminar cada etapa.

**Resultado:** Se organizó el trabajo en doce puntos, desde el entorno hasta la revisión final. Las tareas de modelos, serializadores, endpoints y seguridad se trataron de forma progresiva.

## 2. Comandos para comprobar el funcionamiento durante el desarrollo

**Solicitudes de la conversación:** «como verifico python» y «Puedes implementar tú la autenticación JWT directamente en el código? Después dime como hacer las verificaciones».

- **Rol:** Asistente de apoyo técnico y comprobación del backend en Windows.
- **Tarea:** Proporcionar comandos para identificar Python, revisar el entorno, comprobar Django y verificar la obtención y renovación de tokens.
- **Contexto:** Backend Django con SQLite, entorno .venv, SimpleJWT y un superusuario creado por el estudiante. Las consultas públicas deben funcionar y la escritura de platos requiere JWT.
- **Formato:** Comandos de PowerShell para ejecutar por pasos, con resultados esperados y explicación de los estados HTTP.

**Comprobaciones realizadas:**

- Versión y ruta de Python, activación del entorno y consistencia de dependencias con `pip check`.
- Revisión de configuración con `manage.py check` y de migraciones con `showmigrations`.
- POST a `/api/token/` y `/api/token/refresh/`, recepción de access/refresh y consulta de platos con cabecera Bearer.
- Creación, actualización y eliminación de un plato temporal mediante solicitudes HTTP.
- Rechazo de una operación de escritura sin token, de un precio inválido y de un token de renovación inválido.

**Resultado:** Se verificaron respuestas 200, 201, 204, 400 y 401. Durante el listado en PowerShell se corrigió la presentación de un array JSON, guardando primero la respuesta en una variable antes de mostrar sus elementos. El estudiante confirmó que aparecían los ocho platos y que las pruebas de escritura pasaron.

## 3. Plan de pruebas de integración y revisión en el navegador

**Solicitud de la conversación:** «Ya abrió el frontend y aparece la carta. Dime cómo hacer las verificaciones del punto 10 paso a paso».

- **Rol:** Asistente de planificación de pruebas de integración para Django y Vite.
- **Tarea:** Preparar un recorrido de pruebas desde la interfaz y explicar cómo comprobar las solicitudes en DevTools.
- **Contexto:** Vite se ejecuta en localhost:5173 y Django en 127.0.0.1:8000. La carta contiene tres categorías y ocho platos con imágenes. Ya se implementaron las validaciones del serializador y la protección de cocina con JWT.
- **Formato:** Pasos numerados, datos de un plato temporal y resultados visuales y HTTP esperados.

**Recorrido propuesto:**

1. Revisar restaurante, logo, contacto y estado abierto/cerrado.
2. Comprobar filtros por categoría y por platos veganos.
3. Entrar a Acceso Cocina y verificar la aparición de los controles de escritura.
4. Cambiar disponibilidad y revisar PATCH 200, persistencia después de recargar y cabecera Authorization.
5. Enviar un código terminado en -TST, revisar el error 400 y corregir el dato.
6. Crear un plato temporal con fotografía, comprobar POST 201 y su persistencia.
7. Cancelar el borrado, confirmarlo después y comprobar DELETE 204 y el retorno al conteo original.
8. Cerrar sesión y comprobar la visibilidad de los controles.

**Resultado:** El estudiante realizó el recorrido y compartió capturas de Network. Se explicó cómo localizar el método PATCH en Headers. También se interpretó una secuencia 401, refresh 200 y reintento 400, comprobando el motivo de validación en Response. Al finalizar, el estudiante informó que las pruebas pasaron.

## Seguridad verificada

La API utiliza `JWTAuthentication` y `IsAuthenticatedOrReadOnly` para los platos. Las operaciones protegidas reciben `Authorization: Bearer <access_token>`. La renovación se realiza mediante un refresh token y la lectura del restaurante, las categorías y los platos es pública. La bitácora registra los procedimientos y resultados de las comprobaciones.
