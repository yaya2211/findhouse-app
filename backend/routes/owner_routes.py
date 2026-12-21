from flask import Blueprint, abort, flash, redirect, render_template, request, session, url_for

from backend.routes import get_db

owner_bp = Blueprint("owner", __name__, url_prefix="/dashboard")

FIELDS = ["name", "category", "location", "price", "phone", "image", "description"]


@owner_bp.before_request
def require_login():
    if "user_id" not in session:
        flash("Silakan masuk dulu.")
        return redirect(url_for("main.auth"))


def own_house(house_id):
    house = get_db().execute("SELECT * FROM houses WHERE id = ? AND owner_id = ?",
                             (house_id, session["user_id"])).fetchone()
    if house is None:
        abort(404)
    return house


def read_form():
    data = {f: request.form.get(f, "").strip() for f in FIELDS}
    phone = "".join(c for c in data["phone"] if c.isdigit())
    if phone.startswith("0"):
        phone = "62" + phone[1:]
    data["phone"] = phone
    return data


@owner_bp.route("/", methods=["GET", "POST"])
@owner_bp.route("/edit/<int:house_id>", methods=["GET", "POST"])
def dashboard(house_id=None):
    db = get_db()
    house = own_house(house_id) if house_id else None

    if request.method == "POST":
        data = read_form()
        if not all(data[f] for f in ["name", "category", "location", "price", "phone"]):
            flash("Nama, kategori, lokasi, harga, dan nomor WA wajib diisi.")
            return redirect(request.path)
        values = [data[f] for f in FIELDS]
        if house:
            sets = ", ".join(f"{f} = ?" for f in FIELDS)
            db.execute(f"UPDATE houses SET {sets} WHERE id = ?", values + [house_id])
        else:
            db.execute(f"INSERT INTO houses (owner_id, {', '.join(FIELDS)}) "
                       "VALUES (?, ?, ?, ?, ?, ?, ?, ?)", [session["user_id"]] + values)
        db.commit()
        flash("Data tersimpan.")
        return redirect(url_for("owner.dashboard"))

    houses = db.execute("SELECT * FROM houses WHERE owner_id = ? ORDER BY id DESC",
                        (session["user_id"],)).fetchall()
    return render_template("dashboard.html", houses=houses, house=house)


@owner_bp.route("/delete/<int:house_id>", methods=["POST"])
def delete(house_id):
    own_house(house_id)
    db = get_db()
    db.execute("DELETE FROM houses WHERE id = ?", (house_id,))
    db.commit()
    flash("Data dihapus.")
    return redirect(url_for("owner.dashboard"))
