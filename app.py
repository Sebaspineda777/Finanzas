from flask import Flask

from controllers.movimientos_ctrl import movimientos_bp
from controllers.resumen_ctrl import resumen_bp
from models.datos import inicializar_bd

app = Flask(__name__)
app.secret_key = "clave-local-taller-salud-financiera"

inicializar_bd()
app.register_blueprint(resumen_bp)
app.register_blueprint(movimientos_bp)


if __name__ == "__main__":
    app.run(debug=True)
