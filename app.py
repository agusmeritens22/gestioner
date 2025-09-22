from flask import Flask, render_template

app = Flask(__name__)

# ---------------------------
# HOME / DASHBOARD
# ---------------------------
@app.route("/")
def dashboard():
    return render_template("placeholder.html", title="Dashboard")


# ---------------------------
# CLIENTES
# ---------------------------
@app.route("/clientes/nuevo")
def clientes_nuevo():
    return render_template("placeholder.html", title="Nuevo Cliente")

@app.route("/clientes")
def clientes_index():
    return render_template("placeholder.html", title="Listado de Clientes")


# ---------------------------
# VENTAS
# ---------------------------
@app.route("/ventas/nuevo")
def ventas_nuevo():
    return render_template("placeholder.html", title="Nuevo Pedido")

@app.route("/ventas/pendientes")
def ventas_pendientes():
    return render_template("placeholder.html", title="Ventas Pendientes")

@app.route("/ventas/finalizados")
def ventas_finalizados():
    return render_template("placeholder.html", title="Ventas Finalizadas")


# ---------------------------
# COMPRAS
# ---------------------------
@app.route("/compras/productos")
def compras_productos():
    return render_template("placeholder.html", title="Productos")

@app.route("/compras/stock")
def compras_stock():
    return render_template("placeholder.html", title="Stock")

@app.route("/compras/deposito")
def compras_deposito():
    return render_template("placeholder.html", title="Depósito")


# ---------------------------
# MAIN
# ---------------------------
if __name__ == "__main__":
    app.run(debug=True)
