# DISEÑO.md · Kit de diseño de la app

Este kit ya trae el diseño terminado. El frontend NO inventa estilos: arma las páginas con estos componentes.

## Reglas
- `static/estilos.css` y `templates/base.html` ya existen. No se reescriben ni se les cambian los colores.
- Todas las páginas empiezan con `{% extends "base.html" %}` y ponen su contenido en `{% block contenido %}`.
- Si falta un estilo, se agrega al final de `estilos.css`, sin tocar lo que hay.
- Páginas de la app: `/` es el resumen del mes y `/movimientos` tiene el formulario, el importador y la lista.
- Los mensajes se envían con `flash("texto", "ok")` o `flash("texto", "error")`; `base.html` ya los muestra.
- Los valores en pesos se muestran con punto de miles: `$ 1.845.000`.

## 1. Encabezado de página con selector de mes
```html
<div class="encabezado">
  <div>
    <p class="sobre">Resumen del mes</p>
    <h1>¿Cómo está tu plata?</h1>
  </div>
  <form method="get" class="selector">
    <label for="mes">Mes</label>
    <select id="mes" name="mes" onchange="this.form.submit()">
      <option value="2026-10" selected>2026-10</option>
    </select>
  </form>
</div>
```

## 2. Cifras de resumen (tres tarjetas pequeñas)
```html
<section class="cifras">
  <div class="cifra"><span>Ingresos</span><strong>$ 2.800.000</strong></div>
  <div class="cifra"><span>Imprevistos</span><strong>$ 85.000</strong></div>
  <div class="cifra"><span>Sin asignar</span><strong>$ 247.100</strong></div>
</section>
```

## 3. Tarjetas de indicador (regla 50/30/20)
La clase de color va en la tarjeta: `verde`, `rojo` o `amarillo`. El ancho de la barra es el porcentaje (máximo 100) y la marca `<b>` va en el porcentaje de la meta.
```html
<h2 class="seccion">Regla 50/30/20</h2>
<div class="rejilla">
  <article class="tarjeta indicador rojo">
    <div class="fila">
      <h3>Esenciales</h3>
      <span class="pastilla">Fuera de la meta</span>
    </div>
    <p class="numero">66<small> %</small></p>
    <div class="barra-progreso"><i style="width: 66%"></i><b style="left: 50%"></b></div>
    <p class="detalle"><span>$ 1.845.000</span><span>Meta: máximo 50 %</span></p>
  </article>
  <!-- una tarjeta igual para Disfrute y otra para Ahorro e inversión -->
</div>
```
Textos de la pastilla: «Vas bien» (verde) y «Fuera de la meta» (rojo).

## 4. Tarjeta del colchón
Igual a un indicador, con la clase `ancho-total`. La barra va hacia 6 meses (ancho = meses ÷ 6 × 100) y la marca en 50 % señala los 3 meses.
```html
<h2 class="seccion">Colchón de emergencia</h2>
<article class="tarjeta indicador ancho-total rojo">
  <div class="fila">
    <h3>Si te quedas sin ingresos, te alcanza para</h3>
    <span class="pastilla">Insuficiente</span>
  </div>
  <p class="numero">0,4<small> meses</small></p>
  <div class="barra-progreso"><i style="width: 7%"></i><b style="left: 50%"></b></div>
  <p class="detalle"><span>Guardado: $ 800.000</span><span>Mínimo (3 meses): $ 5.670.000 · Ideal (6 meses): $ 11.340.000</span></p>
</article>
```
Pastillas: «Insuficiente» (rojo, menos de 3), «Vas en camino» (amarillo, de 3 a 6) y «Colchón completo» (verde, 6 o más).

## 5. Formulario de nuevo movimiento con el importador
Todo dentro de UNA sola tarjeta. Los campos van en una fila; el CSS los acomoda solo en celular.
```html
<section class="tarjeta">
  <h2>Nuevo movimiento</h2>
  <form method="post" class="formulario">
    <label>Fecha <input type="date" name="fecha" required></label>
    <label class="crece">Descripción <input type="text" name="descripcion" placeholder="Mercado de la semana" required></label>
    <label>Valor <input type="number" name="valor" min="1" step="1" placeholder="85000" required></label>
    <label>Categoría
      <select name="categoria" required>
        <option value="">Elegir</option>
        <option value="ingreso">Ingreso</option>
        <option value="esenciales">Esenciales</option>
      </select>
    </label>
    <button type="submit" class="boton">Guardar</button>
  </form>
  <details class="importar">
    <summary>Importar el extracto del banco (CSV)</summary>
    <form method="post" action="/importar" enctype="multipart/form-data" class="formulario">
      <label class="crece">Archivo <input type="file" name="extracto" accept=".csv" required></label>
      <button type="submit" class="boton suave">Importar</button>
    </form>
    <p class="ayuda">Los gastos importados quedan «por clasificar» hasta que les elijas una categoría.</p>
  </details>
</section>
```

## 6. Lista de movimientos
Una sola tarjeta con todas las filas. La fila con clase `pendiente` resalta lo que falta por clasificar; el valor de un ingreso lleva la clase `entra`.
```html
<section class="tarjeta sin-relleno">
  <ul class="lista">
    <li>
      <div class="quien"><strong>Arriendo apartamento</strong><span>2026-10-03</span></div>
      <form method="post" action="/movimientos/1/categoria" class="categoria">
        <select name="categoria" onchange="this.form.submit()">
          <option value="esenciales" selected>Esenciales</option>
        </select>
      </form>
      <span class="valor">− $ 1.100.000</span>
      <form method="post" action="/movimientos/1/borrar">
        <button type="submit" class="quitar" title="Borrar">×</button>
      </form>
    </li>
    <li class="pendiente">
      <div class="quien"><strong>Supermercado</strong><span>2026-10-04</span></div>
      <form method="post" action="/movimientos/2/categoria" class="categoria">
        <select name="categoria" onchange="this.form.submit()">
          <option value="por clasificar" selected>Por clasificar</option>
        </select>
      </form>
      <span class="valor">− $ 135.000</span>
      <form method="post" action="/movimientos/2/borrar">
        <button type="submit" class="quitar" title="Borrar">×</button>
      </form>
    </li>
  </ul>
</section>
```

## 7. Avisos y estado vacío
```html
<p class="aviso alerta">Tienes $ 135.000 en gastos por clasificar.</p>
<section class="vacio">
  <h2>Todavía no hay movimientos</h2>
  <p>Registra el primero o importa un extracto.</p>
  <a class="boton" href="/movimientos">Ir a movimientos</a>
</section>
```
