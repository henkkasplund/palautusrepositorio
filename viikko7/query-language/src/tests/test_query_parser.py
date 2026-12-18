import pytest

from player import Player
from query_parser import parse


def test_parse_team_condition():
    matcher = parse("team = TOR")

    assert matcher.test(Player("Player", "TOR", 0, 0))
    assert not matcher.test(Player("Player", "NYR", 0, 0))


def test_parse_at_least_condition():
    matcher = parse("goals >= 10")

    assert matcher.test(Player("Player", "TOR", 10, 0))
    assert not matcher.test(Player("Player", "TOR", 9, 0))


def test_parse_fewer_than_condition():
    matcher = parse("goals < 10")

    assert matcher.test(Player("Player", "TOR", 9, 0))
    assert not matcher.test(Player("Player", "TOR", 10, 0))


def test_parse_and_group_requires_every_condition():
    matcher = parse("team = NYR and goals >= 10 and goals < 20")

    assert matcher.test(Player("Player", "NYR", 15, 0))
    assert not matcher.test(Player("Player", "NYR", 9, 0))
    assert not matcher.test(Player("Player", "NYR", 20, 0))
    assert not matcher.test(Player("Player", "TOR", 15, 0))


def test_parse_rejects_empty_condition_in_and_group():
    with pytest.raises(ValueError):
        parse("team = NYR and and goals >= 10")


def test_parse_or_groups_split_on_whole_word_not_team_substring():
    matcher = parse("team = TOR or goals >= 40")

    assert matcher.test(Player("Player", "TOR", 0, 0))
    assert matcher.test(Player("Player", "NYR", 40, 0))
    assert not matcher.test(Player("Player", "NYR", 39, 0))


def test_parse_and_has_higher_precedence_than_or():
    matcher = parse(
        "team = PHI and assists >= 10 and goals < 10 "
        "or team = EDM and points >= 50"
    )

    assert matcher.test(Player("Player", "PHI", 9, 10))
    assert not matcher.test(Player("Player", "PHI", 10, 20))
    assert matcher.test(Player("Player", "EDM", 30, 20))
    assert not matcher.test(Player("Player", "EDM", 30, 19))
    assert not matcher.test(Player("Player", "TOR", 50, 0))


@pytest.mark.parametrize("query", ["or team = TOR", "team = TOR or", "team = TOR or or goals >= 40"])
def test_parse_rejects_empty_or_group(query):
    with pytest.raises(ValueError):
        parse(query)


@pytest.mark.parametrize("query", ["team >= 5", "goals = 10", "goals >= many", "goals <", ""])
def test_parse_rejects_invalid_single_conditions(query):
    with pytest.raises(ValueError):
        parse(query)
