# %% packages
import random
import sqlite3
from typing import Optional, List
import pandas as pd

# %%
def _get_tables(conn: sqlite3.Connection) -> List[str]:
	cur = conn.cursor()
	cur.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name;")
	return [row[0] for row in cur.fetchall()]


def _get_columns(conn: sqlite3.Connection, table: str) -> List[str]:
	cur = conn.cursor()
	cur.execute(f"PRAGMA table_info({table});")
	return [row[1] for row in cur.fetchall()]


def _choose_table(conn: sqlite3.Connection) -> str:
	tables = _get_tables(conn)
	if not tables:
		raise RuntimeError("No tables found in database.")
	# Prefer typical names
	preferred = ["characters", "charaters", "wuxia_characters", "names"]
	for name in preferred:
		if name in tables:
			return name
	# Fallback to the first table
	return tables[0]


def _choose_sort_column(cols: List[str]) -> Optional[str]:
	# Try common ranking/score columns
	candidates = [
		"rank",
		"知名度等级",
		"frequency",
		"count",
		"score",
		"weight",
		"occurrences",
	]
	for c in candidates:
		if c in cols:
			return c
	# If none matched, return None for unordered LIMIT
	return None


def sample_charaters(db_path: str = "wuxia_characters.db",
							  table: Optional[str] = None,
							  top_n: int = 100,
							  sample_n: int = 20,
							  random_seed: Optional[int] = 42) -> pd.DataFrame:
	"""Select top N characters, then randomly sample M as a DataFrame.

	Args:
		db_path: Path to the SQLite database file.
		table: Table name (auto-detected if None).
		top_n: Number of top characters to select first (default: 100).
		sample_n: Number of characters to randomly sample (default: 20).
		random_seed: Random seed for reproducibility (default: 42).

	Returns:
		A DataFrame containing the randomly sampled characters.

	- Attempts to detect the table automatically if not provided.
	- Chooses a sensible sort column if available; else uses natural ordering.
	"""
	conn = sqlite3.connect(db_path)
	try:
		tbl = table or _choose_table(conn)
		cols = _get_columns(conn, tbl)
		sort_col = _choose_sort_column(cols)

		if sort_col:
			query = f"SELECT * FROM {tbl} ORDER BY {sort_col} DESC LIMIT {top_n};"
		else:
			query = f"SELECT * FROM {tbl} LIMIT {top_n};"

		top_df = pd.read_sql_query(query, conn)
		if top_df.empty:
			raise RuntimeError(f"Top-{top_n} selection returned no rows.")
		
		n = min(sample_n, len(top_df))
		sample_df = top_df.sample(n=n, random_state=random_seed).reset_index(drop=True)
		return sample_df
	finally:
		conn.close()

# %%
if __name__ == "__main__":
	# Simple CLI run that prints the sampled DataFrame
	df = sample_charaters(random_seed=random.randint(0, 1_000_000))
	# Print head to keep output concise; uncomment to print all
	pd.set_option("display.max_columns", None)
	pd.set_option("display.width", 120)
	print(df.tail())

# %%
