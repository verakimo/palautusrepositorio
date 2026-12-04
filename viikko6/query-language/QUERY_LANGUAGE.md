# Kyselykieli

Kyselykielen avulla pelaajia voi hakea kirjoittamalla ehdot merkkijonona Python-koodin sijaan. Parseri muuntaa kyselyn nykyisen `QueryBuilder`-luokan avulla matcher-olioksi, jonka `Statistics.matches` voi arvioida jokaiselle pelaajalle.

## Syntaksi

Kysely koostuu yhdestä tai useammasta ehdosta. Ehtoja voi yhdistää operaattoreilla `and` ja `or`.

| Ehto | Merkitys | Esimerkki |
| --- | --- | --- |
| `team = XXX` | Pelaajan joukkue on `XXX` | `team = NYR` |
| `<attribuutti> >= <luku>` | Attribuutin arvo on vähintään luku | `goals >= 10` |
| `<attribuutti> < <luku>` | Attribuutin arvo on lukua pienempi | `assists < 20` |
| `not <ehto>` | Ehto ei täyty | `not team = NYR` |

Numeerisina attribuutteina tuetaan `goals`, `assists` ja `points`. `points` on pelaajan maaleista ja syötöistä laskettu summa. Joukkue-ehto käyttää `team`-kenttää.

Operaattorien etusijajärjestys on:

1. `not` kumoaa välittömästi seuraavan ehdon.
2. `and` sitoo vahvemmin kuin `or`.
3. Saman tason ehtoja käsitellään vasemmalta oikealle.

Esimerkiksi:

```text
team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50
```

vastaa ryhmittelyä:

```text
(team = PHI and assists >= 10 and goals < 10)
or
(team = EDM and points >= 50)
```

`not team = NYR and goals >= 10` tarkoittaa `(not team = NYR) and goals >= 10`. Sulkeita ei tueta kyselykielessä.

Operaattorit kirjoitetaan pienaakkosilla. Vertailujen lukujen tulee olla kokonaislukuja. Virheellinen syntaksi, tuntematon attribuutti tai muu kuin merkkijonosyöte aiheuttaa `ValueError`-poikkeuksen.

## Käyttö

`parse` palauttaa matcher-olion, joten sitä voi käyttää suoraan `Statistics.matches`-metodin argumenttina:

```python
from query_parser import parse
from statistics import Statistics
from player_reader import PlayerReader

reader = PlayerReader("https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt")
stats = Statistics(reader)
matcher = parse(
    "team = PHI and assists >= 10 and goals < 10 "
    "or team = EDM and points >= 50"
)

for player in stats.matches(matcher):
    print(player)
```

## Toteutuksen rakenne

`parse(query)` tokenisoi merkkijonon ja jäsentää ehdot etusijajärjestyksessä. Se ei sisällä pelaajien ehtojen arviointilogiikkaa: yksittäisten ehtojen ja boolean-operaattorien toiminta tulee `matchers.py`-moduulin luokista.

```mermaid
flowchart LR
    Q["Kyselymerkkijono"] --> P["query_parser.parse"]
    P --> T["Tokenisointi ja jäsennys"]
    T --> B["QueryBuilder"]
    B --> M["Matcher-oliot"]
    M --> S["Statistics.matches"]
    S --> R["Sopivat Player-oliot"]
```

Jäsennin käsittelee `and`-haarat ennen `or`-haaroja. `QueryBuilder` kokoaa AND-ehdot `And`-matcheriksi, negaa yksittäisen ehdon `Not`-matcherilla ja yhdistää OR-haarat `one_of`-metodilla.

```mermaid
flowchart TD
    OR["OR: vaihtoehtoiset haarat"]
    AND1["AND: PHI-haaran kaikki ehdot"]
    AND2["AND: EDM-haaran kaikki ehdot"]
    OR --> AND1
    OR --> AND2
    AND1 --> PHI1["team = PHI"]
    AND1 --> PHI2["assists >= 10"]
    AND1 --> PHI3["goals < 10"]
    AND2 --> EDM1["team = EDM"]
    AND2 --> EDM2["points >= 50"]
```

Parserin kielioppi vastaa seuraavaa rakennetta:

```text
expression       := and_expression ("or" and_expression)*
and_expression   := unary_condition ("and" unary_condition)*
unary_condition  := ["not"] predicate
predicate        := team_condition | numeric_condition
team_condition   := "team" "=" identifier
numeric_condition := attribute (">=" | "<") integer
```

Ehtojen luokat `PlaysIn`, `HasAtLeast` ja `HasFewerThan` arvioivat yksittäiset pelaajaominaisuudet. `And`, `Or` ja `Not` yhdistävät tai kääntävät näitä ehtoja. Lopuksi `Statistics.matches` kutsuu muodostetun matcher-olion `test(player)`-metodia jokaiselle pelaajalle.
