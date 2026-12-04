## Kokemukseni tehtävästä 7

Ensimmäinen agentin laatima suunnitelma oli mielestäni hyvä ja selkeä. Pyysin täydentämään sitä myös `not`-operaatiolla, ja suunnitelmaa päivitettiin tämän mukaisesti ennen toteutuksen aloittamista.

Agentti noudatti suunnitelmaa toteutusvaiheessa. Työ eteni pienissä osissa, ja muutoksia testattiin vaiheittain.

Agentin tuottama koodi oli melko helposti ymmärrettävää, ja sen rakenne oli selkeä. Pyysin vielä erikseen selittämään testitiedoston toimintaa, jotta ymmärtäisin paremmin, mitä testit tarkistavat.

Opin, että `@pytest.mark.parametrize`-toiminnolla samaa testifunktiota voi käyttää useiden eri syötteiden testaamiseen. Näin samankaltaisia testejä ei tarvitse kirjoittaa moneen kertaan. Opin myös, mitä tokenisointi tarkoittaa. Tokenisoinnissa merkkijono jaetaan tokeneihin eli kyselyn osiin, kuten kenttien nimiin, operaattoreihin, arvoihin ja loogisiin sanoihin. Vaikka perusajatus on yksinkertainen, termin oppiminen auttoi ymmärtämään, miten parserin eri vaiheet liittyvät toisiinsa: ensin kysely tokenisoidaan ja sen jälkeen sen rakenne jäsennetään.