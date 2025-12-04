import sqlite3
import pandas as pd
from pathlib import Path

def import_characters_to_db(csv_path: str, db_path: str) -> None:
    """
    Import character data from CSV file to SQLite database.
    
    Args:
        csv_path: Path to the CSV file
        db_path: Path to the SQLite database file
    """
    # Read CSV file
    df = pd.read_csv(csv_path)
    
    # Create connection to SQLite database
    conn = sqlite3.connect(db_path)
    
    try:
        # Create table and insert data
        # If table exists, replace it
        df.to_sql('charaters', conn, if_exists='replace', index=False)
        conn.commit()
        print(f"Successfully imported {len(df)} characters to {db_path}")
        print(f"Table 'charaters' created with columns: {', '.join(df.columns.tolist())}")
    except Exception as e:
        print(f"Error importing data: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    # Get the directory where this script is located
    script_dir = Path(__file__).parent
    csv_file = script_dir / "characters.csv"
    db_file = script_dir / "wuxia_characters.db"
    
    if csv_file.exists():
        import_characters_to_db(str(csv_file), str(db_file))
    else:
        print(f"Error: CSV file not found at {csv_file}")
