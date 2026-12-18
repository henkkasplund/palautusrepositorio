---
name: ui-testaus
description: 'Testaa sovelluksen web-käyttöliittymän selaimella. Käytä kun käyttöliittymää on muutettu tai kun pyydetään testaamaan käyttöliittymä.'
---

1. Tarkista ensin, vastaako http://localhost:5001. Jos ei vastaa, käynnistä sovellus taustalle komennolla `uv run python src/index.py --web`. Sovellus toimii portissa 5001. Älä käytä porttia 5000.

2. Testaa selaimella. Älä muuta tiedostoja testauksen aikana.

  - Käytä testaukseen Playwright MCP:n selaintyökaluja navigate, snapshot ja click. Tarkista myös selaimen konsolin virheet.
  - Pelaa jokaisessa kolmessa pelimoodissa (Pelaaja vastaan pelaaja, Tekoäly, Parannettu tekoäly) KOKONAINEN peli loppuun asti, ei pelkkää yhtä kierrosta.

  Tarkista ainakin:
    - Pelaaja vastaan pelaaja: ensimmäisen pelaajan siirto ei näy ennen kuin toinen pelaaja on valinnut.
    - Pisteet ja tasapelit päivittyvät oikein jokaisen kierroksen jälkeen.
    - Peli ei pääty tilanteessa 3–2, mutta päättyy kun toisella on vähintään 3 voittoa ja 2 voiton johto. Testaa tämä Pelaaja vastaan pelaaja -moodissa, jossa voit valita molempien siirrot.
    - Pelin päätyttyä voittaja ilmoitetaan, siirtopainikkeet katoavat ja "Aloita uusi peli" palauttaa pelimuodon valintaan.
    - Virheellinen syöte: lähetä selaimesta POST-pyyntö osoitteeseen /siirto virheellisellä siirrolla (esim. "x") ja tarkista, ettei pistetilanne muutu eikä sovellus kaadu.

3. Raportoi

  - Raportoi tulokset taulukkona: testattu tilanne, odotettu tulos, todellinen tulos, OK/VIRHE. Mainitse lopuksi konsolin virheet ja muut havainnot sekä se, jäikö jokin tilanne testaamatta ja miksi. Jos käynnistit sovelluksen itse, pysäytä se lopuksi.
