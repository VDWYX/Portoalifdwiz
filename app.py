import os
import secrets
import sqlite3
from contextlib import closing

import requests
from flask import (Flask, abort, flash, jsonify, redirect, render_template,
                   request, session, url_for)

from data import BLOG, GROUPS, INFO, PROFIL, SKILLS, TABS, TITLES, VIDEOS

app = Flask(__name__, static_folder="public/static", static_url_path="/static")
app.config.update(
    SECRET_KEY=os.environ.get("SECRET_KEY") or secrets.token_hex(32),
    MAX_CONTENT_LENGTH=64 * 1024,
    # Di Vercel hanya /tmp yang bisa ditulis (data hilang saat server restart).
    DATABASE="/tmp/pesan.db" if os.environ.get("VERCEL") else os.path.join(app.root_path, "pesan.db"),
)

# Data REST API disimpan di memori (P07)
KARYA = [{"id": i, "judul": TITLES[k], "kategori": g, "gambar": k}
         for i, (g, k) in enumerate(((g, k) for g, ks in GROUPS.items() for k in ks), 1)]


@app.context_processor
def bersama():
    """Variabel yang tersedia di semua template."""
    images = {k: url_for("static", filename=f"img/{k}.webp") for k in TITLES}
    if "csrf" not in session:
        session["csrf"] = secrets.token_hex(16)
    return dict(profil=PROFIL, info=INFO, groups=GROUPS, titles=TITLES, csrf=session["csrf"],
                js_data=dict(images=images, titles=TITLES, groups=GROUPS, info=INFO,
                             tabs=TABS, videos=VIDEOS))


@app.route("/")
def home():
    return render_template("index.html", aktif="home")


@app.route("/projects")
def work():
    return render_template("projects.html", aktif="work")


@app.route("/tv")
def tv():
    return render_template("tv.html", aktif="tv")


@app.route("/buku")
@app.route("/buku/<string:slug>")
def book(slug=None):
    if slug and slug not in GROUPS:
        abort(404)
    return render_template("buku.html", aktif="book", slug=slug or "brand")


@app.route("/about")
def about():
    return render_template("about.html", aktif="about")


@app.route("/skills")
def skills():
    return render_template("skills.html", aktif="skills", skills=SKILLS)


@app.route("/blog")
def blog():
    return render_template("blog.html", aktif="blog", posts=BLOG)


@app.route("/blog/<int:post_id>")
def post(post_id):
    data = next((p for p in BLOG if p["id"] == post_id), None)
    if data is None:
        abort(404)
    return render_template("post.html", aktif="blog", post=data)


def simpan_pesan(nama, email, pesan):
    with closing(sqlite3.connect(app.config["DATABASE"])) as db, db:
        db.execute("CREATE TABLE IF NOT EXISTS pesan(id INTEGER PRIMARY KEY, nama TEXT, "
                   "email TEXT, pesan TEXT, waktu TEXT DEFAULT CURRENT_TIMESTAMP)")
        db.execute("INSERT INTO pesan(nama, email, pesan) VALUES (?, ?, ?)", (nama, email, pesan))


@app.route("/contact", methods=["GET", "POST"])
def contact():
    form = {"nama": "", "email": "", "pesan": ""}
    if request.method == "POST":
        if not secrets.compare_digest(request.form.get("csrf", "").encode(), session.get("csrf", "").encode()):
            abort(400)
        form = {k: request.form.get(k, "").strip() for k in form}
        errors = []
        if len(form["nama"]) < 3:
            errors.append("Nama minimal 3 karakter.")
        nama_email, _, domain = form["email"].partition("@")
        if not nama_email or "." not in domain or " " in form["email"]:
            errors.append("Format email tidak valid.")
        if not 10 <= len(form["pesan"]) <= 1000:
            errors.append("Pesan harus 10 sampai 1000 karakter.")
        if not errors:
            simpan_pesan(**form)
            flash("Pesan terkirim. Terima kasih!", "success")
            return redirect(url_for("contact"))  # Post/Redirect/Get
        for e in errors:
            flash(e, "danger")
    return render_template("contact.html", aktif="contact", form=form)


# ---------- REST API (P07) ----------
def boleh_menulis():
    kunci = os.environ.get("API_KEY", "")
    return bool(kunci) and secrets.compare_digest(request.headers.get("X-API-Key", "").encode(), kunci.encode())


def cari(item_id):
    item = next((k for k in KARYA if k["id"] == item_id), None)
    if item is None:
        abort(404)
    return item


@app.route("/api/karya", methods=["GET", "POST"])
def api_karya():
    if request.method == "GET":
        return jsonify(KARYA)
    if not boleh_menulis():
        return jsonify(error="API key salah atau belum diatur"), 401
    body = request.get_json(silent=True)
    judul = body.get("judul") if isinstance(body, dict) else None
    if not isinstance(judul, str) or not judul.strip():
        return jsonify(error="Field 'judul' wajib diisi"), 400
    item = {"id": max((k["id"] for k in KARYA), default=0) + 1, "judul": judul.strip(),
            "kategori": str(body.get("kategori", "konten")), "gambar": str(body.get("gambar", ""))}
    KARYA.append(item)
    return jsonify(item), 201


@app.route("/api/karya/<int:item_id>", methods=["GET", "PUT", "DELETE"])
def api_karya_item(item_id):
    if request.method != "GET" and not boleh_menulis():
        return jsonify(error="API key salah atau belum diatur"), 401
    item = cari(item_id)
    if request.method == "PUT":
        body = request.get_json(silent=True)
        if not isinstance(body, dict):
            return jsonify(error="Body harus JSON"), 400
        item.update({k: str(v).strip() for k, v in body.items() if k in ("judul", "kategori", "gambar")})
    if request.method == "DELETE":
        KARYA.remove(item)
        return jsonify(pesan="Karya dihapus")
    return jsonify(item)


@app.route("/api/cuaca")
def api_cuaca():
    try:
        r = requests.get("https://api.open-meteo.com/v1/forecast", timeout=5,
                         params={"latitude": -7.80, "longitude": 110.37,
                                 "current": "temperature_2m,wind_speed_10m"})
        r.raise_for_status()
        now = r.json()["current"]
        return jsonify(suhu=now["temperature_2m"], angin=now["wind_speed_10m"])
    except (requests.RequestException, KeyError, ValueError):
        return jsonify(error="Layanan cuaca tidak tersedia"), 503


@app.errorhandler(404)
def tidak_ada(e):
    if request.path.startswith("/api/"):
        return jsonify(error="Data tidak ditemukan"), 404
    return render_template("404.html", aktif=""), 404


if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
