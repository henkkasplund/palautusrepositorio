# Raportti (issue #27 ja PR #28)

## Päätyikö agentti toimivaan ja hyvään ratkaisuun?

Agentin ensimmäinen versio pysyi hyvin issuen rajauksessa, ja neljällä reitillä, yhdellä sivuphjalla ja kolmella testillä, se pysyi melkp pienenä. varasto.py jäi kokonaan koskematta ja pylint oli 10/10.
Siinä ei kuitenkaan tarkistettu syötteitä, joten ei-numeerinen arvo ja olematon varasto aiheuttivat HTTP 500 -virheen.
Katselmoinnin jälkeen agentti toteutti validoinnin, flash-virheviestit ja 404:n, mutta lisäsi myös pyytämättä inf- ja nan-tarkistuksen sekä SECRET_KEY-asetuksen.

## Miten varmistit, että ratkaisu toimii?

Ajoin itse `uv run pytest` ja `uv run pylint src` molempien kierrosten jälkeen ja
kokeilin sovellusta selaimessa. Tarkistin myös että CI meni läpi mergen jälkeen.

## Tekikö agentti testit, ja olivatko ne hyviä?

Agentti teki testit Flaskin test clientillä. Ensimmäisellä kierroksella testejä oli yksi jokaiselle user storylle, toisella testit parametrisoitiin virhetilanteille, ja testien lopullinen lukumäärä on 26. Testit olivat muuten hyviä, mutta inf- ja nan-tarkistukselle ei ole testiä ja saldo verrataan tarkkaan tekstiin "Saldo: 4.0 / 10.0".
Korjauskierroksella testit epäonnistuivat kolme kertaa ennen kuin menivät läpi, ja agentti muokkasikin omia testejään kunnes sai ne vihreiksi.

## Oliko koodi selkeää?

Agentiin luoma koodi on selkeää: Funktioilla on docstringit ja nimet ovat kuvaavia, eikä refaktoroinnille juurikaan ole tarvetta.

## Opitko jotain uutta agentin tekemää koodia lukiessasi?

Opin muutamia uusia asioita, kuten että `@app.get` ja `@app.post` ovat lyhyempiä muotoja `@app.route`:sta, ja Pre-commit-hook vaati aktivoidun virtuaaliympäristön, koska se ajaa pylint-komennon suoraan eikä uv run-komennolla.
