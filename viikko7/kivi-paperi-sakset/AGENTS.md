# Ohjeet koodausagenteille

## Projektin rakenne

- Projekti käyttää Python 3.14:ää ja `uv`:ta. Riippuvuudet ja testityökalut määritellään tiedostossa [pyproject.toml](pyproject.toml).
- Komentorivikäynnistys on `src/index.py`; yhteinen terminaalipelisilmukka on `src/kps_peli.py`, pelimuodot ovat `src/kps_*.py`-tiedostoissa ja pelin säännöt sekä pisteytys kuuluvat `src/tuomari.py`-moduulille.
- Web-käyttöliittymä on Flask-sovelluksessa `src/web_app.py`; ottelutilan sovitus on `src/web_peli.py`; näkymä ja tyylit ovat hakemistoissa `src/templates/` ja `src/static/`.
- Testit sijaitsevat `tests/`-hakemistossa: Python-yksikkötestit sekä Robot Framework -HTTP-testit.

## Muutosten periaatteet

- Hyödynnä nykyistä peli-, tuomari- ja tekoälylogiikkaa. Älä toteuta sääntöjä, pisteytystä tai tekoälyä uudelleen käyttöliittymässä.
- Pidä käyttöliittymä ja pelilogiikka erillään. Älä kutsu terminaalin `input()`/`print()`-pohjaista `KiviPaperiSakset.pelaa()`-metodia verkkopyynnöstä.
- Säilytä suomenkieliset nimet ja viestit, kevyt moduulirakenne sekä komentorivikäyttö. Tee vain pyydetyt muutokset.
- Hallitse Python-riippuvuudet `uv add`- ja `uv add --dev` -komennoilla ja pidä `uv.lock` ajan tasalla.
- Älä käytä macOS:ssa porttia `5000`. Web-sovelluksen oletusportti on `8000`; Robot-suiten oletusportti on `8001`. Molemmat voi vaihtaa `PORT`-ympäristömuuttujalla.

## Katselmointi

- Kun käyttäjä pyytää koko projektin koodikatselmointia tai käyttää katselmointipromptia, lue ja noudata tiedoston [.github/prompts/katselmointi.prompt.md](.github/prompts/katselmointi.prompt.md) ohjeita.
- Katselmoinnissa inventoi ja käy läpi kaikki lähde- ja testitiedostot, älä delegoi äläkä muuta projektitiedostoja. Perusta löydökset tarkastettuun koodiin, käytä promptin raporttiosioita ja löydösten rakennetta sekä kerro selvästi, suoritettiinko testit.

## Komennot

- Asenna projektin riippuvuudet: `uv sync`.
- Käynnistä komentorivipeli: `uv run python src/index.py`.
- Käynnistä paikallinen web-sovellus: `uv run python src/web_app.py`.
- Tarkista Python-syntaksi: `uv run python -m compileall src`.
- Aja yksikkötestit: `uv run python -m unittest discover -s tests`.
- Aja Robot Framework -testit: `uv run robot tests/robot`.
- Robot-suiten oletusportti on `8001`; vaihda se tarvittaessa esimerkiksi komennolla `uv run robot --variable PORT:8002 tests/robot`.
