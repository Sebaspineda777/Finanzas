# Reporte de QA · Historia 1

## Criterios de aceptación (Historia 1)
- **1.1 — CUMPLE** · Evidencia: `templates/movimientos.html` (líneas 7-20), `models/reglas.py` (líneas 3-12 y 53) y `controllers/movimientos_ctrl.py` (líneas 18-47). · Pasos: abre `http://localhost:5000/movimientos`, llena fecha, descripción, valor positivo y una categoría (por ejemplo `Esenciales` o `Ingreso`), pulsa **Guardar** y verifica que aparezca en la lista inferior.
- **1.2 — CUMPLE** · Evidencia: `models/datos.py` (líneas 4, 14-64), `app.py` (línea 9), `templates/movimientos.html` (líneas 37-39) y `controllers/movimientos_ctrl.py` (líneas 50-57). · Pasos: recarga el navegador (o detén `python app.py` con `Ctrl + C`, vuelve a arrancarlo y recarga) para comprobar que el movimiento sigue en la lista; luego pulsa `×` en una fila y verifica que se elimine.
- **1.3 — CUMPLE** · Evidencia: `templates/movimientos.html` (línea 7, `novalidate`), `models/reglas.py` (líneas 38-48), `controllers/movimientos_ctrl.py` (líneas 28-29) y `templates/base.html` (líneas 20-22). · Pasos: deja la descripción vacía o escribe `0` o `-100` en valor, pulsa **Guardar** y verifica que aparezca el mensaje rojo de error y no se agregue ningún movimiento a la lista.

## Reglas de arquitectura (`AGENTS.md`)
- **Solo `models/datos.py` usa `sqlite3`:** CUMPLE (`import sqlite3` únicamente en `models/datos.py`, línea 2).
- **Controladores sin SQL ni cálculos del negocio:** CUMPLE (`controllers/movimientos_ctrl.py` delega validaciones y formateo a `models/reglas.py` y persistencia a `models/datos.py`).
- **Plantillas sin cálculos:** CUMPLE (`templates/movimientos.html` solo imprime `valor_formateado` y `categoria_nombre` preparados en `models/reglas.py`).

## Resumen
- **Criterios que cumplen:** 3 de 3.
- **Criterios que no cumplen:** 0.
- **Defectos encontrados:** Ninguno.

---

# Reporte de QA · Historia 2

## Criterios de aceptación (Historia 2)
- **2.1 — CUMPLE** · Evidencia: `controllers/resumen_ctrl.py` (líneas 16-33), `models/reglas.py` (`calcular_resumen_mes` y `_construir_tarjeta_meta`) y `templates/resumen.html` (selector de mes, tarjetas `.cifras` y `.rejilla` 50/30/20). · Pasos: abre `http://localhost:5000/`, verifica que muestre por defecto el último mes con datos, cambia de mes en el selector y comprueba los totales, porcentajes y etiquetas verde (`Vas bien`) o roja (`Fuera de la meta`), con `Imprevistos` aparte.
- **2.2 — CUMPLE** · Evidencia: `models/datos.py` (`obtener_saldo_colchon`), `models/reglas.py` (cálculo de `meses = saldo_colchon / esenciales`) y `templates/resumen.html` (tarjeta `.ancho-total` de Colchón de emergencia). · Pasos: con un movimiento en `Colchón` y otro en `Esenciales` en el mismo mes, entra a `/` y comprueba cuántos meses cubre frente a la meta de 3 a 6 meses.
- **2.3 — CUMPLE** · Evidencia: `models/reglas.py` (`sin_ingresos = ingresos <= 0`) y `templates/resumen.html` (bloque `{% if resumen.sin_ingresos %}`). · Pasos: en un mes con solo gastos y `$ 0` de ingresos, entra a `/` y verifica que muestre el aviso sin fallar ni dividir por cero.

## Reglas de arquitectura (`AGENTS.md`)
- **Solo `models/datos.py` usa `sqlite3`:** CUMPLE.
- **Controladores sin SQL ni cálculos del negocio:** CUMPLE (`controllers/resumen_ctrl.py` solo consulta `models/datos.py` y llama a `calcular_resumen_mes`).
- **Plantillas sin cálculos:** CUMPLE (`templates/resumen.html` solo imprime valores ya calculados y formateados).

## Resumen (Historia 2)
- **Criterios que cumplen:** 3 de 3.
- **Criterios que no cumplen:** 0.
- **Defectos encontrados:** Ninguno.

---

# Reporte de QA · Historia 3

## Criterios de aceptación (Historia 3)
- **3.1 — CUMPLE** · Evidencia: `templates/movimientos.html` (formulario `action="/importar"`), `controllers/movimientos_ctrl.py` (`importar`), `models/reglas.py` (`parsear_extracto_csv`) y `models/datos.py` (`existe_movimiento`, `insertar_movimiento`). · Pasos: abre `/movimientos`, despliega **Importar el extracto del banco (CSV)**, sube uno de los extractos de `extractos/` y pulsa **Importar**; verifica que importe ingresos y deje los egresos como **Por clasificar** (y al subirlo de nuevo omita duplicados).
- **3.2 — CUMPLE** · Evidencia: `templates/movimientos.html` (selector `.categoria` en cada fila), `controllers/movimientos_ctrl.py` (`clasificar`), `models/reglas.py` (`validar_categoria_clasificacion`) y `models/datos.py` (`actualizar_categoria`). · Pasos: en una fila resaltada como **Por clasificar**, selecciona una categoría válida (por ejemplo `Esenciales`), luego ve a `/` y verifica que se refleje en los porcentajes del mes.
- **3.3 — CUMPLE** · Evidencia: `controllers/movimientos_ctrl.py` (`importar`) y `models/reglas.py` (`parsear_extracto_csv`). · Pasos: intenta subir un archivo `.txt` o un CSV separado por comas sin las columnas `fecha;descripcion;valor;saldo` y verifica que muestre el mensaje rojo de error sin insertar datos.

## Reglas de arquitectura (`AGENTS.md`)
- **Solo `models/datos.py` usa `sqlite3`:** CUMPLE.
- **Controladores sin SQL ni cálculos del negocio:** CUMPLE (`controllers/movimientos_ctrl.py` delega parseo y validaciones a `models/reglas.py` y consultas a `models/datos.py`).
- **Plantillas sin cálculos:** CUMPLE (`templates/movimientos.html` solo muestra los valores preparados).

## Resumen (Historia 3)
- **Criterios que cumplen:** 3 de 3.
- **Criterios que no cumplen:** 0.
- **Defectos encontrados:** Ninguno.


