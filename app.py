import os
import secrets

from flask import Flask, abort, request, session

from backend.routes import close_db, init_db
from backend.routes.main_routes import main_bp
from backend.routes.explore_routes import explore_bp
from backend.routes.owner_routes import owner_bp

app = Flask(__name__, template_folder="frontend/templates", static_folder="frontend/static")
# Di server/Vercel, isi environment variable SECRET_KEY
app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)

app.register_blueprint(main_bp)
app.register_blueprint(owner_bp)
app.register_blueprint(explore_bp)
app.teardown_appcontext(close_db)


def csrf_token():
    if "csrf" not in session:
        session["csrf"] = secrets.token_hex(16)
    return session["csrf"]


app.jinja_env.globals["csrf_token"] = csrf_token


@app.before_request
def check_csrf():
    if request.method == "POST" and request.form.get("csrf") != session.get("csrf", ""):
        abort(400)


init_db()

if __name__ == "__main__":
    app.run(debug=True)