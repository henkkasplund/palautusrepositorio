from statistics import Statistics
from player_reader import PlayerReader
from query_parser import parse


def main():
    url = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
    reader = PlayerReader(url)
    stats = Statistics(reader)

    queries = (
        "team = NYR and goals >= 10 and goals < 20",
        "team = PHI and assists >= 10 and goals < 10 "
        "or team = EDM and points >= 50",
    )

    for query in queries:
        print(f"Query: {query}")
        for player in stats.matches(parse(query)):
            print(player)


if __name__ == "__main__":
    main()
