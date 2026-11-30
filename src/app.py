import math
import os

from flask import Flask, flash, redirect, render_template, request, url_for

from varastot import Varastot


def _luku(kentta):
    """Palauttaa lomakekentän arvon lukuna tai None, jos se ei ole luku."""
    try:
        arvo = float(request.form.get(kentta, ""))
    except (TypeError, ValueError):
        return None
    if not math.isfinite(arvo):
        return None
    return arvo


def _luonnin_virhe(nimi, tilavuus):
    if not nimi:
        return "Nimi ei saa olla tyhjä."
    if tilavuus is None:
        return "Tilavuus pitää antaa lukuna."
    if tilavuus < 0:
        return "Tilavuus ei saa olla negatiivinen."
    return None


def _maaran_virhe(maara):
    if maara is None:
        return "Määrä pitää antaa lukuna."
    if maara < 0:
        return "Määrä ei saa olla negatiivinen."
    return None


def _luo_varasto(varastot, nimi, tilavuus):
    try:
        varastot.luo(nimi, tilavuus)
        flash(f"Varasto {nimi} luotu.")
    except ValueError as poikkeus:
        flash(str(poikkeus))


def _muuta_saldoa(varastot, nimi, maara, lisaa):
    try:
        varasto = varastot.hae(nimi)
    except ValueError as poikkeus:
        flash(str(poikkeus))
        return
    if lisaa:
        varasto.lisaa_varastoon(maara)
    else:
        varasto.ota_varastosta(maara)


def _rekisteroi_etusivu(app):
    @app.get("/")
    def index():
        return render_template("index.html", varastot=app.varastot.kaikki())


def _rekisteroi_luonti(app):
    @app.post("/varastot")
    def luo_varasto():
        nimi = request.form.get("nimi", "").strip()
        tilavuus = _luku("tilavuus")
        virhe = _luonnin_virhe(nimi, tilavuus)
        if virhe:
            flash(virhe)
        else:
            _luo_varasto(app.varastot, nimi, tilavuus)
        return redirect(url_for("index"))


def _rekisteroi_saldot(app):
    def _kasittele_maara(nimi, lisaa):
        maara = _luku("maara")
        virhe = _maaran_virhe(maara)
        if virhe:
            flash(virhe)
        else:
            _muuta_saldoa(app.varastot, nimi, maara, lisaa)
        return redirect(url_for("index"))

    @app.post("/varastot/<nimi>/lisaa")
    def lisaa_tavaraa(nimi):
        return _kasittele_maara(nimi, True)

    @app.post("/varastot/<nimi>/ota")
    def ota_tavaraa(nimi):
        return _kasittele_maara(nimi, False)


def create_app():
    app = Flask(__name__)
    app.secret_key = os.environ.get("SECRET_KEY", "ohtuvarasto-kehitys")
    app.varastot = Varastot()
    _rekisteroi_etusivu(app)
    _rekisteroi_luonti(app)
    _rekisteroi_saldot(app)
    return app


if __name__ == "__main__":  # pragma: no cover
    create_app().run(port=5000)
