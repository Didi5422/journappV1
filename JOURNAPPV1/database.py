import sqlite3
import os

DB_PATH = "journal.db"

# --- Création initiale de la base de données ---
def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT,
        capital REAL DEFAULT 0
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS trades (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        date TEXT,
        pair TEXT,
        type TEXT,
        somme_risque REAL,
        resultat REAL,
        capital_apres_trade REAL,
        setup TEXT,
        commentaire TEXT
    )
    """)

    conn.commit()
    conn.close()

init_db()

# --- Fonctions Utilisateurs ---
def add_user(username, password, capital):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (username, password, capital) VALUES (?, ?, ?)",
                   (username, password, capital))
    conn.commit()
    conn.close()

def get_user(username, password):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    user = cursor.fetchone()
    conn.close()
    return user

def get_user_capital(username):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT capital FROM users WHERE username=?", (username,))
    result = cursor.fetchone()
    conn.close()
    return result[0] if result else 0

def update_user_capital(username, new_capital):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("UPDATE users SET capital=? WHERE username=?", (new_capital, username))
    conn.commit()
    conn.close()

# --- Fonctions Trades ---
def get_trades(username):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM trades WHERE username=?", (username,))
    trades = cursor.fetchall()
    conn.close()
    return trades
