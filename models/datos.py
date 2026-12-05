import os
import sqlite3

if os.environ.get("VERCEL"):
    RUTA_BD = "/tmp/datos.db"
else:
    RUTA_BD = os.path.join(os.path.dirname(os.path.dirname(__file__)), "datos.db")


def _conectar():
    """Abre una conexión a SQLite con filas tipo diccionario."""
    conexion = sqlite3.connect(RUTA_BD)
    conexion.row_factory = sqlite3.Row
    return conexion


def inicializar_bd():
    """Crea la tabla movimientos si aún no existe."""
    with _conectar() as conexion:
        conexion.execute(
            """
            CREATE TABLE IF NOT EXISTS movimientos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                fecha TEXT NOT NULL,
                descripcion TEXT NOT NULL,
                tipo TEXT NOT NULL,
                valor REAL NOT NULL,
                categoria TEXT NOT NULL
            )
            """
        )


def insertar_movimiento(fecha, descripcion, tipo, valor, categoria):
    """Inserta un movimiento y devuelve su id."""
    with _conectar() as conexion:
        cursor = conexion.execute(
            """
            INSERT INTO movimientos (fecha, descripcion, tipo, valor, categoria)
            VALUES (?, ?, ?, ?, ?)
            """,
            (fecha, descripcion, tipo, valor, categoria),
        )
        return cursor.lastrowid


def listar_movimientos():
    """Devuelve todos los movimientos ordenados del más reciente al más antiguo."""
    with _conectar() as conexion:
        filas = conexion.execute(
            """
            SELECT id, fecha, descripcion, tipo, valor, categoria
            FROM movimientos
            ORDER BY fecha DESC, id DESC
            """
        ).fetchall()
        return [dict(fila) for fila in filas]


def eliminar_movimiento(movimiento_id):
    """Elimina un movimiento por id y devuelve True si existía."""
    with _conectar() as conexion:
        cursor = conexion.execute(
            "DELETE FROM movimientos WHERE id = ?",
            (movimiento_id,),
        )
        return cursor.rowcount > 0


def listar_meses_disponibles():
    """Devuelve la lista de meses (YYYY-MM) con movimientos, del más reciente al más antiguo."""
    with _conectar() as conexion:
        filas = conexion.execute(
            """
            SELECT DISTINCT substr(fecha, 1, 7) AS mes
            FROM movimientos
            ORDER BY mes DESC
            """
        ).fetchall()
        return [fila["mes"] for fila in filas]


def listar_movimientos_por_mes(mes):
    """Devuelve los movimientos de un mes específico (YYYY-MM)."""
    with _conectar() as conexion:
        filas = conexion.execute(
            """
            SELECT id, fecha, descripcion, tipo, valor, categoria
            FROM movimientos
            WHERE substr(fecha, 1, 7) = ?
            ORDER BY fecha DESC, id DESC
            """,
            (mes,),
        ).fetchall()
        return [dict(fila) for fila in filas]


def obtener_saldo_colchon():
    """Devuelve la suma histórica acumulada en la categoría colchon."""
    with _conectar() as conexion:
        fila = conexion.execute(
            """
            SELECT COALESCE(SUM(valor), 0) AS total
            FROM movimientos
            WHERE categoria = 'colchon'
            """
        ).fetchone()
        return float(fila["total"])


def existe_movimiento(fecha, descripcion, valor):
    """Indica si ya existe un movimiento con la misma fecha, descripción y valor."""
    with _conectar() as conexion:
        fila = conexion.execute(
            """
            SELECT 1
            FROM movimientos
            WHERE fecha = ? AND descripcion = ? AND valor = ?
            LIMIT 1
            """,
            (fecha, descripcion, valor),
        ).fetchone()
        return fila is not None


def actualizar_categoria(movimiento_id, categoria, tipo):
    """Actualiza la categoría y el tipo de un movimiento existente."""
    with _conectar() as conexion:
        cursor = conexion.execute(
            """
            UPDATE movimientos
            SET categoria = ?, tipo = ?
            WHERE id = ?
            """,
            (categoria, tipo, movimiento_id),
        )
        return cursor.rowcount > 0


