# Kyselykieli

Kyselykielellä voi kuvata pelaajasuodattimen merkkijonona ja muuntaa sen
matcheriksi `parse`-funktiolla:

```python
from query_parser import parse

matcher = parse("team = NYR and goals >= 10 and goals < 20")
```

Matcherin voi antaa `Statistics.matches`-metodille, joka palauttaa kyselyyn
sopivat pelaajat.

## Syntaksi

Kysely koostuu yhdestä tai useammasta ehdosta. Ehdon muoto on jokin seuraavista:

| Ehto | Merkitys | Esimerkki |
| --- | --- | --- |
| `team = XXX` | Pelaaja kuuluu joukkueeseen `XXX` | `team = NYR` |
| `<attribuutti> >= <luku>` | Attribuutin arvo on vähintään annettu luku | `goals >= 10` |
| `<attribuutti> < <luku>` | Attribuutin arvo on annettua lukua pienempi | `assists < 20` |

Tuetut numeeriset attribuutit ovat `goals`, `assists` ja `points`. Joukkueen
tunnus koostuu kirjaimista ja numeroista. Ehtojen välissä voi käyttää sanoja
`and` ja `or` pienillä tai isoilla kirjaimilla. `and` sitoo vahvemmin kuin
`or`, eikä sulkeita tueta.

Esimerkiksi:

```text
team = NYR and goals >= 10 and goals < 20
```

vaatii kaikkien kolmen ehdon toteutumista. Seuraava kysely tarkoittaa:

```text
team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50
```

```text
(team = PHI and assists >= 10 and goals < 10)
or
(team = EDM and points >= 50)
```

`or` jakaa kyselyn vaihtoehtoisiin ryhmiin, joiden sisällä kaikki `and`-ehdot
vaaditaan. Esimerkiksi `team = TOR or goals >= 40` hyväksyy TOR-joukkueen
pelaajan tai pelaajan, jolla on vähintään 40 maalia. `or` tunnistetaan
kokonaisena sanana, joten `TOR` ei jakaudu sen `or`-osamerkkijonon kohdalta.

## Hylättävät kyselyt

Virheellinen tai tyhjä kysely aiheuttaa `ValueError`-poikkeuksen. Esimerkiksi
seuraavat muodot hylätään:

```text
team >= 5       # joukkue-ehto vaatii =-operaattorin
goals = 10      # numeerisessa ehdossa tuetaan >= ja < -operaattoreita
team =          # joukkueen tunnus puuttuu
goals >= many   # lukuarvon pitää olla kokonaisluku
shots >= 5      # tuntematon numeerinen attribuutti
team = TOR or   # tyhjä or-ryhmä
and goals < 10  # tyhjä ehto
```

Ehtojen syntaksi täsmäytetään kokonaisuudessaan: ylimääräiset operaattorit tai
muut ehdon sisällä olevat merkkijonot johtavat myös `ValueError`-poikkeukseen.

## Käsittelyvaiheet

Parseri validoi kyselyn ja muuntaa sen ensin `or`-ryhmiksi, sitten kunkin ryhmän
`and`-ehdoiksi. Koko sana tunnistetaan regexin sananrajan avulla. Ehdot
muunnetaan `QueryBuilder`-kutsuiksi, ja lopullinen matcher rakennetaan
`build()`-metodilla.

```mermaid
flowchart TD
    A["Kyselymerkkijono"] --> B["parse: tarkista tyhjyys"]
    B --> C["Jaa kokonaisen or-sanan kohdalta"]
    C --> D["Tarkista, ettei or-ryhmä ole tyhjä"]
    D --> E["Jaa ryhmä kokonaisen and-sanan kohdalta"]
    E --> F["Tarkista ja jäsennä yksittäinen ehto"]
    F --> G["Kutsu QueryBuilderin ehtometodia"]
    G --> H["Kokoa ryhmän ehdot AND-matcheriksi"]
    H --> I["Yhdistä ryhmät one_of-kutsulla"]
    I --> J["build(): valmis matcher"]
    F -->|virheellinen ehto| X["ValueError"]
    D -->|tyhjä ryhmä| X
    E -->|tyhjä ehto| X
```

## Toteutuksen rakenne

`query_parser.parse` vastaa merkkijonon rakenteesta ja ehtojen tarkistamisesta.
Se ei toteuta pelaajan vertailuja itse, vaan kutsuu `QueryBuilder`in metodeja.
Builder on muuttumaton: jokainen metodi palauttaa uuden builderin. Sen
`one_of`-metodi rakentaa vaihtoehdoista `Or`-matcherin. Builder luo varsinaiset
matcher-oliot `matchers.py`-moduulista, joissa pelaajaan kohdistuva
testauslogiikka sijaitsee.

```mermaid
classDiagram
    class query_parser {
        +parse(query) matcher
        -_append_condition(builder, condition)
    }
    class QueryBuilder {
        +plays_in(team) QueryBuilder
        +has_at_least(value, attr) QueryBuilder
        +has_fewer_than(value, attr) QueryBuilder
        +one_of(*builders) QueryBuilder
        +build() matcher
    }
    class And {
        +test(player) bool
    }
    class Or {
        +test(player) bool
    }
    class PlaysIn {
        +test(player) bool
    }
    class HasAtLeast {
        +test(player) bool
    }
    class HasFewerThan {
        +test(player) bool
    }
    class Not {
        +test(player) bool
    }
    class All {
        +test(player) bool
    }

    query_parser --> QueryBuilder : rakentaa ja kutsuu
    QueryBuilder ..> And : kokoaa ehdot
    QueryBuilder ..> Or : one_of kokoaa vaihtoehdot
    QueryBuilder ..> PlaysIn : team-ehto
    QueryBuilder ..> HasAtLeast : >=-ehto
    QueryBuilder ..> HasFewerThan : <-ehto
    HasFewerThan --|> Not : perii
    Not --> HasAtLeast : negaation kohde
    And o--> All : tyhjän builderin lähtömatcher
```
