import json
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).parent
json_path = ROOT / "charaters.json"
csv_path = ROOT / "charaters.csv"

def main() -> None:
    if not json_path.exists():
        raise FileNotFoundError(f"JSON file not found: {json_path}")

    with json_path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    # Expect a list of objects where keys are Chinese field names.
    if not isinstance(data, list):
        raise ValueError("Expected a JSON array of character objects.")

    df = pd.DataFrame(data)
    # Preserve column order as in first object if possible
    if data:
        first_keys = list(data[0].keys())
        df = df.reindex(columns=first_keys)

    # Write CSV with UTF-8 encoding, no index
    df.to_csv(csv_path, index=False, encoding="utf-8")
    print(f"Wrote CSV: {csv_path}")

if __name__ == "__main__":
    main()
