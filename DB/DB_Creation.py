import json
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
           	       student_id TEXT PRIMARY KEY NOT NULL,
                   rfid_num TEXT,
                   image_hash TEXT,
                   priv_lvl INTEGER
               )"""
        )
        connection.execute(
            """CREATE TABLE IF NOT EXISTS scan_log (
                   scan_attempt INTEGER PRIMARY KEY,
                   room_no INTEGER, 
                   rfid TEXT NOT NULL,
                   rfid_pass_fail INTEGER NOT NULL CHECK (rfid_passFail IN (0, 1)),
                   face TEXT,
                   face_pass_fail INTEGER CHECK (face_passFail IN (0, 1))
               )"""
        )
        connection.execute(
            """CREATE TABLE IF NOT EXISTS rooms (
                   room_no INTEGER PRIMARY KEY,
                   room_name TEXT,
                   students TEXT
               )"""
        )

# Add data to the database

def add_rfid(id: RFIDCard, db_path : Path = DB_PATH) -> None:
    statement = "INSERT INTO rfid (student_id, rfid_num, image_hash, priv_lvl) VALUES (?, ?, ?, ?)"
    parameters = (id.student_id, id.number, id.image_hash, id.privilege)
    insert_database(statement, parameters, db_path)


def add_log(room_no : int, rfid: str, rfid_pass_fail : bool, face_hash: str, face_pass_fail : bool, db_path : Path = DB_PATH) -> None:
    statement = "INSERT INTO scan_log (room_no, rfid, rfid_pass_fail, face, face_pass_fail) VALUES (?, ?, ?, ?)"
    parameters = (room_no, rfid, rfid_pass_fail, face_hash, face_pass_fail)
    insert_database(statement, parameters, db_path)


def add_room(room_no : int, room_name : str, students : list[str], db_path : Path = DB_PATH) -> None:
    statement = "INSERT INTO rooms (room_no, room_name, students) VALUES (?, ?, ?)"
    parameters = (room_no, room_name, json.dumps(students))
    insert_database(statement, parameters, db_path)


def insert_database(statement : str, parameters : tuple , db_path: Path) -> None:
    create_DB(db_path)

    try:
        with sqlite3.connect(db_path) as connection:
            connection.execute(statement, parameters)
    except sqlite3.IntegrityError as e:
        raise e


def edit_DB():
    pass


def remove_from_DB():
    pass


# Get data from the database

def get_rfid(db_path: Path = DB_PATH) -> list[tuple[Any, ...]]:
    return get_database("rfid", db_path)


def get_scan_log(db_path: Path = DB_PATH) -> list[tuple[Any, ...]]:
    return get_database("scan_log", db_path)


def get_rooms(db_path: Path = DB_PATH) -> list[tuple[Any, ...]]:
    rooms = get_database("rooms", db_path)

    return [(room_no, room_name,
        json.loads(students) if students else [])
        for room_no, room_name, students in rooms
    ]


def get_database(table, db_path: Path) -> list[tuple[Any, ...]]:
    try:
        with sqlite3.connect(db_path) as connection:
                rows = connection.execute(f"SELECT * FROM {table}").fetchall()
    except sqlite3.OperationalError as e:
        raise e

    return rows

