---
description: Katselmoi koko projektin koodin
agent: plan
---

Katselmoi projektin koodi kokonaisuudessaan ja raportoi löydökset.

## Työskentelytapa

- Katselmointi kohdistuu KOKO projektiin. Älä rajaa sitä git diffiin tai viimeisimpiin muutoksiin.
- Muodosta ensin luettelo projektin kaikista lähdekoodi- ja testitiedostoista (src/, tests/, myös templates/ ja .robot-tiedostot) ja käy jokainen tiedosto läpi kokonaan.
- Tee katselmointi itse. Älä delegoi sitä aliagentille.
- Älä muuta, luo tai poista tiedostoja katselmoinnin aikana.

## Näkökulmat

1. **Suunnitteluperiaatteet** (kurssin osa 4): erityisesti toisteisuus (DRY) ja turhat riippuvuudet, lisäksi koheesio, single responsibility, kapselointi ja koodihajut.
2. **Testit**: testien kattavuus ja laatu. Mitä jää testaamatta, ovatko testit hauraita tai sidottuja toteutuksen yksityiskohtiin, testaavatko ne oikeita asioita.
3. **Tietoturva**: käynnistetäänkö sovellus debug=True-asetuksella, onko koodissa kovakoodattuja salaisuuksia, validoidaanko käyttäjän syöte, muut riskit.

## Raportin muoto

- Käsittele jokainen näkökulma omassa osiossaan.
- Jos jostain näkökulmasta ei löydy huomautettavaa, kerro se ja perustele miksi.
- Kerro jokaisesta löydöksestä: tiedosto, rivit, ongelma ja korjausehdotus.
- Listaa raportin lopussa kaikki läpikäydyt tiedostot.
