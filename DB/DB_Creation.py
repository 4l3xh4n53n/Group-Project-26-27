import hashlib
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("rfid.db")


def hash_rfid(value: str) -> str:
   #Return a stable digest so the raw card number is never stored.
    return hashlib.sha256(value.strip().encode("utf-8")).hexdigest()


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
    print("Database ready.")


def insert_DB(db_path: Path = DB_PATH) -> None:
    create_DB(db_path)
    while True:
        card_number = input("Scan RFID card: ").strip()
        if not card_number.isdigit():
            print("RFID must contain digits only.")
            continue

        privilege_text = input("Input privilege level of user: ").strip()
        try:
            privilege = int(privilege_text)
            if privilege < 0:
                raise ValueError
        except ValueError:
            print("Privilege level must be a non-negative whole number.")
            continue

        try:
            with sqlite3.connect(db_path) as connection:
                connection.execute(
                    "INSERT INTO rfid (rfid_num, priv_lvl) VALUES (?, ?)",
                    (hash_rfid(card_number), privilege),
                )
            print("RFID added.")
        except sqlite3.IntegrityError:
            print("RFID is already in the database.")

        if input("Would you like to add another RFID? (Y/N): ").strip().lower() != "y":
            break


def view_DB(db_path: Path = DB_PATH) -> None:
    rows = ""
    view_choice = input("Would you like to view rfids (R) or logs (L): ").strip().lower()

    try:
        if view_choice == "r":
    	    with sqlite3.connect(db_path) as connection:
                rows = connection.execute(
                    "SELECT rfid_num, image_hash, priv_lvl FROM rfid"
                ).fetchall()
        elif view_choice == "l":
	        with sqlite3.connect(db_path) as connection:
	            rows = connection.execute(
                    "SELECT rfid, rfid_passFail, face, face_passFail FROM scan_log"
                ).fetchall()
        else:
 	        print("Incorrect choice")

    except sqlite3.OperationalError as error:
        if "no such table" in str(error).lower():
            print("Table not found. Create the database first.")
            return
        raise

    if not rows:
        print("Database empty")
        return

    for row in rows:
        print(row)


def main() -> None:
    choice = input(
        "Input C to create the database,\n"
        "Input I to insert into database,\n"
        "Input V to view the database:\n"
    ).strip().lower()

    actions = {"c": create_DB, "i": insert_DB, "v": view_DB}
    action = actions.get(choice)
    if action is None:
        print("Invalid input")
        return
    action()


if __name__ == "__main__":
    main()
