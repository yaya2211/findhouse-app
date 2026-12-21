import urllib.parse

from flask import Blueprint, render_template, request

explore_bp = Blueprint("explore", __name__)


@explore_bp.route("/jelajah")
def jelajah():
    kota = request.args.get("kota", "").strip()[:60]
    q = urllib.parse.quote_plus(f"kos di {kota}")
    links = [
        ("Google Maps", f"https://www.google.com/maps/search/?api=1&query={q}"),
        ("Mamikos", f"https://www.google.com/search?q=site%3Amamikos.com+{q}"),
        ("InfoKost", f"https://www.google.com/search?q=site%3Ainfokost.id+{q}"),
    ] if kota else []
    return render_template("jelajah.html", kota=kota, links=links)