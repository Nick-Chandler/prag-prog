# reset exercise - clears json folder

from pathlib import Path

json_path = Path("json")


if __name__ == "__main__":
	for f in json_path.iterdir():
		f.unlink()
			
		