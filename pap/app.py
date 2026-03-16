from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "migalhas_secret"


# HOME
@app.route("/")
def home():

    if "user" not in session:
        return redirect("/login")

    return render_template("home.html")


# LOGIN
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect("dados.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password)
        )

        user = cursor.fetchone()

        conn.close()

        if user:
            session["user"] = username
            return redirect("/")
        else:
            return render_template("login.html", erro="Login inválido")

    return render_template("login.html")


# REGISTO
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect("dados.db")
        cursor = conn.cursor()

        try:

            cursor.execute(
                "INSERT INTO users(username,password) VALUES(?,?)",
                (username, password)
            )

            conn.commit()

        except:
            return render_template("register.html", erro="Utilizador já existe")

        conn.close()

        return redirect("/login")

    return render_template("register.html")


# LOGOUT
@app.route("/logout")
def logout():

    session.pop("user", None)

    return redirect("/login")


# FAVORITOS
@app.route("/favorito", methods=["POST"])
def favorito():

    if "user" not in session:
        return redirect("/login")

    produto = request.form["produto"]
    imagem = request.form["imagem"]
    user = session["user"]

    conn = sqlite3.connect("dados.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO favoritos (user, produto, imagem) VALUES (?, ?, ?)",
        (user, produto, imagem)
    )

    conn.commit()
    conn.close()

    return redirect("/favoritos")

@app.route("/favoritos")
def favoritos():

    if "user" not in session:
        return redirect("/login")

    conn = sqlite3.connect("dados.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT produto, imagem FROM favoritos WHERE user=?",
        (session["user"],)
    )

    favoritos = cursor.fetchall()

    conn.close()

    return render_template("favoritos.html", favoritos=favoritos)


# RESERVAS
@app.route("/reservar", methods=["POST"])
def reservar():

    if "user" not in session:
        return redirect("/login")

    produto = request.form["produto"]
    imagem = request.form["imagem"]
    user = session["user"]

    conn = sqlite3.connect("dados.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO reservas (user, produto, imagem) VALUES (?, ?, ?)",
        (user, produto, imagem)
    )

    conn.commit()
    conn.close()

    return redirect("/reservas")

@app.route("/reservas")
def reservas():

    if "user" not in session:
        return redirect("/login")

    conn = sqlite3.connect("dados.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT produto, imagem FROM reservas WHERE user=?",
        (session["user"],)
    )

    reservas = cursor.fetchall()

    conn.close()

    return render_template("reservas.html", reservas=reservas)

# ALERTAS
@app.route("/alertas")
def alertas():

    if "user" not in session:
        return redirect("/login")

    return render_template("alertas.html")


if __name__ == "__main__":
    app.run(debug=True)