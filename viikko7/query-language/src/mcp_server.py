from pathlib import Path

from mcp.server import MCPServer
from player_reader import PlayerReader
from query_parser import parse
from statistics import Statistics


LOG_FILE = Path(__file__).parent.parent / "mcp.log"

def log(message: str) -> None:
    with open(LOG_FILE, "a", encoding="utf-8") as file:
        print(message, file=file)


URL = "https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt"
stats = Statistics(PlayerReader(URL))

mcp = MCPServer("NHL-tilastot")


@mcp.tool()
def top_scorers(how_many: int) -> list[str]:
    """Return the players with the most points in the NHL 2024-25 season.

    Args:
        how_many: The number of top-scoring players to return.
    """
    log(f"top_scorers(how_many={how_many})")
    return [str(player) for player in stats.top_scorers(how_many)]


@mcp.tool()
def team_players(team: str) -> list[str]:
    """Return the players from a team as strings.

    Args:
        team: Exact team abbreviation, for example ``NYR``.

    Returns:
        A list of matching players. The equivalent query-language condition is
        ``team = NYR``. Conditions can be combined with ``and``, for example
        ``team = NYR and goals >= 10``.
    """
    log(f"team_players(team={team!r})")
    return [str(player) for player in stats.team(team)]


@mcp.tool()
def query_players(query: str) -> str:
    """Filter NHL players using the query language.

    Use this tool when the user asks for players matching conditions on team,
    goals, assists, or points. For example: ``team = NYR and goals >= 10``.
    Use ``team_players`` to list a team's players without statistical filters.
    Use ``top_scorers`` to find the league's top scorers.
    """
    log(f"query_players(query={query!r})")
    players = stats.matches(parse(query))
    return "\n".join(str(player) for player in players)


if __name__ == "__main__":
    mcp.run()