# Reglas del proyecto

Esta carpeta contiene una app web que construye un equipo de estudiantes dirigiendo agentes de IA con un método por pasos: especificación, plan, construcción y pruebas.

## Roles
- El trabajo se hace por roles, uno a la vez y en este orden: experto, analista, arquitecto, datos, backend, frontend y tester. Cada rol es una skill de esta carpeta.
- Trabaja solo en el rol que el equipo humano te pida y no te adelantes al siguiente.
- Cada rol empieza leyendo los archivos del proyecto (AGENTS.md, SPEC.md, PLAN.md), no la memoria de la conversación.
- Cuando termines un rol, entrega un resumen corto, detente y espera la aprobación del equipo humano.

## Tecnología (obligatoria)
- Python 3 con Flask. Base de datos SQLite con el módulo sqlite3 de Python. Páginas HTML con plantillas Jinja2.
- Prohibido: otros frameworks, ORM, npm, CDN, librerías de JavaScript y servicios externos. La app no usa ninguna IA.
- Arquitectura MVC. Archivos de la app:
  - app.py (crea la app de Flask en una variable llamada app y registra los controladores)
  - controllers/ (controladores: las rutas que reciben cada clic)
  - models/datos.py (modelo, parte de datos: tablas y consultas de SQLite)
  - models/reglas.py (modelo, parte de reglas: cálculos y validaciones del negocio)
  - templates/ (vistas: las páginas HTML)
  - static/estilos.css (apariencia)
  - requirements.txt (solo flask)
- Regla de capas:
  - Solo models/datos.py usa sqlite3. La base se llama datos.db y se crea sola al arrancar si no existe.
  - Los cálculos y las validaciones del negocio van en models/reglas.py, no en los controladores ni en las plantillas.
  - Los controladores reciben la petición, llaman al modelo y devuelven una plantilla o redirigen. No llevan SQL.
  - Las plantillas solo muestran lo que reciben; no calculan.
- La app se abre con: python app.py, y luego http://localhost:5000 en el navegador.
- Diseño: la carpeta trae un kit de diseño listo: DISEÑO.md, static/estilos.css y templates/base.html. No se reescriben. Todas las páginas extienden base.html y se arman con los componentes de DISEÑO.md.
- Páginas: / es el resumen del mes; /movimientos tiene el formulario, el importador del extracto y la lista.
- Quién toca qué al construir, siempre en este orden:
  1. datos (ingeniero de datos): models/datos.py
  2. backend: app.py, controllers/, models/reglas.py y requirements.txt
  3. frontend: templates/ y static/
- Todos los textos de la app van en español y la app debe verse bien en un celular.

## Forma de trabajo
- SPEC.md es la fuente de verdad. Si algo no está en SPEC.md, no se construye: se pregunta.
- Se construye una sola historia de usuario a la vez.
- Nadie cambia SPEC.md ni PLAN.md sin que el equipo humano lo apruebe.
- Al terminar cada tarea se agrega una línea a BITACORA.md: qué se hizo y en qué archivos.
- Responde siempre en español y con frases cortas.
