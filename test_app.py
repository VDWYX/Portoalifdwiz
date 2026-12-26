import re

from app import app


def test_halaman():
    c = app.test_client()
    for url in ["/", "/projects", "/tv", "/buku", "/buku/ponpes", "/about", "/skills",
                "/blog", "/blog/1", "/contact", "/api/karya"]:
        assert c.get(url).status_code == 200, url
    for url in ["/tidak-ada", "/buku/x", "/blog/99", "/api/karya/999"]:
        assert c.get(url).status_code == 404, url


def test_form(tmp_path):
    app.config["DATABASE"] = str(tmp_path / "t.db")
    c = app.test_client()
    token = re.search(r'name="csrf" value="(\w+)"', c.get("/contact").text).group(1)
    assert c.post("/contact", data={}).status_code == 400
    salah = c.post("/contact", data={"csrf": token, "nama": "Budi", "email": "x", "pesan": "hai"})
    assert "tidak valid" in salah.text and 'value="Budi"' in salah.text
    ok = c.post("/contact", data={"csrf": token, "nama": "Budi", "email": "b@x.id",
                                  "pesan": "Halo, salam kenal ya."})
    assert ok.status_code == 302


def test_api(monkeypatch):
    c = app.test_client()
    monkeypatch.delenv("API_KEY", raising=False)
    assert c.post("/api/karya", json={"judul": "a"}).status_code == 401
    monkeypatch.setenv("API_KEY", "rahasia")
    h = {"X-API-Key": "rahasia"}
    assert c.post("/api/karya", json=[1], headers=h).status_code == 400
    r = c.post("/api/karya", json={"judul": "Baru"}, headers=h)
    assert r.status_code == 201
    url = f"/api/karya/{r.json['id']}"
    assert c.put(url, json={"judul": "Ubah"}, headers=h).json["judul"] == "Ubah"
    assert c.delete(url, headers=h).status_code == 200
