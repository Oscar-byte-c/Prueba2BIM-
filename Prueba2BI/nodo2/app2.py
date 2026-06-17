from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

conexion = mysql.connector.connect(
    host="Esclavoo",
    user="root",
    password="root123",
    database="informacion"
)

@app.route("/")
def index():
    cursor = conexion.cursor(dictionary=True)
    cursor.execute("SELECT * FROM informacion")
    informacion = cursor.fetchall()
    return render_template("index.html")

@app.route("/agregar", methods=["POST"])
def agregar():
    nombre = request.form["nombre"]
    correo = request.form["correo"]
    formacion = request.form["formacion"]
    experiencia = request.form["experiencia"]

    cursor = conexion.cursor()
    cursor.execute(
        "INSERT INTO informacion (nombre, correo, formacion , experiencia) VALUES (%s, %s, %s, %s)",
        (nombre, correo, formacion, experiencia )
    )
    conexion.commit() # Guarda permanentemente los cambios realizados en la base de datos.

    return redirect("/") #envía al navegador nuevamente a la ruta principal

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=7001, debug=True)