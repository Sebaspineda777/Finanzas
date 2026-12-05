import os
from datetime import date
from flask import Blueprint, render_template, request

from models.datos import (
    listar_meses_disponibles,
    listar_movimientos_por_mes,
    obtener_saldo_colchon,
)
from models.reglas import calcular_resumen_mes

resumen_bp = Blueprint("resumen", __name__)


@resumen_bp.route("/")
def resumen():
    """Muestra el resumen mensual 50/30/20 y la cobertura del colchón."""
    meses = listar_meses_disponibles()
    mes_actual = date.today().strftime("%Y-%m")
    mes_defecto = meses[0] if meses else mes_actual
    mes = (request.args.get("mes") or mes_defecto).strip()

    if mes and mes not in meses and meses:
        mes = mes_defecto
    if not meses:
        meses = [mes_actual]

    movimientos_mes = listar_movimientos_por_mes(mes)
    saldo_colchon = obtener_saldo_colchon()
    datos_resumen = calcular_resumen_mes(movimientos_mes, saldo_colchon)

    return render_template(
        "resumen.html",
        mes=mes,
        meses=meses,
        resumen=datos_resumen,
        es_vercel=bool(os.environ.get("VERCEL")),
    )
