import sqlite3
import json

# Read the JSON file
with open('charaters.json', 'r', encoding='utf-8') as f:
    characters = json.load(f)

# Connect to SQLite database (creates it if it doesn't exist)
conn = sqlite3.connect('wuxia_characters.db')
cursor = conn.cursor()

# Create the table
cursor.execute('''
CREATE TABLE IF NOT EXISTS characters (
    id INTEGER PRIMARY KEY,
    姓名 TEXT NOT NULL,
    绰号 TEXT,
    所属门派 TEXT,
    武功特点 TEXT,
    知名作品 TEXT,
    知名度等级 INTEGER,
    人物简介 TEXT
)
''')

# Insert data
for char in characters:
    cursor.execute('''
    INSERT OR REPLACE INTO characters 
    (id, 姓名, 绰号, 所属门派, 武功特点, 知名作品, 知名度等级, 人物简介)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        char['id'],
        char['姓名'],
        char['绰号'],
        char['所属门派'],
        char['武功特点'],
        char['知名作品'],
        char['知名度等级'],
        char['人物简介']
    ))

# Commit and close
conn.commit()
print(f"Successfully imported {len(characters)} characters to the database.")

# Display a few records to verify
cursor.execute('SELECT * FROM characters LIMIT 5')
print("\nFirst 5 records:")
for row in cursor.fetchall():
    print(row)

conn.close()
print("\nDatabase 'wuxia_characters.db' created successfully!")
