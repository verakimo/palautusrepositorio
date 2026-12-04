import pytest

from player import Player
from query_parser import parse


@pytest.mark.parametrize(
    ("query", "player", "expected"),
    [
        ("team = NYR", Player("Alex", "NYR", 4, 8), True),
        ("team = NYR", Player("Jamie", "PHI", 4, 8), False),
        ("goals >= 10", Player("Alex", "NYR", 10, 0), True),
        ("goals >= 10", Player("Jamie", "NYR", 9, 0), False),
        ("goals < 20", Player("Alex", "NYR", 19, 0), True),
        ("goals < 20", Player("Jamie", "NYR", 20, 0), False),
        ("points >= 12", Player("Alex", "NYR", 4, 8), True),
    ],
)
def test_parse_atomic_predicates(query, player, expected):
    assert parse(query).test(player) is expected


def test_and_requires_every_condition():
    matcher = parse("team = PHI and goals >= 10")

    assert matcher.test(Player("Alex", "PHI", 10, 0))
    assert not matcher.test(Player("Jamie", "PHI", 9, 0))
    assert not matcher.test(Player("Taylor", "EDM", 10, 0))


def test_or_groups_and_conditions_with_and_precedence():
    matcher = parse(
        "team = PHI and assists >= 10 and goals < 10 "
        "or team = EDM and points >= 50"
    )
    players = [
        Player("PHI qualifies", "PHI", 9, 10),
        Player("PHI too many goals", "PHI", 10, 10),
        Player("EDM qualifies", "EDM", 25, 25),
        Player("EDM too few points", "EDM", 24, 25),
        Player("Other team", "NYR", 50, 50),
    ]

    assert [player.name for player in players if matcher.test(player)] == [
        "PHI qualifies",
        "EDM qualifies",
    ]


def test_not_negates_one_condition_before_and():
    matcher = parse("not team = NYR and goals >= 10")

    assert matcher.test(Player("Alex", "PHI", 10, 0))
    assert not matcher.test(Player("Jamie", "NYR", 10, 0))
    assert not matcher.test(Player("Taylor", "PHI", 9, 0))


def test_not_negates_numeric_condition():
    matcher = parse("not goals >= 10")

    assert matcher.test(Player("Alex", "PHI", 9, 0))
    assert not matcher.test(Player("Jamie", "PHI", 10, 0))


@pytest.mark.parametrize(
    "query",
    [
        "",
        "shots >= 10",
        "goals > 10",
        "team =",
        "goals >= 10 extra",
        "not",
        "team = NYR and",
    ],
)
def test_invalid_queries_raise_value_error(query):
    with pytest.raises(ValueError):
        parse(query)