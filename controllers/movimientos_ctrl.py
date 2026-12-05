from datetime import date
from flask import Blueprint, flash, redirect, render_template, request, url_for

from models.datos import (
    actualizar_categoria,
    eliminar_movimiento,
    existe_movimiento,
    insertar_movimiento,
    listar_movimientos,
)
from models.reglas import (
    CATEGORIAS,
    parsear_extracto_csv,
    preparar_lista_movimientos,
    validar_categoria_clasificacion,
    validar_movimiento,
)

movimientos_bp = Blueprint("movimientos", __name__)


@movimientos_bp.route("/movimientos", methods=["GET", "POST"])
def movimientos():
    """Muestra y registra movimientos financieros."""
    if request.method == "POST":
        datos, error = validar_movimiento(
            request.form.get("fecha"),
            request.form.get("descripcion"),
            request.form.get("valor"),
            request.form.get("categoria"),
        )
        if error:
            flash(error, "error")
        else:
            insertar_movimiento(
                datos["fecha"],
                datos["descripcion"],
                datos["tipo"],
                datos["valor"],
                datos["categoria"],
            )
            flash("Movimiento guardado.", "ok")
            return redirect(url_for("movimientos.movimientos"))

    lista = preparar_lista_movimientos(listar_movimientos())
    return render_template(
        "movimientos.html",
        movimientos=lista,
        categorias=CATEGORIAS,
        fecha_hoy=date.today().isoformat(),
    )


@movimientos_bp.route("/importar", methods=["POST"])
@movimientos_bp.route("/movimientos/importar", methods=["POST"])
def importar():
    """Importa movimientos desde un archivo CSV de extracto bancario."""
    archivo = request.files.get("extracto")
    if not archivo or not archivo.filename:
        flash("Debes seleccionar un archivo CSV.", "error")
        return redirect(url_for("movimientos.movimientos"))

    if not archivo.filename.lower().endswith(".csv"):
        flash("El archivo debe tener extensión .csv.", "error")
        return redirect(url_for("movimientos.movimientos"))

    try:
        contenido = archivo.read().decode("utf-8")
    except UnicodeDecodeError:
        try:
            archivo.stream.seek(0)
            contenido = archivo.read().decode("latin-1")
        except Exception:
            flash("No se pudo leer el archivo CSV.", "error")
            return redirect(url_for("movimientos.movimientos"))

    movimientos_csv, error = parsear_extracto_csv(contenido)
    if error:
        flash(error, "error")
        return redirect(url_for("movimientos.movimientos"))

    importados = 0
    duplicados = 0
    for mov in movimientos_csv:
        if existe_movimiento(mov["fecha"], mov["descripcion"], mov["valor"]):
            duplicados += 1
            continue
        insertar_movimiento(
            mov["fecha"],
            mov["descripcion"],
            mov["tipo"],
            mov["valor"],
            mov["categoria"],
        )
        importados += 1

    mensaje = f"Se importaron {importados} movimientos."
    if duplicados:
        mensaje += f" Se omitieron {duplicados} duplicados."
    flash(mensaje, "ok")
    return redirect(url_for("movimientos.movimientos"))


@movimientos_bp.route("/movimientos/<int:movimiento_id>/categoria", methods=["POST"])
@movimientos_bp.route("/movimientos/<int:movimiento_id>/clasificar", methods=["POST"])
def clasificar(movimiento_id):
    """Actualiza la categoría de un movimiento desde la lista."""
    categoria, tipo, error = validar_categoria_clasificacion(
        request.form.get("categoria")
    )
    if error:
        flash(error, "error")
    elif actualizar_categoria(movimiento_id, categoria, tipo):
        flash("Categoría actualizada.", "ok")
    else:
        flash("No se encontró el movimiento.", "error")
    return redirect(url_for("movimientos.movimientos"))


@movimientos_bp.route("/movimientos/<int:movimiento_id>/borrar", methods=["POST"])
def borrar(movimiento_id):
    """Elimina un movimiento existente."""
    if eliminar_movimiento(movimiento_id):
        flash("Movimiento eliminado.", "ok")
    else:
        flash("No se encontró el movimiento.", "error")
    return redirect(url_for("movimientos.movimientos"))
