# Ohjeet koodausagenteille

## Projektin rakenne

- Projekti on Python 3.14 -projekti, jonka riippuvuuksia hallitaan `uv`:lla. Katso riippuvuudet ja Python-vaatimus tiedostosta [pyproject.toml](pyproject.toml).
- Sovelluksen nykyiset moduulit ovat `src/`-hakemistossa. Pääohjelma on `src/index.py`; pelin yhteinen kulku on `src/kps_peli.py`; pelimuodot ja tehdas ovat omissa `kps_*.py`-moduuleissaan.
- Pelisäännöt ja pisteytys kuuluvat `src/tuomari.py`-moduulille. Tekoälyn toiminta kuuluu moduuleille `src/tekoaly.py` ja `src/tekoaly_parannettu.py`.

## Muutosten periaatteet

- Hyödynnä nykyisiä peli-, tuomari- ja tekoälyluokkia mahdollisimman paljon. Älä toteuta pelisääntöjä, pisteytystä tai tekoälyn toimintaa uudelleen käyttöliittymässä tai uudessa sovelluskerroksessa.
- Pidä käyttöliittymä ja pelin logiikka erillään. Nykyinen `KiviPaperiSakset.pelaa()` käyttää suoraan terminaalin `input()`- ja `print()`-funktioita; älä kutsu sitä verkkopyynnön käsittelijässä. Lisää tarvittaessa ohut sovituskerros, joka käyttää olemassa olevaa logiikkaa eikä kopioi sitä.
- Säilytä projektin suomenkieliset nimet ja viestit sekä nykyinen kevyt moduulirakenne. Tee vain pyydetyt muutokset äläkä lisää abstraktioita ilman selvää tarvetta.
- Jos työ vaatii uusia Python-riippuvuuksia, lisää ne `uv add` -komennolla, älä hallitse niitä suoraan `pip`:llä. Pidä `uv.lock` ajan tasalla.
- macOS-ympäristössä älä sido sovellusta porttiin `5000`. Valitse toinen vapaa portti ja tee siitä tarvittaessa helposti konfiguroitava.

## Komennot

- Käynnistä nykyinen komentorivipeli projektin juuresta: `uv run python src/index.py`.
- Tarkista Python-tiedostojen syntaksi: `uv run python -m compileall src`.
- `pyproject.toml` ei määritä testaus- tai linttauskomentoja eikä projektissa ole testihakemistoa. Tarkista käytettävissä olevat komennot ja riippuvuudet ennen uusien työkalujen olettamista.
