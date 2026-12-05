import csv
import io
from datetime import datetime

CATEGORIAS = [
    ("ingreso", "Ingreso"),
    ("esenciales", "Esenciales"),
    ("disfrute", "Disfrute"),
    ("ahorro", "Ahorro"),
    ("colchon", "Colchón"),
    ("renta_fija", "Renta fija"),
    ("renta_variable", "Renta variable"),
    ("imprevistos", "Imprevistos"),
]

NOMBRES_CATEGORIAS = dict(CATEGORIAS)
NOMBRES_CATEGORIAS["por_clasificar"] = "Por clasificar"


def formatear_pesos(valor):
    """Formatea un número en pesos colombianos con punto de miles."""
    entero = int(round(float(valor)))
    return "$ " + f"{entero:,}".replace(",", ".")


def validar_movimiento(fecha, descripcion, valor_texto, categoria):
    """Valida los campos del formulario y devuelve (datos_limpios, error)."""
    fecha = (fecha or "").strip()
    descripcion = (descripcion or "").strip()
    valor_texto = (valor_texto or "").strip()
    categoria = (categoria or "").strip()

    if not fecha:
        return None, "Debes ingresar una fecha."
    try:
        datetime.strptime(fecha, "%Y-%m-%d")
    except ValueError:
        return None, "La fecha debe tener formato AAAA-MM-DD."

    if not descripcion:
        return None, "La descripción no puede estar vacía."

    if not valor_texto:
        return None, "Debes ingresar un valor."
    try:
        valor = float(valor_texto.replace(",", "."))
    except ValueError:
        return None, "El valor debe ser numérico."
    if valor <= 0:
        return None, "El valor debe ser mayor que cero."

    if categoria not in dict(CATEGORIAS):
        return None, "Debes elegir una categoría válida."

    tipo = "ingreso" if categoria == "ingreso" else "gasto"
    return {
        "fecha": fecha,
        "descripcion": descripcion,
        "tipo": tipo,
        "valor": valor,
        "categoria": categoria,
    }, None


def preparar_lista_movimientos(movimientos):
    """Prepara los movimientos para mostrar en la vista sin cálculos en plantilla."""
    lista = []
    for mov in movimientos:
        item = dict(mov)
        item["valor_formateado"] = formatear_pesos(mov["valor"])
        item["categoria_nombre"] = NOMBRES_CATEGORIAS.get(
            mov["categoria"], mov["categoria"]
        )
        lista.append(item)
    return lista


def _construir_tarjeta_meta(nombre, monto, ingresos, meta_pct, es_maximo):
    """Construye los datos ya formateados de una tarjeta de la regla 50/30/20."""
    porcentaje = int(round((monto / ingresos) * 100))
    cumple = porcentaje <= meta_pct if es_maximo else porcentaje >= meta_pct
    return {
        "nombre": nombre,
        "monto": formatear_pesos(monto),
        "porcentaje": porcentaje,
        "barra": min(porcentaje, 100),
        "meta_pct": meta_pct,
        "meta_texto": f"Meta: máximo {meta_pct} %" if es_maximo else f"Meta: mínimo {meta_pct} %",
        "color": "verde" if cumple else "rojo",
        "pastilla": "Vas bien" if cumple else "Fuera de la meta",
    }


def calcular_resumen_mes(movimientos_mes, saldo_colchon):
    """Calcula cifras del mes, regla 50/30/20 y cobertura del colchón."""
    ingresos = sum(m["valor"] for m in movimientos_mes if m["tipo"] == "ingreso")
    gastos = sum(m["valor"] for m in movimientos_mes if m["tipo"] == "gasto")
    disponible = ingresos - gastos

    por_categoria = {}
    for m in movimientos_mes:
        if m["tipo"] == "gasto":
            cat = m["categoria"]
            por_categoria[cat] = por_categoria.get(cat, 0.0) + m["valor"]

    esenciales = por_categoria.get("esenciales", 0.0)
    disfrute = por_categoria.get("disfrute", 0.0)
    ahorro_inversion = (
        por_categoria.get("ahorro", 0.0)
        + por_categoria.get("colchon", 0.0)
        + por_categoria.get("renta_fija", 0.0)
        + por_categoria.get("renta_variable", 0.0)
    )
    imprevistos = por_categoria.get("imprevistos", 0.0)
    sin_asignar = por_categoria.get("por_clasificar", 0.0)

    sin_ingresos = ingresos <= 0
    indicadores = []
    if not sin_ingresos:
        indicadores = [
            _construir_tarjeta_meta("Esenciales", esenciales, ingresos, 50, True),
            _construir_tarjeta_meta("Disfrute", disfrute, ingresos, 30, True),
            _construir_tarjeta_meta(
                "Ahorro e inversión", ahorro_inversion, ingresos, 20, False
            ),
        ]

    colchon = {"sin_esenciales": esenciales <= 0}
    if not colchon["sin_esenciales"]:
        meses = saldo_colchon / esenciales
        if meses < 3:
            color_colchon = "rojo"
            pastilla_colchon = "Insuficiente"
        elif meses < 6:
            color_colchon = "amarillo"
            pastilla_colchon = "Vas en camino"
        else:
            color_colchon = "verde"
            pastilla_colchon = "Colchón completo"

        colchon.update(
            {
                "meses_texto": f"{meses:.1f}".replace(".", ","),
                "barra": min(int(round((meses / 6) * 100)), 100),
                "color": color_colchon,
                "pastilla": pastilla_colchon,
                "guardado": formatear_pesos(saldo_colchon),
                "minimo_3m": formatear_pesos(esenciales * 3),
                "ideal_6m": formatear_pesos(esenciales * 6),
            }
        )

    return {
        "tiene_movimientos": len(movimientos_mes) > 0,
        "sin_ingresos": sin_ingresos,
        "ingresos": formatear_pesos(ingresos),
        "gastos": formatear_pesos(gastos),
        "disponible": formatear_pesos(disponible),
        "imprevistos": formatear_pesos(imprevistos),
        "sin_asignar_valor": sin_asignar,
        "sin_asignar": formatear_pesos(sin_asignar),
        "indicadores": indicadores,
        "colchon": colchon,
    }


def validar_categoria_clasificacion(categoria):
    """Valida una categoría para reclasificar un movimiento y devuelve (categoria, tipo, error)."""
    categoria = (categoria or "").strip()
    if categoria not in NOMBRES_CATEGORIAS:
        return None, None, "Debes elegir una categoría válida."
    tipo = "ingreso" if categoria == "ingreso" else "gasto"
    return categoria, tipo, None


def parsear_extracto_csv(contenido_texto):
    """Valida y parsea un CSV separado por ';' con fecha, descripcion, valor y saldo."""
    texto = (contenido_texto or "").lstrip("\ufeff").strip()
    if not texto:
        return None, "El archivo CSV está vacío."

    lector = csv.DictReader(io.StringIO(texto), delimiter=";")
    if not lector.fieldnames:
        return None, "No se encontraron encabezados en el archivo CSV."

    columnas = {col.strip().lower() for col in lector.fieldnames if col}
    requeridas = {"fecha", "descripcion", "valor", "saldo"}
    if not requeridas.issubset(columnas):
        return (
            None,
            "El archivo CSV debe usar ';' como separador y tener las columnas: fecha, descripcion, valor y saldo.",
        )

    movimientos = []
    for num_fila, fila in enumerate(lector, start=2):
        fila_limpia = {
            (k.strip().lower() if k else ""): (v.strip() if v else "")
            for k, v in fila.items()
        }
        fecha = fila_limpia.get("fecha", "")
        descripcion = fila_limpia.get("descripcion", "")
        valor_texto = fila_limpia.get("valor", "")

        if not fecha or not descripcion or not valor_texto:
            return None, f"La fila {num_fila} tiene campos vacíos."

        try:
            datetime.strptime(fecha, "%Y-%m-%d")
        except ValueError:
            return None, f"La fila {num_fila} tiene una fecha inválida ({fecha})."

        try:
            valor_num = float(valor_texto.replace(",", "."))
        except ValueError:
            return None, f"La fila {num_fila} tiene un valor no numérico ({valor_texto})."

        if valor_num == 0:
            continue

        if valor_num > 0:
            tipo = "ingreso"
            categoria = "ingreso"
        else:
            tipo = "gasto"
            categoria = "por_clasificar"

        movimientos.append(
            {
                "fecha": fecha,
                "descripcion": descripcion,
                "tipo": tipo,
                "valor": abs(valor_num),
                "categoria": categoria,
            }
        )

    if not movimientos:
        return None, "El archivo CSV no contiene movimientos válidos."

    return movimientos, None


