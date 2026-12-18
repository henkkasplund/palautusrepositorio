## Raportti kokemuksistani agentin kanssa työskentelystä

### Päätyikö agentti toimivaan ratkaisuun, ja miten varmistuin siitä?

Agentti päätyi toimivaan ratkaisuun. Se jätti pelilogiikan yhteen paikkaan, lisäämällä yliluokkaan `pelaa_kierros()` -metodin, jota sekä komentorivi- että web-versio käyttävät. Ratkaisun toimivuudesta varmistuin pelaamalla molempia versioita käsin ja ajamalla unittestit ja Robot-testit itse.

### Kuinka paljon jouduin ohjaamaan agenttia matkan varrella?

Suunnitteluvaiheessa jousuin hieman ohjaamaan Plan-agenttia, esimerkiksi täsmentämällä että kierroslogiikka siirretään yliluokkaan eikä kirjoiteta uudelleen. Kerran agentti ei myöskään vastannut kysymykseeni vaan toisti vanhan yhteenvedon, asia kuitenkin korjaantui aloittamalla uuden istunnon ja esittämällä kysymykset yksi kerrallaan.

### Kuinka hyviä agentin tekemät testit olivat?

Tesiten kattavuus oli hyvä ja rajatapaukset 3–0, 3–2 ja 4–2 testattiin.

### Onko agentin tekemä koodi ymmärrettävää, ja miten agentti muutti edellisessä tehtävässä tekemääsi koodia?

Agentin tekemä koodi oli johdonmukaista ja ymmärrettävää, se jakoi `pelaa()`-metodin silmukaksi ja `pelaa_kierros()`-metodiksi, sekä lisäsi metodit `voittaja()` ja `peli_paattynyt()`.

### Oliko itse tehtävän muutoksen tekeminen helppoa?

Muutoksen tekeminen oli hyvinkin helppoa, koska päättymissääntö oli kokonaan `voittaja()`-metodissa. Yksi uusi vakio ja kahden ehdon muuttaminen riitti tehtävän suorittamiseksi.

### Noudattiko agentti prompt-tiedoston ohjeita? Miten varmistin sen, ja pitikö prompt-tiedostoa muuttaa?

Agentti noudatti ohjeita. Työlokista näkyi että agentti listasi ja luki kaikki tiedostot, ei käyttänyt git diffiä eikä muuttanut tiedostoja. Raportti oli pyydetyn muotoinen, eikä prompt-tiedostoa tarvinnut muuttaa.

### Mitä katselmointi löysi, ja olivatko löydökset aiheellisia?

Katselmointi löysi `luo_peli`-funktion liian sallivan syötteen tarkistuksen, jonka korjasin, hauraita testejä ja web-pelin tilan jakautumisen kahteen paikkaan. Löydöt olivat aiheellisia.

### Mitä uutta opin?

Opin että suunnitteluvaihe Plan-agentin kanssa on tärkein, sekä sen että agentin väitteitä ei voi uskoa sellaisenaan, vaan testit pitää ajaa itse. Opin myös että on tärkeää välillä aloittaa uusi istunto, ja että agentilta ei kannata kysyä liian monta asiaa kerrallaan, vaan edetä pienin askelin.
