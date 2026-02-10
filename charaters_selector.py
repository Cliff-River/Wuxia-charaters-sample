# %% packages
import random
import sqlite3
from typing import Optional, List, Dict, Any, Tuple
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


def _build_where_clause(filters: Dict[str, Any]) -> Tuple[str, List[Any]]:
	"""Build a WHERE clause from filter dictionary.
	
	Args:
		filters: Dictionary where:
			- Key: column name
			- Value: can be:
				- A scalar (exact match)
				- A tuple (min, max) for range filtering
				- A list (any of these values)
				- A dict with "contains" key for substring matching
	
	Returns:
		Tuple of (where_clause_string, parameters_list) for parameterized query.
		
	Examples:
		_build_where_clause({"所属门派": "少林派"})
		# Returns: ("WHERE `所属门派` = ?", ["少林派"])
		
		_build_where_clause({"知名度等级": (7, 10)})
		# Returns: ("WHERE `知名度等级` >= ? AND `知名度等级` <= ?", [7, 10])
		
		_build_where_clause({"所属门派": ["少林派", "武当派"]})
		# Returns: ("WHERE `所属门派` IN (?, ?)", ["少林派", "武当派"])
	"""
	if not filters:
		return "", []
	
	conditions = []
	params = []
	
	for col, condition in filters.items():
		# Escape column name
		col_escaped = f"`{col}`"
		
		# Range filtering (tuple of min, max)
		if isinstance(condition, tuple) and len(condition) == 2:
			min_val, max_val = condition
			conditions.append(f"{col_escaped} >= ? AND {col_escaped} <= ?")
			params.extend([min_val, max_val])
		
		# Multiple values (list)
		elif isinstance(condition, list):
			placeholders = ", ".join(["?"] * len(condition))
			conditions.append(f"{col_escaped} IN ({placeholders})")
			params.extend(condition)
		
		# Substring match (dict with "contains" key)
		elif isinstance(condition, dict) and "contains" in condition:
			search_str = condition["contains"]
			conditions.append(f"{col_escaped} LIKE ?")
			params.append(f"%{search_str}%")
		
		# Exact match (scalar)
		else:
			conditions.append(f"{col_escaped} = ?")
			params.append(condition)
	
	where_clause = "WHERE " + " AND ".join(conditions) if conditions else ""
	return where_clause, params


def sample_charaters(db_path: str = "wuxia_characters.db",
							  table: Optional[str] = None,
							  top_n: int = 100,
							  sample_n: int = 20,
						  random_seed: Optional[int] = 42,
						  filters: Optional[Dict[str, Any]] = None) -> pd.DataFrame:
	"""Select top N characters (with optional WHERE filters), then randomly sample M as a DataFrame.

	Args:
		db_path: Path to the SQLite database file.
		table: Table name (auto-detected if None).
		top_n: Number of top characters to select first (default: 100).
		sample_n: Number of characters to randomly sample (default: 20).
		random_seed: Random seed for reproducibility (default: 42).
		filters: Optional dictionary of WHERE clause filters.

	Returns:
		A DataFrame containing the randomly sampled characters.

	- Attempts to detect the table automatically if not provided.
	- Chooses a sensible sort column if available; else uses natural ordering.
	- Applies WHERE filters if provided.
	
	Filter Examples:
		# Exact match
		sample_charaters(filters={"所属门派": "少林派"})
		
		# Range (fame level 7-10)
		sample_charaters(filters={"知名度等级": (7, 10)})
		
		# Multiple values
		sample_charaters(filters={"所属门派": ["少林派", "武当派"]})
		
		# Substring match
		sample_charaters(filters={"武功特点": {"contains": "剑法"}})
		
		# Combined
		sample_charaters(filters={
			"所属门派": "少林派",
			"知名度等级": (7, 10)
		})
	"""
	conn = sqlite3.connect(db_path)
	try:
		tbl = table or _choose_table(conn)
		cols = _get_columns(conn, tbl)
		sort_col = _choose_sort_column(cols)

		# Build WHERE clause from filters
		where_clause, where_params = _build_where_clause(filters or {})

		# Build query with optional WHERE and ORDER BY
		if sort_col:
			query = f"SELECT * FROM {tbl} {where_clause} ORDER BY {sort_col} DESC LIMIT {top_n};"
		else:
			query = f"SELECT * FROM {tbl} {where_clause} LIMIT {top_n};"

		top_df = pd.read_sql_query(query, conn, params=where_params)
		if top_df.empty:
			raise RuntimeError(f"Top-{top_n} selection returned no rows (check filters).")
		
		n = min(sample_n, len(top_df))
		sample_df = top_df.sample(n=n, random_state=random_seed).reset_index(drop=True)
		return sample_df
	finally:
		conn.close()

# %%
if __name__ == "__main__":
	# Simple CLI run that prints the sampled DataFrame
	df = sample_charaters(random_seed=random.randint(0, 1_000_000), filters={
		"知名作品" : ["天龙八部"],
	})
	# Print head to keep output concise; uncomment to print all
	pd.set_option("display.max_columns", None)
	pd.set_option("display.width", 120)
	print(df.tail())

# %%
