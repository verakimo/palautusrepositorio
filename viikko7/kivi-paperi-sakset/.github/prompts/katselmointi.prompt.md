---
name: katselmointi
description: Tarkasta koko projektin koodi
---

Tee koko projektin koodikatselmointi tämän promptin ohjeiden mukaan.

## Työskentelytapa

- Tarkasta koko projekti, älä vain viimeisimpiä muutoksia tai git diffiä.
- Aloita luettelemalla projektin kaikki lähdekoodi- ja testitiedostot. Käy jokainen lueteltu tiedosto läpi.
- Älä jätä tiedostoja pois vain siksi, etteivät ne näy git diffissä. Riippuvuuksien asennushakemistoja ja generoituja build-tiedostoja ei tarvitse käsitellä projektin omana lähdekoodina.
- Tee katselmointi itse, äläkä delegoi sitä aliagentille.
- Älä muuta, luo tai poista projektin tiedostoja.
- Perusta löydökset projektin koodiin. Älä oleta, että projektissa on jokin rakenne, vaatimus tai käytäntö, jota et pysty osoittamaan koodista tai dokumentaatiosta.
- Älä esitä pelkkää tyylipreferenssiä virheenä. Kerro, mikä käytännön haitta löydöksestä seuraa.
- Jos huomio perustuu epäilyyn eikä varmistettuun ongelmaan, merkitse se epävarmaksi ja kerro, mitä lisätietoa tarvittaisiin.

## Tarkastelu 1: Koodin rakenne ja ylläpidettävyys

Käsittele jokainen alla oleva aihe omassa raporttiosiossaan.

### Kapselointi

Kapselointi tarkoittaa sitä, että moduuli, luokka tai komponentti piilottaa sisäisen toteutuksensa ja tarjoaa muulle ohjelmalle selkeän rajapinnan. Muuttuvan päätöksen, kuten tietorakenteen, algoritmin tai toteutustavan, pitäisi mahdollisuuksien mukaan olla yhdessä paikassa.

Tarkista esimerkiksi:
- Käyttävätkö muut osat luokan tai moduulin tarjoamia metodeja vai käsittelevätkö ne sen sisäisiä tietoja suoraan?
- Leviääkö sama toteutustavan tuntemus moniin tiedostoihin?
- Voisiko sisäisen toteutuksen vaihtaa muuttamatta tarpeettomasti sen käyttäjiä?

Pythonissa yhdellä alaviivalla alkava nimi ilmaisee yleensä sisäiseen käyttöön tarkoitetun attribuutin tai metodin. Se on käytäntö, ei pääsyn estävä mekanismi.

### Vastuiden selkeys ja koheesio

Hyvässä rakenteessa metodi, luokka ja komponentti keskittyy selkeästi rajattuun tehtävään. Luokalla pitäisi olla yksi pääasiallinen syy muuttua.

Tarkista esimerkiksi:
- Hoitaako metodi tai luokka useita toisistaan erillisiä tehtäviä?
- Sisältääkö yksi kokonaisuus eri abstraktiotasoilla olevaa työtä, kuten sekä käyttöliittymää että tietokantaoperaatioita?
- Ovatko nimet ja rajat niin selkeitä, että niistä ymmärtää, mikä osa vastaa mistäkin?
- Voisiko yksittäistä toimintoa muuttaa yhdessä paikassa ilman yllättäviä vaikutuksia muualle?

Älä ehdota jakamista vain jakamisen vuoksi. Kerro, miten nykyinen vastuunjako vaikeuttaa ymmärtämistä, testaamista tai muutosten tekemistä.

### Riippuvuuksien vähäisyys

Riippuvuuksia tarvitaan, mutta tarpeettomia sidoksia ja riippuvuuksia konkreettisiin toteutuksiin kannattaa välttää. Rajapintaan tai sovittuun toimintatapaan perustuva riippuvuus on usein vakaampi kuin riippuvuus tietystä toteutusluokasta.

Tarkista esimerkiksi:
- Riippuuko osa suoraan konkreettisesta toteutuksesta, jota sen ei tarvitse tuntea?
- Luoko luokka itse ulkoisen riippuvuutensa, kuten verkkoyhteyden, tiedoston, tietokannan tai konsolin, vaikka sen voisi saada parametrina?
- Voisiko riippuvuuden vaihtaa tai korvata testissä ilman oikeaa verkkoa, tietokantaa tai käyttöliittymää?
- Rikkovatko moduulien väliset riippuvuudet projektin näkyvää rakennetta?
- Muodostaako perintä tarpeettoman tiukan sidoksen, vaikka vastuun voisi erottaa muulla tavalla?

Älä vaadi rajapintaluokkaa jokaiseen kohtaan. Arvioi, olisiko rajapinnasta tai riippuvuuden injektoinnista tässä projektissa konkreettista hyötyä.

### Toisteettomuus

Sama tieto tai toiminnallinen sääntö pitäisi määritellä vain yhdessä paikassa. Kopioitu logiikka voi johtaa siihen, että yhtä kopiota muutetaan ja toinen jää vanhaksi.

Tarkista esimerkiksi:
- Onko samaa toimintalogiikkaa kopioitu useaan paikkaan?
- Onko sama sääntö tai tieto määritelty useasti niin, että sitä pitää ylläpitää erikseen?
- Onko kopioiden välillä eroja, jotka voivat olla tahattomia?
- Olisiko yhteinen toiminnallisuus luontevaa eriyttää yhteen paikkaan?

Pelkkä samankaltainen syntaksi ei todista ongelmaa. Älä yhdistä toimintoja, jotka näyttävät samanlaisilta mutta edustavat eri sääntöjä tai muuttuvat eri syistä.

### Testattavuus

Testattavuus tarkoittaa, että ohjelman osia voidaan tarkistaa erillään ja hallituissa olosuhteissa. Selkeät vastuut ja vähäiset riippuvuudet yleensä helpottavat tätä.

Tarkista esimerkiksi:
- Voidaanko sovelluslogiikkaa testata ilman konsolia, verkkoa tai oikeaa tietokantaa?
- Voidaanko riippuvuuksia korvata testissä yksinkertaisilla vale- tai stub-toteutuksilla?
- Onko tärkeälle toiminnallisuudelle testejä?
- Kattaako testistö myös virheellisiä syötteitä ja olennaisia reunatapauksia?
- Ovatko testit ymmärrettäviä ja keskittyvätkö ne selkeästi testattavaan käyttäytymiseen?

### Selkeys ja yksinkertaisuus

Selkeä koodi kertoo nimillään ja rakenteellaan, mitä se tekee. Yksinkertainen ratkaisu täyttää tarpeen ilman tarpeetonta monimutkaisuutta.

Tarkista esimerkiksi:
- Vastaavatko nimet toimintaa ja käsitteitä?
- Onko ohjausvirta tai tietojen käsittely vaikea ymmärtää?
- Onko toteutuksessa tarpeettomia kerroksia, haaroja tai asetuksia?
- Voisiko vaatimuksen toteuttaa yksinkertaisemmin ilman, että ylläpidettävyys kärsii?

Älä pidä koodin pituutta yksinään ongelmana. Perustele, miten monimutkaisuus haittaa ymmärtämistä, testaamista tai muutosten tekemistä.

### Koodin rakenteelliset ongelmat ja tekninen velka

Rakenteellinen varoitusmerkki ei automaattisesti tarkoita virhettä. Jos havaitset sellaisen, nimeä konkreettinen haitta ja perustele havainto.

Anna korjausehdotuksia, jotka säilyttävät nykyisen toiminnallisuuden, ellei toiminnallista bugia ole erikseen tunnistettu. Jos koodissa näkyy tietoinen kompromissi tai tekninen velka, älä nimeä sitä automaattisesti virheeksi. Kerro sen nykyinen tai mahdollinen tuleva vaikutus.

## Tarkastelu 2: Testien kattavuus ja laatu

Arvioi testien määrän sijaan sitä, mitä tärkeää käyttäytymistä ne tarkistavat ja kuinka luotettavasti.

Tarkista:
- Onko keskeiselle toiminnallisuudelle testejä?
- Käsittelevätkö testit olennaisia normaali-, virhe- ja reunatapauksia?
- Ovatko testit eristettyjä ja toistettavia?
- Riippuvatko testit tarpeettomasti verkosta, käyttöliittymästä tai ulkoisesta tietokannasta?
- Onko testin tarkoitus ja odotettu tulos helppo ymmärtää?
- Onko testikoodissa tarpeetonta toisteisuutta tai monimutkaisuutta?

Jos et suorita testejä, sano se selvästi. Älä väitä testien menevän läpi, ellet todella suorittanut niitä. Älä ilmoita testikattavuutta prosentteina, ellet ole mitannut sitä.

## Tarkastelu 3: Tietoturva

Tarkista ainakin:
- Käynnistyykö sovellus vahingossa `debug=True`-asetuksella?
- Onko lähdekoodissa kovakoodattuja salasanoja, API-avaimia, tokeneita tai muita salaisuuksia?
- Validoidaanko ja käsitelläänkö käyttäjän syötteet turvallisesti?
- Voiko syöte johtaa esimerkiksi virheelliseen tiedostopolkuun, koodin tai kyselyn suorittamiseen taikka odottamattomaan sovelluksen tilaan?
- Näkyykö virheviesteissä tai lokeissa arkaluonteista tietoa?

Kerro, mistä tiedostoista ja asetuksista tarkistit asian. Älä ilmoita koko järjestelmää ongelmattomaksi, jos tarkastelit vain osaa siitä.

## Raportin muoto

Kirjoita raportti Markdown-muodossa seuraavilla osioilla:

1. Yhteenveto
2. Kapselointi
3. Vastuiden selkeys ja koheesio
4. Riippuvuuksien vähäisyys
5. Toisteettomuus
6. Testattavuus, selkeys ja yksinkertaisuus
7. Testien kattavuus ja laatu
8. Tietoturva
9. Läpikäydyt tiedostot

Käsittele jokainen osio erikseen. Jos et löydä osiosta huomautettavaa, sano mitä tarkastelit ja miksi et löytänyt huomautettavaa. Älä jätä osiota pois.

Esitä jokainen löydös näin:

- **Vakavuus:** kriittinen / korkea / keskitaso / matala
- **Sijainti:** tiedostopolku ja rivinumero tai riviväli
- **Havainto:** mitä koodissa tapahtuu
- **Vaikutus:** miksi tällä on merkitystä käytännössä
- **Korjausehdotus:** konkreettinen tapa parantaa asiaa

Käytä rivinumeroita, jotka vastaavat tarkasteltuja tiedostoja. Jos täsmällistä riviä ei voi määrittää, kerro se äläkä arvaa.

Luettele raportin lopussa kaikki läpikäydyt lähdekoodi- ja testitiedostot. Jos jätit joitakin tiedostoja pois, luettele ne erikseen ja perustele poisjättö.

Älä muuta projektin tiedostoja katselmoinnin aikana.