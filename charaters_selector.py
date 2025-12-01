# %% packages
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
		"popularity",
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


def select_top_500_random_100(db_path: str = "wuxia_characters.db",
							  table: Optional[str] = None,
							  random_seed: Optional[int] = 42) -> pd.DataFrame:
	"""Select top 500 characters, then randomly sample 100 as a DataFrame.

	- Attempts to detect the table automatically if not provided.
	- Chooses a sensible sort column if available; else uses natural ordering.
	"""
	conn = sqlite3.connect(db_path)
	try:
		tbl = table or _choose_table(conn)
		cols = _get_columns(conn, tbl)
		sort_col = _choose_sort_column(cols)

		if sort_col:
			query = f"SELECT * FROM {tbl} ORDER BY {sort_col} DESC LIMIT 500;"
		else:
			query = f"SELECT * FROM {tbl} LIMIT 500;"

		top_df = pd.read_sql_query(query, conn)
		if top_df.empty:
			raise RuntimeError("Top-500 selection returned no rows.")
		
		n = min(100, len(top_df))
		sample_df = top_df.sample(n=n, random_state=random_seed).reset_index(drop=True)
		return sample_df
	finally:
		conn.close()

# %%

if __name__ == "__main__":
	# Simple CLI run that prints the sampled DataFrame
	df = select_top_500_random_100()
	# Print head to keep output concise; uncomment to print all
	pd.set_option("display.max_columns", None)
	pd.set_option("display.width", 120)
	print(df.tail())

# %%
