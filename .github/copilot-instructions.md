# Wuxia Character Names Project

## Project Overview
This project manages a database of Chinese Wuxia (martial arts fiction) characters, storing character information in Chinese with fields like 姓名 (name), 绰号 (nickname), 所属门派 (sect/school), 武功特点 (martial arts skills), etc.

## Architecture & Data Flow
1. **Source Data**: `charaters.json` contains 2000+ Wuxia characters with Chinese text fields (note: "charaters" is a consistent typo throughout the project)
2. **Database**: SQLite database (`wuxia_characters.db`) created by `import_to_db.py`
3. **Selection Logic**: `charaters_selector.py` provides smart sampling functionality

## Key Files

### `import_to_db.py`
Creates SQLite database with schema:
```
characters (id, 姓名, 绰号, 所属门派, 武功特点, 知名作品, 知名度等级, 人物简介)
```
Run once to initialize: `python import_to_db.py`

### `charaters_selector.py`
Core sampling function: `sample_charaters(db_path, table, top_n=100, sample_n=20, random_seed=42)`
- Auto-detects table name (tries "characters", "charaters", etc.)
- Intelligently sorts by `知名度等级` (fame level) if column exists
- Selects top N records, then randomly samples M from those
- Returns pandas DataFrame

Can be executed as Jupyter-style cells (marked with `# %%`)

### `charaters.json`
JSON array with Chinese character data. Field `知名度等级` (1-10 scale) indicates character fame/popularity.

## Conventions

### Naming
- "charaters" (typo) is intentional and used consistently across filenames and code
- Chinese field names are preserved throughout (don't translate column names)
- Variable names use English: `char`, `df`, `conn`, `tbl`

### Database Queries
- Use parameterized f-strings for table/column names (they're controlled internally)
- Always use context managers or try/finally for SQLite connections
- Prefer pandas `read_sql_query()` for result sets

### Python Environment
- Python 3.13+
- Dependencies: `pandas`, `ipykernel` (for notebook-style development)
- Use `uv` as a virtual environment manager
- Virtual environment located at `.venv/` (PowerShell activation script used)

## Development Workflow
1. Activate venv: `& .\.venv\Scripts\Activate.ps1` (PowerShell on Windows)
2. Initialize database (first time): `python import_to_db.py`
3. Test sampling: `python charaters_selector.py` (prints sample DataFrame)
4. Interactive development: Use `# %%` cell markers for Jupyter-style execution

## Common Tasks
- **Add new characters**: Edit `charaters.json`, re-run `import_to_db.py`
- **Change sampling logic**: Modify `_choose_sort_column()` candidates in `charaters_selector.py`
- **Custom queries**: Use `sample_charaters()` with different `top_n`/`sample_n` parameters
