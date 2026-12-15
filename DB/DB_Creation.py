import json
import os
import sqlite3
from pathlib import Path
from typing import Any

from dotenv import load_dotenv

from Cards.PrivelegeLevel import PrivilegeLevel

load_dotenv()
DB_PATH = os.getenv("DB_PATH")


def create_database(db_path: Path = DB_PATH) -> None:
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
                rfid_pass_fail INTEGER NOT NULL CHECK (rfid_pass_fail IN (0, 1)),
                face TEXT,
                face_pass_fail INTEGER CHECK (face_pass_fail IN (0, 1))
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

def add_rfid(student_id: str, rfid_number: str, image_hash: str, privilege: PrivilegeLevel, db_path: Path = DB_PATH) \
        -> None:
    insert_database("INSERT INTO rfid "
                    "(student_id, "
                    "rfid_num, "
                    "image_hash, "
                    "priv_lvl) "
                    "VALUES (?, ?, ?, ?)",
                    (student_id, rfid_number, image_hash, privilege),
                    db_path)


def add_log(room_no: int, rfid: str, rfid_pass_fail: bool, face_hash: str, face_pass_fail: bool,
            db_path: Path = DB_PATH) -> None:

    insert_database("INSERT INTO scan_log "
                    "(room_no, "
                    "rfid, "
                    "rfid_pass_fail, "
                    "face, "
                    "face_pass_fail) "
                    "VALUES (?, ?, ?, ?, ?)",
                    (room_no, rfid, rfid_pass_fail, face_hash, face_pass_fail),
                    db_path)


def add_room(room_no: int, room_name: str, students: list[str], db_path: Path = DB_PATH) -> None:

    insert_database("INSERT INTO rooms (room_no, "
                    "room_name, "
                    "students) "
                    "VALUES (?, ?, ?)",
                    (room_no, room_name, json.dumps(students)),
                    db_path)


def insert_database(statement: str, parameters: tuple , db_path: Path) -> None:

    try:
        with sqlite3.connect(db_path) as connection:
            connection.execute(statement, parameters)
    except sqlite3.IntegrityError as e:
        raise e

# Edit data in the database

def edit_rfid(student_id: str, rfid_number: str = None, image_hash: str = None,
              privilege_level: PrivilegeLevel = None, db_path: Path = DB_PATH) -> None:
    edit_database(("UPDATE rfid SET "
                   "rfid_num = COALESCE(?, rfid_num), "
                   "image_hash = COALESCE(?, image_hash), "
                   "priv_lvl = COALESCE(?, priv_lvl) "
                   "WHERE student_id = ?"),
                  (rfid_number, image_hash, privilege_level, student_id),
                  db_path)



def edit_room(room_no: int, room_name: str = None, students: list[str] = None, db_path: Path = DB_PATH) -> None:
    edit_database(("UPDATE rooms SET "
                   "room_name = COALESCE(?, room_name), "
                   "students = COALESCE(?, students) "
                   "WHERE room_no = ?"),
                  (room_name, json.dumps(students) if students is not None else None, room_no),
                  db_path)


def edit_database(statement: str, parameters: tuple, db_path: Path = DB_PATH) -> None:
    with sqlite3.connect(db_path) as connection:
        connection.execute(statement, parameters)

# Remove data from the database

def remove_rfid(student_id: str, db_path: Path = DB_PATH) -> None:
    remove_from_database("rfid", "student_id", student_id, db_path)


def remove_log(scan_attempt: int, db_path: Path = DB_PATH) -> None:
    remove_from_database("scan_log", "scan_attempt", scan_attempt, db_path)


def remove_room(room_no: int, db_path: Path = DB_PATH) -> None:
    remove_from_database("rooms", "room_no", room_no, db_path)


def remove_from_database(table: str, column: str, target: str, db_path: Path = DB_PATH):
    with sqlite3.connect(db_path) as connection:
        connection.execute(f"DELETE FROM {table} WHERE {column} = ?", (target,))

# Get data from the database

def get_rfid(student_id: str = None, db_path: Path = DB_PATH) -> list[tuple[Any, ...]]:
    return get_database("rfid", "student_id", student_id, db_path)


def get_scan_log(db_path: Path = DB_PATH) -> list[tuple[Any, ...]]:
    return get_database("scan_log", "", None, db_path)


def get_rooms(room_no: int = None, db_path: Path = DB_PATH) -> list[tuple[Any, ...]]:
    rooms = get_database("rooms", "room_no", room_no, db_path)

    return [(room_no, room_name,
        json.loads(students) if students else [])
        for room_no, room_name, students in rooms
    ]


def get_database(table, condition_column: str, condition_parameter, db_path: Path = DB_PATH) -> list[tuple[Any, ...]]:
    query = f"SELECT * FROM {table}"
    parameters = ()
    if condition_parameter is not None:
        query += f" WHERE {condition_column} = ?"
        parameters = (condition_parameter, )
    with sqlite3.connect(db_path) as connection:
        rows = connection.execute(query, parameters).fetchall()

    return rows

