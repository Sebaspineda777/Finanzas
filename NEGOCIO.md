# Negocio · Control de salud financiera personal

## 1. Especialidad y problema
Asesoría de finanzas personales para personas en Colombia que viven de su sueldo. Quienes ganan un salario mensual suelen llevar sus cuentas en la cabeza o en notas del celular, por lo que no saben en qué se les va la plata ni si están ahorrando o cubriendo su fondo de emergencia adecuadamente.

## 2. Vocabulario
- **Ingresos:** Todo el dinero que entra en el mes, como salario, primas, bonos o trabajos extra.
- **Gastos esenciales:** Pagos obligatorios para vivir (arriendo, mercado, servicios públicos, transporte básico).
- **Disfrute:** Gastos opcionales o de estilo de vida (salidas a comer, entretenimiento, suscripciones, gustos).
- **Ahorro:** Dinero que se aparta de forma intencional para una meta cercana o futura.
- **Colchón (fondo de emergencia):** Dinero líquido disponible exclusivamente para cubrir entre 3 y 6 meses de gastos esenciales ante una eventualidad.
- **Inversión en renta fija:** Colocación de dinero donde se conoce desde el inicio la tasa o el retorno esperado, con menor riesgo (ejemplo: un CDT).
- **Inversión en renta variable:** Compra de activos cuyo precio sube y baja según el mercado, con mayor potencial de ganancia y riesgo de pérdida (ejemplo: acciones o fondos de inversión colectiva).
- **Imprevistos:** Gastos urgentes y no planeados (una reparación del hogar, una urgencia médica o doméstica) que idealmente se cubren con el colchón.

## 3. Reglas del negocio
1. **Regla 50/30/20 del mes:** Sobre el total de ingresos del mes, los gastos esenciales deben ser máximo el 50 %, el disfrute máximo el 30 % y el conjunto de ahorro, colchón e inversión al menos el 20 %.
2. **Semáforo por grupo:** Un grupo está en verde cuando cumple su meta (esenciales <= 50 %, disfrute <= 30 %, ahorro + inversión >= 20 %) y en rojo cuando la incumple.
3. **Meta del colchón:** El fondo de emergencia saludable debe cubrir entre 3 y 6 meses del promedio (o total) de gastos esenciales mensuales.
4. **Registro mínimo por movimiento:** Todo ingreso o gasto debe tener fecha, descripción, valor positivo mayor a 0 y una categoría válida.
5. **Clasificación de extractos bancarios:** Al importar un extracto CSV, los valores negativos corresponden a salidas de dinero y deben quedar marcados como «por clasificar» hasta que la persona les asigne categoría.
6. **Sin división por cero:** Si en el mes no hay ingresos registrados (ingresos = \$0), no se calculan porcentajes de la regla 50/30/20; se muestra un aviso para registrar ingresos primero.
7. **Límites de alcance:** La app es informativa y de registro personal; no usa IA, no mueve dinero real ni entrega recomendaciones personalizadas de inversión.

## 4. Cálculos
- **Total de ingresos del mes:** Suma de todos los movimientos de tipo ingreso en el mes.
  - *Ejemplo:* Sueldo \$3.200.000 + trabajo extra \$300.000 = **\$3.500.000**.
- **Porcentaje de cada grupo (50/30/20):** `(Suma de gastos del grupo en el mes / Total de ingresos del mes) * 100`.
  - *Ejemplo con ingreso de \$3.500.000:*
    - Esenciales = \$1.680.000 -> `1.680.000 / 3.500.000 * 100` = **48 %** (Verde, <= 50 %).
    - Disfrute = \$1.120.000 -> `1.120.000 / 3.500.000 * 100` = **32 %** (Rojo, > 30 %).
    - Ahorro + colchón + inversión (renta fija y variable) = \$700.000 -> `700.000 / 3.500.000 * 100` = **20 %** (Verde, >= 20 %).
- **Disponible del mes:** `Total ingresos - Total salidas del mes`.
  - *Ejemplo:* \$3.500.000 - (\$1.680.000 + \$1.120.000 + \$700.000) = **\$0** (todo asignado).
- **Meses cubiertos por el colchón:** `Saldo acumulado en colchón / Gastos esenciales del mes`.
  - *Ejemplo:* Colchón acumulado de \$5.040.000 / esenciales de \$1.680.000 = **3,0 meses cubiertos** (dentro del rango mínimo de 3 a 6 meses).

## 5. Errores típicos
- Confundir gastos de disfrute (domicilios o plataformas de streaming) con gastos esenciales.
- No separar el dinero del colchón de emergencia de la cuenta de gastos diarios y terminar gastándolo en gustos.
- Creer que ahorrar es «lo que sobra» a fin de mes en lugar de apartar primero el 20 %.
- Olvidar los gastos pequeños («gastos hormiga») o no clasificar los débitos del extracto bancario.
- Usar el colchón de emergencia para compras planeadas en lugar de verdaderos imprevistos.

## 6. Lo mínimo útil
1. Registrar ingresos y gastos (manualmente o importando extracto CSV) y poder clasificar los movimientos pendientes.
2. Ver el resumen del mes con la regla 50/30/20 y su semáforo verde/rojo por grupo.
3. Ver cuántos meses de gastos esenciales cubre el colchón de emergencia actual.

## 7. Fuera de la versión 1
- Conexión automática con bancos o billeteras digitales.
- Múltiples usuarios, cuentas compartidas o inicio de sesión con contraseña.
- Asesoría automática con IA o recomendaciones de en qué CDT/acción invertir.
- Presupuestos por subcategorías detalladas o alertas por correo/WhatsApp.
