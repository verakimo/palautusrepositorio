import os
import secrets

from flask import Flask, abort, flash, redirect, render_template, request, session, url_for

from web_peli import PELIMUODOT, SIIRTO_NIMET, WebPeli


app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)
pelit = {}


def _hae_peli():
    pelitunniste = session.get("pelitunniste")
    if pelitunniste is None:
        return None
    return pelit.get(pelitunniste)


@app.get("/")
def index():
    return render_template(
        "index.html",
        peli=_hae_peli(),
        pelimuodot=PELIMUODOT,
        siirto_nimet=SIIRTO_NIMET,
    )


@app.post("/uusi-ottelu")
def uusi_ottelu():
    pelimuoto = request.form.get("pelimuoto")
    if pelimuoto not in PELIMUODOT:
        abort(400)

    vanha_tunniste = session.get("pelitunniste")
    if vanha_tunniste is not None:
        pelit.pop(vanha_tunniste, None)

    pelitunniste = secrets.token_urlsafe(24)
    pelit[pelitunniste] = WebPeli(pelimuoto)
    session["pelitunniste"] = pelitunniste
    return redirect(url_for("index"))


@app.post("/siirto")
def siirto():
    peli = _hae_peli()
    if peli is None:
        return redirect(url_for("index"))

    valittu_siirto = request.form.get("siirto")
    try:
        if peli.pelimuoto == "a" and peli.siirto_odottaa is not None:
            peli.viimeistele_kierros(valittu_siirto)
        else:
            peli.aloita_kierros(valittu_siirto)
    except ValueError as virhe:
        flash(str(virhe), "virhe")

    return redirect(url_for("index"))


@app.post("/lopeta")
def lopeta():
    pelitunniste = session.pop("pelitunniste", None)
    if pelitunniste is not None:
        pelit.pop(pelitunniste, None)
    return redirect(url_for("index"))


if __name__ == "__main__":
    portti = int(os.environ.get("PORT", "8000"))
    if portti == 5000:
        raise SystemExit("Portti 5000 ei ole käytettävissä. Valitse esimerkiksi 8000.")

    app.run(
        host=os.environ.get("HOST", "127.0.0.1"),
        port=portti,
        debug=False,
    )