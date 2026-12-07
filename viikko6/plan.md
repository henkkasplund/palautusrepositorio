## Suunnittele ensin, toteuta sitten tekoälyllä -raportti

### Miltä agentin ensimmäinen suunnitelma näytti, ja mitä siihen muutettiin?

Ensimmäinen versio käytti QueryBuilder-luokkaa, sisälsi yksikkötestit ja eteni pienin askelin yksittäisestä ehdosta and- ja or-ehtoihin. Siinä ei kuitenkaan kerrottu, tehdäänkö jako kokonaisten sanojen perusteella, eikä se sisältänyt index.py:n päivitystä.
Ensimmäinen tarkentava prompti korjasi edellämainitut puutteet, mutta käänsi askeleiden järjestyksen ja laittoi testit yhteen ja samaan askeleeseen. Toinen tarkennus palautti järjestyksen alhaalta ylöspäin ja liitti testit jokaiseen askeleeseen erikseen.

### Noudattiko agentti suunnitelmaa toteutusvaiheessa?

Agentti eteni suunnitelman mukaisesti, neljässä eri vaiheessa, ja ajoi testit jokaisen vaiheen jälkeen.
Suunnitelman ulkopuolelta agentti asensi pytest-riippuvuuden, joka puuttui projektista. Lisäksi agentti lisäsi conftest.py tiedoston testien importteja varten sekä sallittujen attribuuttien listan, kun vaiheen 1 testi paljasti, että team >= 5 hyväksyttiin.

### Oliko agentin antama koodi ymmärrettävää ja rakenteeltaan selkeää?

Agentin tuottama koodi oli ymmärrettävää, mutta se olisi voinut olla siistimpää ja yhtenäisempää. Esimerkiksi and- sekä or-jako ei välitä kirjainkoosta, kun taas team ja attribuutit välittävät.

### Opinko tehtävässä jotain uutta?

Opin että tarkennus jossain kohtaa suunnitelmaa voi heikentää sitä toisessa kohtaa.
