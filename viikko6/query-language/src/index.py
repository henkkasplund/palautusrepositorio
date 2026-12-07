from statistics import Statistics
from player_reader import PlayerReader
from matchers import And, HasAtLeast, PlaysIn, All, Not, HasFewerThan

def main():
    url = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
    reader = PlayerReader(url)
    stats = Statistics(reader)

    matcher_1 = And(
        HasFewerThan(2, "goals"),
        Not(PlaysIn("PHI")),
        PlaysIn("NYR")
    )

    matcher_2 = And(
        Not(HasAtLeast(2, "goals")),
        PlaysIn("NYR")
    )

    for player in stats.matches(matcher_1):
        print(player)

    for player in stats.matches(matcher_2):
        print(player)

    print(len(stats.matches(All())))


if __name__ == "__main__":
    main()
