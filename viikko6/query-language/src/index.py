from statistics import Statistics
from player_reader import PlayerReader
from matchers import And, HasAtLeast, PlaysIn, All, Not, HasFewerThan, Or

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

    matcher_3 = Or(
        HasAtLeast(45, "goals"),
        HasAtLeast(70, "assists")
    )

    matcher_4 = And(
        HasAtLeast(70, "points"),
        Or(
            PlaysIn("COL"),
            PlaysIn("FLA"),
            PlaysIn("BOS")
        )
    )

    print(len(stats.matches(All())))

    for player in stats.matches(matcher_1):
        print(player)

    print("-----------------")

    for player in stats.matches(matcher_2):
        print(player)

    print("-----------------")

    for player in stats.matches(matcher_3):
        print(player)

    print("-----------------")

    for player in stats.matches(matcher_4):
        print(player)

    print("-----------------")



if __name__ == "__main__":
    main()
