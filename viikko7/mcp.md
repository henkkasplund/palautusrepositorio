## Raportti MCP:n ja skillsien käytöstä

### Miten Playwright MCP -palvelimen käyttö sujui, ja löysikö agentti selaimella ongelmia?

Palvelimen käyttöönotto oli itsessään helppoa. Ainoa ongelma joka ilmeni, oli että Playwrightin oma selain puuttui. Agentti kuitenkin huomasi tämän ja asensi selaimen itse. Ensimmäisellä kerralla agentti pelasi vain yhden kierroksen jokaisessa pelimoodissa, vaikka pyysin kokonaista peliä. Tarkennettu pyyntö kuitenkin korjasi tilanteen ja sai agentin pelamaan pelit loppuun asti. Ainoa löydetty ongelma oli faviconin puuttuminen, eli 404-virhe selaimen konsolissa. Korjasin tämän tehtävänannon `Tee käyttöliittymään jokin pieni muutos`-kohdassa.

### Ottiko agentti skillsin käyttöön ilman erillistä pyyntöä? Miten kuvauksen sanamuoto vaikutti siihen?

Pyynnöllä "tarkasta toimiiko sovelluksen käyttöliittymä" agentti latasi skillin itse, varmaan sen takia että pyyntö vastasi kuvauksen sanoja "kun pyydetään testaamaan käyttöliittymä". Kun favicon-muutoksen jälkeen pyysin varmistamaan, että sovellus toimii edelleen, agentti ei käyttänyt skilliä vaan ajoi pelkät unittestit. Agentti ei siis tulkinnut yhden rivin muutosta templateen käyttöliittymämuutokseksi, eikä pyyntöni sanamuoto myöskään osunut riittävän lähelle `SKILL.md` -tiedoston kuvausta. Opencoden @-valikko tarjosi vain tiedostopolkuja, mutta kun kirjoitin `@ui-testaus` ja välilyönnin perään, skill latautui.

### Milloin käyttäisin skillsiä, milloin prompt-tiedostoa ja milloin ohjetiedostoa?

Ohjetiedostoon laittaisin asiat joiden pitää olla agentin tiedossa aina, kuten projektin ajokomennot ja rajoitteet. Prompt-tiedostoon taas laittaisin asioita jotka liittyvät toistuviin tehtäviin joita käynnistän itse, kuten esimerkiksi katselmointiin. Skillseihin sen sijaan laittaisin pidempää ohjeistusta, joita tarvitaan vain tietyissä tilanteissa ja jotka agentti voi ottaa käyttöön itse, kuten käyttöliittymän testaamiseen liittyvää ohjeistusta.
