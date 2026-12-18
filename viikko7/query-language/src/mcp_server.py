from pathlib import Path

from mcp.server import MCPServer
from statistics import Statistics
from player_reader import PlayerReader
from query_parser import parse

URL = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
LOG_FILE = Path(__file__).parent.parent / "mcp.log"

stats = Statistics(PlayerReader(URL))
mcp = MCPServer("NHL-tilastot")


def log(message: str):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        print(message, file=f)


@mcp.tool()
def top_scorers(how_many: int) -> list[str]:
    """Return the players with the most points (goals + assists) in the NHL 2024-25 season,
    sorted by points in descending order. how_many is the number of players to return."""
    log(f"top_scorers(how_many={how_many!r})")
    return [str(player) for player in stats.top_scorers(how_many)]


@mcp.tool()
def team_players(team: str) -> list[str]:
    """Return all players of the given NHL team in the 2024-25 season.
    team must be the official three-letter team abbreviation in uppercase,
    e.g. NYR (New York Rangers), EDM (Edmonton Oilers), TOR (Toronto Maple Leafs)."""
    log(f"team_players(team={team!r})")
    return [str(player) for player in stats.team(team)]


@mcp.tool()
def query_players(query: str) -> str:
    """Return the NHL 2024-25 players matching a query written in the query language below.

    Conditions:
      team = XXX       player plays in team XXX (three-letter uppercase abbreviation, e.g. NYR, EDM)
      ATTR >= N        player has at least N of ATTR
      ATTR < N         player has fewer than N of ATTR
    ATTR is one of: goals, assists, points.

    Combine conditions with 'and' and 'or'. 'and' binds tighter than 'or'.
    Parentheses are not supported.

    Examples:
      team = NYR and goals >= 10 and goals < 20
      team = EDM and points >= 50
      goals >= 40 or assists >= 70
    """
    log(f"query_players(query={query!r})")
    try:
        matcher = parse(query)
    except ValueError as error:
        return f"Invalid query: {error}"

    players = stats.matches(matcher)
    if not players:
        return "No players matched the query."
    return "\n".join(str(player) for player in players)


if __name__ == "__main__":
    mcp.run()
