# Plan de construcción

## 1. Archivos
- `app.py`: crea la aplicación Flask en la variable `app`, inicializa la base de datos al arrancar y registra los blueprints de `controllers/`.
- `requirements.txt`: lista únicamente `flask`.
- `models/datos.py`: único archivo que usa `sqlite3`; crea la tabla `movimientos` en `datos.db` si no existe y expone funciones para insertar, listar, actualizar categoría, eliminar y consultar movimientos.
- `models/reglas.py`: validaciones de formulario, cálculo de resumen mensual 50/30/20 con semáforo, cálculo de cobertura del colchón y parseo/validación del extracto CSV.
- `controllers/movimientos_ctrl.py`: rutas de `/movimientos` (listar, crear movimiento manual, eliminar movimiento, importar CSV y clasificar pendientes).
- `controllers/resumen_ctrl.py`: ruta `/` para mostrar el resumen financiero del mes seleccionado.
- `templates/base.html`: plantilla base del kit de diseño (no se reescribe).
- `templates/movimientos.html`: formulario de registro manual, importador CSV y lista de movimientos con selector para clasificar y botón de eliminar.
- `templates/resumen.html`: resumen del mes con tarjetas de ingresos/gastos/disponible, semáforo 50/30/20, imprevistos y cobertura del colchón.
- `static/estilos.css`: hoja de estilos del kit de diseño (solo se agrega al final si falta algún ajuste menor).

## 2. Datos
- **Tabla `movimientos`** (en `datos.db`):
  - `id`: INTEGER PRIMARY KEY AUTOINCREMENT
  - `fecha`: TEXT NOT NULL (`YYYY-MM-DD`)
  - `descripcion`: TEXT NOT NULL
  - `tipo`: TEXT NOT NULL (`ingreso` o `gasto`)
  - `valor`: REAL NOT NULL (valor positivo en COP)
  - `categoria`: TEXT NOT NULL (`ingreso`, `esenciales`, `disfrute`, `ahorro`, `colchon`, `renta_fija`, `renta_variable`, `imprevistos`, `por_clasificar`)
  - *Ejemplo:* `(1, "2026-10-05", "Mercado quincenal", "gasto", 420000.0, "esenciales")`

## 3. Tareas

### Historia 1 · Registro manual y lista de movimientos
- [x] T1 (**datos**, `models/datos.py`, criterios 1.1, 1.2): crear la tabla `movimientos` si no existe y las funciones `insertar_movimiento`, `listar_movimientos` y `eliminar_movimiento`.
- [x] T2 (**backend**, `models/reglas.py`, `controllers/movimientos_ctrl.py`, `app.py`, `requirements.txt`, criterios 1.1, 1.2, 1.3): validar datos de entrada (descripción no vacía, valor numérico > 0, categoría válida), crear rutas `GET/POST /movimientos` y `POST /movimientos/<id>/eliminar`, y configurar `app.py`.
- [x] T3 (**frontend**, `templates/movimientos.html`, criterios 1.1, 1.2, 1.3): crear la vista `/movimientos` extendiendo `base.html` con componentes de `DISEÑO.md` (formulario, mensajes de error y lista con botón eliminar).

### Historia 2 · Resumen mensual 50/30/20 y colchón en `/`
- [x] T4 (**datos**, `models/datos.py`, criterios 2.1, 2.2, 2.3): agregar funciones para listar meses disponibles, consultar movimientos por mes (`YYYY-MM`) y obtener el saldo acumulado en `colchon`.
- [x] T5 (**backend**, `models/reglas.py`, `controllers/resumen_ctrl.py`, `app.py`, criterios 2.1, 2.2, 2.3): calcular totales, porcentajes y semáforo 50/30/20 (controlando división por cero cuando ingresos = 0), imprevistos aparte y meses cubiertos por el colchón; exponer `GET /`.
- [x] T6 (**frontend**, `templates/resumen.html`, criterios 2.1, 2.2, 2.3): crear la vista `/` extendiendo `base.html` con selector de mes, tarjetas de cifras, tarjetas 50/30/20 con semáforo verde/rojo, aviso si no hay ingresos y tarjeta de colchón.

### Historia 3 · Importación de extracto CSV y clasificación
- [x] T7 (**datos**, `models/datos.py`, criterios 3.1, 3.2): agregar `existe_movimiento` (para evitar duplicados) y `actualizar_categoria` para movimientos `por_clasificar`.
- [x] T8 (**backend**, `models/reglas.py`, `controllers/movimientos_ctrl.py`, criterios 3.1, 3.2, 3.3): implementar parseo y validación de CSV (`;`, columnas `fecha`, `descripcion`, `valor`, `saldo`) y rutas `POST /movimientos/importar` y `POST /movimientos/<id>/clasificar`.
- [x] T9 (**frontend**, `templates/movimientos.html`, criterios 3.1, 3.2, 3.3): habilitar el formulario de carga de CSV, mensajes de éxito/error de importación y selector rápido de categoría para filas `por_clasificar`.

## 4. Decisiones
1. **Blueprints separados por página (`resumen_ctrl.py` y `movimientos_ctrl.py`):** mantiene los controladores cortos y evita mezclar el resumen mensual con el CRUD/importador.
2. **Historia 1 independiente:** al terminar T1–T3, `/movimientos` funciona y persiste en `datos.db` aunque `/` todavía no exista.
3. **Detección de duplicados en `models/datos.py`:** consultar por `(fecha, descripcion, valor)` antes de insertar en importación CSV evita duplicar movimientos si se sube el mismo extracto dos veces.
