# Raportti Copilotin tekemästä sovelluksesta

## Päätyikö Copilot toimivaan ja hyvään ratkaisuun?

Mielestäni Copilot päätyi lopulta melko hyvään ja toimivaan ratkaisuun. Jouduin kuitenkin useamman kerran tarkentamaan vaatimuksiani ja pyytämään muutoksia. Esimerkiksi alkuperäisessä toteutuksessa sovellus ei antanut käyttäjälle riittävän selkeää palautetta, jos varastoon yritettiin lisätä enemmän tavaraa kuin sinne mahtui. Pyysin Copilotia parantamaan myös sovelluksen ulkoasua.

## Miten varmistin, että ratkaisu toimii?

Testasin sovellusta manuaalisesti käyttäjän näkökulmasta ja katselmoin Copilotin tuottamaa koodia. Kokeilin varastojen luomista sekä tavaran lisäämistä ja poistamista erilaisissa tilanteissa. Manuaalisen testauksen aikana huomasin joitakin puutteita, joita Copilot ei ollut ottanut huomioon.

## Tekikö agentti testit, ja olivatko ne hyviä?

Copilot teki sekä yksikkötestejä että Robot-testejä. Aluksi testejä ei mielestäni ollut riittävästi, sillä kaikkia rajatapauksia ei ollut huomioitu. Jouduin pyytämään lisää testejä esimerkiksi tilanteisiin, joissa varasto on täynnä tai tyhjä tai käyttäjä yrittää lisätä tai poistaa liian suuren määrän tavaraa.

Lopullinen testikattavuus oli Codecovin mukaan 90 %.

## Oliko koodi selkeää?

Koodi oli pääosin selkeää ja ymmärrettävää. Koodissa oli kuitenkin joitakin minulle uusia asioita, joiden tarkoitusta pyysin Copilotia selittämään. Esimerkiksi `@staticmethod`-dekoraattori ja Flaskin `Blueprint` olivat minulle ennestään tuntemattomia.

## Opinko jotain uutta Copilotin tekemää koodia lukiessani?

Opin, mitä `@staticmethod` tarkoittaa ja mihin Flaskin `Blueprint`-toiminnallisuutta käytetään. Lisäksi tehtävä osoitti minulle, kuinka tärkeää on määritellä vaatimukset mahdollisimman tarkasti ja testata tekoälyn tuottamaa sovellusta myös manuaalisesti.