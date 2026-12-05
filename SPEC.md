# Especificación · Control de salud financiera personal

## 1. Problema
Una persona en Colombia que vive de su sueldo no sabe con claridad en qué se le va el dinero ni si está ahorrando lo suficiente cada mes. Hoy lleva sus cuentas en la cabeza o en notas sueltas del celular, lo que le impide detectar excesos o saber cuánto cubre su fondo de emergencia.

## 2. Usuarios
Una sola persona (usuario único) que gestiona sus finanzas personales desde el navegador web de su computador (y ocasionalmente desde pantalla móvil).

## 3. Historias de usuario
1. **Como** usuario **quiero** registrar ingresos y gastos manualmente con fecha, descripción, valor y categoría **para** llevar un control ordenado de todos mis movimientos del mes.
2. **Como** usuario **quiero** ver en la página de inicio el resumen del mes frente a la regla 50/30/20 con semáforo verde o rojo y los meses que cubre mi colchón **para** saber de un vistazo si mi salud financiera está sana.
3. **Como** usuario **quiero** importar mi extracto bancario en archivo CSV y clasificar los gastos importados **para** no tener que digitar cada movimiento del banco a mano.

## 4. Criterios de aceptación

### Historia 1 · Registro manual y lista de movimientos
- **1.1** CUANDO abro `/movimientos`, lleno fecha, descripción, valor positivo, tipo (ingreso o gasto) y categoría (esenciales, disfrute, ahorro, colchón, renta fija, renta variable o imprevistos) y envío el formulario EL SISTEMA DEBE guardar el movimiento y mostrarlo en la lista de movimientos.
- **1.2** CUANDO recargo la página o reinicio la app después de guardar un movimiento EL SISTEMA DEBE seguir mostrando el movimiento guardado en la lista, y también permitir eliminarlo desde la lista.
- **1.3** SI dejo la descripción vacía o ingreso un valor vacío, cero o negativo ENTONCES EL SISTEMA DEBE mostrar un mensaje de error visible y no guardar el movimiento.

### Historia 2 · Resumen mensual 50/30/20 y colchón en `/`
- **2.1** CUANDO entro a `/` EL SISTEMA DEBE mostrar por defecto el último mes con movimientos (o el mes actual si está vacío), permitiendo cambiar de mes, con el total de ingresos, gastos, disponible y el porcentaje de cada grupo (Esenciales <= 50 %, Disfrute <= 30 %, Ahorro + Colchón + Inversión >= 20 %) con etiqueta verde si cumple o roja si incumple; los `imprevistos` se muestran aparte sin alterar esos tres porcentajes.
- **2.2** CUANDO entro a `/` con saldo en la categoría `colchon` y gastos esenciales en el mes consultado EL SISTEMA DEBE mostrar cuántos meses de esos gastos esenciales cubre el saldo acumulado del colchón (frente a la meta de 3 a 6 meses).
- **2.3** SI en el mes seleccionado no hay ingresos registrados (ingresos = $0) ENTONCES EL SISTEMA DEBE mostrar un aviso indicando que se requieren ingresos para calcular la regla 50/30/20, sin fallar ni dividir por cero.

### Historia 3 · Importación de extracto CSV y clasificación
- **3.1** CUANDO subo en `/movimientos` un archivo CSV separado por `;` con columnas `fecha`, `descripcion`, `valor` y `saldo` EL SISTEMA DEBE importar los valores positivos como ingresos y los negativos como gastos con categoría `por clasificar`, omitiendo filas duplicadas (misma fecha, descripción y valor).
- **3.2** CUANDO selecciono una categoría válida para un movimiento `por clasificar` en la lista y guardo EL SISTEMA DEBE actualizar su categoría y reflejarlo en el resumen de `/`.
- **3.3** SI subo un archivo que no es CSV o no tiene las columnas requeridas (`fecha`, `descripcion`, `valor`, `saldo`) ENTONCES EL SISTEMA DEBE mostrar un mensaje de error claro y no importar filas inválidas.

## 5. Alcance
**Entra en la versión 1:**
- Registro manual de ingresos y gastos con fecha, descripción, valor y categoría.
- Resumen mensual en `/` con regla 50/30/20, semáforo verde/rojo y cobertura del colchón en meses.
- Importación de extracto CSV (`;`, columnas `fecha;descripcion;valor;saldo`) y clasificación posterior de gastos pendientes.
- Persistencia local en SQLite (`datos.db`).

**NO entra en la versión 1:**
- Usuarios, contraseñas o inicio de sesión.
- Conexión directa con bancos, pagos reales ni sincronización entre varios dispositivos.
- Inteligencia artificial o recomendaciones personalizadas de inversión.

## 6. Datos
- **Movimiento:** `id` (entero autoincremental), `fecha` (texto `YYYY-MM-DD`), `descripcion` (texto), `tipo` (`ingreso` o `gasto`), `valor` (número real positivo en COP), `categoria` (texto: `ingreso`, `esenciales`, `disfrute`, `ahorro`, `colchon`, `renta_fija`, `renta_variable`, `imprevistos`, `por_clasificar`).

## 7. Definición de terminado
- Todos los criterios de aceptación cumplen al probarlos con clics en el navegador.
- Los datos permanecen guardados al cerrar y volver a abrir la app.
- La app arranca con `python app.py` sin errores.

## 8. Preguntas abiertas
*(Sin preguntas abiertas).*
