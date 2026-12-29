import sqlite3
from config import DB_NAME


def get_connection(db_path: str = DB_NAME):
    return sqlite3.connect(db_path)


def init_db(db_path: str = DB_NAME):
    with get_connection(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS registrations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                club TEXT NOT NULL,
                count INTEGER NOT NULL
            )
            """
        )
        conn.commit()


def has_registered(name: str, club: str, db_path: str = DB_NAME) -> bool:
    with get_connection(db_path) as conn:
        cur = conn.execute(
            "SELECT 1 FROM registrations WHERE name = ? AND club = ? LIMIT 1",
            (name, club),
        )
        return cur.fetchone() is not None


def get_club_registered_count(club: str, db_path: str = DB_NAME) -> int:
    with get_connection(db_path) as conn:
        cur = conn.execute(
            "SELECT COALESCE(SUM(count), 0) FROM registrations WHERE club = ?",
            (club,),
        )
        return int(cur.fetchone()[0])


def insert_registration(name: str, club: str, count: int, db_path: str = DB_NAME) -> int:
    with get_connection(db_path) as conn:
        cur = conn.execute(
            "INSERT INTO registrations (name, club, count) VALUES (?, ?, ?)",
            (name, club, count),
        )
        conn.commit()
        return cur.lastrowid


def get_registration_by_id(reg_id: int, db_path: str = DB_NAME):
    with get_connection(db_path) as conn:
        cur = conn.execute(
            "SELECT id, name, club, count FROM registrations WHERE id = ?",
            (reg_id,),
        )
        return cur.fetchone()


def delete_registration(reg_id: int, db_path: str = DB_NAME) -> bool:
    with get_connection(db_path) as conn:
        cur = conn.execute("DELETE FROM registrations WHERE id = ?", (reg_id,))
        conn.commit()
        return cur.rowcount > 0
