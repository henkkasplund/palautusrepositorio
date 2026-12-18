"""Flask-käyttöliittymä kivi-paperi-sakset-pelille."""

import os
import secrets
from uuid import uuid4

from flask import Flask, redirect, render_template, request, session, url_for

from luo_peli import luo_peli
from tuomari import Tuomari


SIIRROT = {
    "k": "Kivi",
    "p": "Paperi",
    "s": "Sakset",
}
PELIMUODOT = {
    "a": "Pelaaja vastaan pelaaja",
    "b": "Tekoäly",
    "c": "Parannettu tekoäly",
}


def create_app(test_config=None):
    app = Flask(__name__)
    app.config.from_mapping(SECRET_KEY=os.environ.get("FLASK_SECRET_KEY"))
    if test_config:
        app.config.update(test_config)
    if not app.config.get("SECRET_KEY"):
        app.config["SECRET_KEY"] = secrets.token_hex()
        print(
            "VAROITUS: FLASK_SECRET_KEY ei ole asetettu. "
            "Istunnot nollautuvat sovelluksen uudelleenkäynnistyksessä."
        )

    pelit = {}
    app.extensions["pelit"] = pelit

    def aktiivinen_peli():
        peli_id = session.get("peli_id")
        return pelit.get(peli_id)

    @app.get("/")
    def etusivu():
        peli = aktiivinen_peli()
        tila = pelit.get(session.get("peli_id")) if peli else None
        return render_template(
            "index.html",
            peli=tila,
            pelimuodot=PELIMUODOT,
            siirrot=SIIRROT,
        )

    @app.post("/uusi-peli")
    def uusi_peli():
        pelimuoto = request.form.get("pelimuoto", "")
        peli = luo_peli(pelimuoto)
        if peli is None:
            return redirect(url_for("etusivu"))

        vanha_peli_id = session.get("peli_id")
        if vanha_peli_id:
            pelit.pop(vanha_peli_id, None)
        peli_id = str(uuid4())
        pelit[peli_id] = {
            "peli": peli,
            "pelimuoto": pelimuoto,
            "nimi": PELIMUODOT[pelimuoto],
            "tuomari": Tuomari(),
            "odottava_siirto": None,
            "viesti": "Valitse ensimmäinen siirtosi.",
            "historia": [],
        }
        peli.tuomari = pelit[peli_id]["tuomari"]
        session["peli_id"] = peli_id
        return redirect(url_for("etusivu"))

    @app.post("/siirto")
    def siirto():
        tila = aktiivinen_peli()
        valittu = request.form.get("siirto", "")
        if tila is None or valittu not in SIIRROT:
            return redirect(url_for("etusivu"))

        if tila["peli"].peli_paattynyt():
            return redirect(url_for("etusivu"))

        if tila["pelimuoto"] == "a":
            if tila["odottava_siirto"] is None:
                tila["odottava_siirto"] = valittu
                tila["viesti"] = "Ensimmäinen siirto on lukittu. Toisen pelaajan vuoro."
            else:
                eka = tila["odottava_siirto"]
                toka = valittu
                ennen = pisteet_tilanteesta(tila)
                tila["peli"].pelaa_kierros(eka, toka)
                tila["historia"].insert(0, kierroksen_tulos(tila, ennen, eka, toka))
                tila["odottava_siirto"] = None
                paivita_pelin_tila(tila)
        else:
            ennen = pisteet_tilanteesta(tila)
            eka, toka, _ = tila["peli"].pelaa_kierros(valittu)
            tila["historia"].insert(0, kierroksen_tulos(tila, ennen, eka, toka))
            paivita_pelin_tila(tila)

        tila["historia"] = tila["historia"][:10]
        return redirect(url_for("etusivu"))

    @app.post("/lopeta")
    def lopeta():
        peli_id = session.pop("peli_id", None)
        if peli_id:
            pelit.pop(peli_id, None)
        return redirect(url_for("etusivu"))

    return app


def run_web_server():
    sovellus = create_app()
    print("Web-käyttöliittymä: http://localhost:5001")
    sovellus.run(port=5001)


def paivita_pelin_tila(tila):
    voittaja = tila["peli"].voittaja()
    if voittaja:
        vastustaja = "Pelaaja 2" if tila["pelimuoto"] == "a" else "Tietokone"
        nimi = "Pelaaja 1" if voittaja == "Pelaaja 1" else vastustaja
        tila["voittaja"] = nimi
        tila["viesti"] = f"{nimi} voitti pelin!"
    else:
        tila["voittaja"] = None
        tila["viesti"] = "Kierros pelattu. Valitse seuraava siirto."


def pisteet_tilanteesta(tila):
    tuomari = tila["tuomari"]
    return tuomari.ekan_pisteet, tuomari.tokan_pisteet, tuomari.tasapelit


def kierroksen_tulos(tila, ennen, eka, toka):
    nykyiset = pisteet_tilanteesta(tila)
    if nykyiset[2] > ennen[2]:
        tulos = "Tasapeli"
    elif nykyiset[0] > ennen[0]:
        tulos = "Pelaaja 1 voitti"
    else:
        tulos = "Pelaaja 2 voitti"

    return {
        "eka": SIIRROT[eka],
        "toka": SIIRROT[toka],
        "tulos": tulos,
        "pisteet": f"{nykyiset[0]}–{nykyiset[1]}",
    }


if __name__ == "__main__":
    run_web_server()
