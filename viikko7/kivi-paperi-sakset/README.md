# Kivi, paperi, sakset

Python 3.14 -projekti, jossa voi pelata komentorivillä tai selaimessa. Riippuvuudet hallitaan `uv`:lla.

## Käyttöönotto

Asenna projektin riippuvuudet projektin juuressa:

```sh
uv sync
```

## Komentorivipeli

```sh
uv run python src/index.py
```

## Web-käyttöliittymä

Käynnistä paikallinen palvelin:

```sh
uv run python src/web_app.py
```

Avaa selaimessa [http://127.0.0.1:8000](http://127.0.0.1:8000).

Oletusportin voi vaihtaa `PORT`-ympäristömuuttujalla. Esimerkiksi:

```sh
PORT=8080 uv run python src/web_app.py
```

Porttia 5000 ei käytetä macOS-yhteensopivuuden vuoksi. Palvelin kuuntelee oletuksena vain paikallisessa laitteessa.

## Tarkistukset

```sh
uv run python -m compileall src
uv run python -m unittest discover -s tests
uv run robot tests/robot
```

Robot Framework -suite käynnistää ja sulkee testipalvelimen itse. Se käyttää oletuksena porttia 8001. Jos portti on varattu, valitse toinen portti esimerkiksi näin:

```sh
uv run robot --variable PORT:8002 tests/robot
```