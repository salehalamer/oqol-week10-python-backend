import json
from pathlib import Path


def save_summary(path: Path, payload: dict) -> None:
    with path.open("w", encoding="utf-8") as file:
        json.dump(payload, file, ensure_ascii=False, indent=2)


def load_summary(path: Path) -> dict:
    try:
        with path.open("r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return {"status": "missing", "records": []}


def main() -> None:
    out_file = Path("summary.json")
    save_summary(out_file, {"week": 10, "status": "completed"})
    print(load_summary(out_file))


if __name__ == "__main__":
    main()
