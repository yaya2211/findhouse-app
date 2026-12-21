import sqlite3

from flask import Blueprint, abort, flash, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

from backend.routes import get_db

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    houses = get_db().execute("SELECT * FROM houses ORDER BY id DESC").fetchall()
    return render_template("index.html", houses=houses)


@main_bp.route("/detail/<int:house_id>")
def detail(house_id):
    house = get_db().execute(
        "SELECT houses.*, users.username AS owner_name FROM houses "
        "JOIN users ON users.id = houses.owner_id WHERE houses.id = ?",
        (house_id,)).fetchone()
    if house is None:
        abort(404)
    return render_template("detail.html", house=house)


@main_bp.route("/auth", methods=["GET", "POST"])
def auth():
    if request.method == "POST":
        db = get_db()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if request.form.get("action") == "register":
            username = request.form.get("username", "").strip()
            if not username or not email or len(password) < 8:
                flash("Lengkapi data. Password minimal 8 karakter.")
                return redirect(url_for("main.auth"))
            try:
                db.execute("INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
                           (username, email, generate_password_hash(password)))
                db.commit()
                flash("Akun berhasil dibuat, silakan masuk.")
            except sqlite3.IntegrityError:
                flash("Email sudah terdaftar.")
            return redirect(url_for("main.auth"))

        user = db.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
        if user and check_password_hash(user["password"], password):
            session.clear()
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            return redirect(url_for("main.index"))
        flash("Email atau password salah.")
        return redirect(url_for("main.auth"))

    return render_template("auth.html")


@main_bp.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("main.auth"))