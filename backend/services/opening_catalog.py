from pathlib import Path
import csv

def loadMoves(opening):
	DATA_DIR = Path(__file__).resolve().parents[1] / "data"
	files = ["a", "b", "c", "d", "e"]

	for f in files:
		with open(DATA_DIR / f"{f}.tsv", 'r') as file:
			target = opening.strip().casefold()
			rows = csv.DictReader(file, delimiter="\t")

			for row in rows:
				if target in row["name"].strip().casefold():
					return row["pgn"]

	return None