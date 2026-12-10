import hashlib
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("rfid.db")


def hash_rfid(value: str) -> str:
   #Return a stable digest so the raw card number is never stored."""
    return hashlib.sha256(value.strip().encode("utf-8")).hexdigest()


def ensure_tables(connection: sqlite3.Connection) -> None:
    connection.execute(
        """CREATE TABLE IF NOT EXISTS rfid (
               rfid_num TEXT PRIMARY KEY NOT NULL,
               image_hash TEXT,
               priv_lvl INTEGER
           )"""
    )
    connection.execute(
        """CREATE TABLE IF NOT EXISTS scan_log (
               scan_id INTEGER PRIMARY KEY,
               rfid TEXT NOT NULL,
               rfid_passFail INTEGER NOT NULL CHECK (rfid_passFail IN (0, 1)),
               face TEXT,
               face_passFail INTEGER CHECK (face_passFail IN (0, 1))
           )"""
    )


def query_db(check: str, db_path: Path = DB_PATH) -> bool:
    #Return True when the card number matches a registered RFID
    normalized = check.strip()
    card_hash = hash_rfid(normalized)
    valid_format = bool(normalized) and normalized.isdigit()

    with sqlite3.connect(db_path) as connection:
        ensure_tables(connection)
        row = None
        if valid_format:
            row = connection.execute(
                "SELECT 1 FROM rfid WHERE rfid_num = ? LIMIT 1",
                (card_hash,),
            ).fetchone()
        passed = valid_format and row is not None
        connection.execute(
            "INSERT INTO scan_log (rfid, rfid_passFail, face, face_passFail) "
            "VALUES (?, ?, NULL, NULL)",
            (card_hash, int(passed)),
        )

    return passed


def main() -> None:
    card_number = input("Scan RFID card: ").strip()
    print("Valid card" if query_db(card_number) else "Invalid card")


if __name__ == "__main__":
    main()
