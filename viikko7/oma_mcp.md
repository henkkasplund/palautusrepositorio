## Raportti oman MCP-palvelimen toteutuksesta

### Osasiko agentti käyttää oman palvelimeni työkaluja oikein?

Agentti osasi käyttää työkaluja oikein. Kysymykseen Rangers-pelaajista joilla on 10–19 maalia, agentti teki `query_players`-työkalulla kyselyn `team = NYR and goals >= 10 and goals < 20`. Edmonton kysymyksessä agentti lyhensi kaupungin nimen muotoon `EDM`, haki joukkueen pelaajat ja valitsi parhaan itse. Ensin agentti kuitenkin kokeili `top_scorers`-työkalua, mutta turhaan, koska palvelimessa ei ole työkalua joukkueen parhaalle pelaajalle.

### Miten docstringit vaikuttivat agentin toimintaan?

Esitin agentille kysymyksen "Ketkä pelaavat Torontossa?", ja vaikka olin poistanut `team_players`-docstringistä maininnan joukkuelyhenteistä, agentti käytti silti oikeaa lyhennettä `TOR`. Ilmeisesti NHL-lyhenteet ovat yleistietoa. Kun sen sijaan poistin `query_players`-docstringistä kyselykielen syntaksin, agentti ei käyttänyt työkalua lainkaan, vaan haki koko joukkueen `team_players`-työkalulla ja suodatti tulokset itse. Syntaksin palauttamisen jälkeen agentti käytti työkalua oikein.

### Mitä riskejä liittyisi palvelimeen, joka voisi myös muuttaa dataa, tai joka hakisi dataa epäluotettavista lähteistä?

Jos palvelin voisi muuttaa dataa, agentti voisi poistaa tai muuttaa dataa ilman että käyttäjä huomaisi sitä. Epäluotettavasta lähteestä haettu data voisi sisältää prompt injectioneita tai virheellistä tietoa, jota agentti välittäisi käyttäjälle. Huomasin myös, että kun datalähde alkuun palautti väärää muotoa, niin palvelin palautti tyhjän listan virheen sijaan, jonka agentti olisi voinut päätellä johtuvan siitä ettei pelaajia ole lainkaan.
