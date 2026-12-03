import chess.pgn
from io import StringIO

def pgn_to_play(pgn: str) -> str:
    game = chess.pgn.read_game(StringIO(pgn))

    if game is None or game.errors:
        raise ValueError("Некорректная последовательность ходов в справочнике")

    play = ",".join(move.uci() for move in game.mainline_moves())

    if not play:
        raise ValueError("В записи дебюта нет ходов")

    return play


async def getOpeningStats(
	pgn: str,
	client: httpx.AsyncClient,
	token: str,
	month: str,
	speeds: str
) -> dict[str, int]:
	play = pgn_to_play(pgn)

	response = await client.get(
		"https://explorer.lichess.org/lichess",
		params={
			"variant": "standard",
			"play": play,
			"speeds": speeds,
			"since": month,
			"until": month
		},
		headers={"Authorization": f"Bearer {token}"},
	)

	response.raise_for_status()

	print("Play " + play)
	print("Url ", response.request.url)

	data = response.json()
	return {
		"white": data["white"],
		"draws": data["draws"],
		"black": data["black"]
	}