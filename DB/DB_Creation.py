import os
import sqlite3
from pathlib import Path
from typing import Any

from dotenv import load_dotenv

from Cards.RFID_Card import RFIDCard

load_dotenv()
DB_PATH = os.getenv("DB_PATH")


def create_DB(db_path: Path = DB_PATH) -> None:
    with sqlite3.connect(db_path) as connection:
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
        connection.execute(
            """CREATE TABLE IF NOT EXISTS rooms (
                   room_no INTEGER PRIMARY KEY,
                   room_name TEXT,
                   students TEXT
               )"""
        )


def insert_DB(id: RFIDCard, db_path: Path = DB_PATH) -> None:
    create_DB(db_path)

    try:
        with sqlite3.connect(db_path) as connection:
            connection.execute(
                "INSERT INTO rfid (rfid_num, priv_lvl) VALUES (?, ?)",
                (id.number, id.privilege),
            )
    except sqlite3.IntegrityError as e:
        raise e


def edit_DB():
    pass


def remove_from_DB():
    pass


def get_rfid(db_path: Path = DB_PATH) -> list[tuple[Any, ...]]:
    return get_database("rfid", db_path)


def get_scan_log(db_path: Path = DB_PATH) -> list[tuple[Any, ...]]:
    return get_database("scan_log", db_path)


def get_rooms(db_path: Path = DB_PATH) -> list[tuple[Any, ...]]:
    return get_database("rooms", db_path)


def get_database(table, db_path: Path) -> list[tuple[Any, ...]]:
    try:
        with sqlite3.connect(db_path) as connection:
                rows = connection.execute(f"SELECT * FROM {table}").fetchall()
    except sqlite3.OperationalError as e:
        raise e

    return rows


def get_DB(logs: bool, db_path: Path = DB_PATH) -> list[Any]:
    rows = ""

    try:
        with sqlite3.connect(db_path) as connection:
            if logs :
                rows = connection.execute(
                    "SELECT rfid_num, image_hash, priv_lvl FROM rfid"
                ).fetchall()

            else :
                with sqlite3.connect(db_path) as connection:
                    rows = connection.execute(
                        "SELECT rfid, rfid_passFail, face, face_passFail FROM scan_log"
                    ).fetchall()
    except sqlite3.OperationalError as e:
        raise e

    return rows

