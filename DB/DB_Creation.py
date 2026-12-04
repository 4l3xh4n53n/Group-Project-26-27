import sqlite3

#connect to database/create it
con = sqlite3.connect("rfid.db")
cur = con.cursor()

def create_DB():
	try:
		#create table
		cur.execute("CREATE TABLE rfid(rfid_num TEXT PRIMARY KEY NOT NULL, image_hash TEXT, priv_lvl INTEGER)")
		con.commit()
		print("Database Created...")
	except sqlite3.OperationalError:
		print("Database Already Exists")


def insert_DB():
	loop_bool = True
	while loop_bool == True:
		#To be changed with RFID scan ONLY TO BE RUN WHEN UPDATING DB
		input_data = input("Scan RFID card: ").strip()
		if not input_data:
			print("not an RFID")
			return

		#input into DB
		try:
			cur.execute("INSERT INTO rfid (rfid_num) VALUES (?)", (input_data,))
			con.commit()
			print("Inserted RFID: ", input_data)
		except sqlite3.OperationalError:
			print("Table not found")
		except sqlite3.IntegrityError:
	       		print("RFID is already in the database")

		continuation = input("would you like to add another RFID Y/N")
		if continuation.lower() == "y":
			 loop_bool = True
		else:
			loop_bool = False


def view_DB():
	try:
		view = cur.execute("SELECT * FROM rfid")
		database_Rows = view.fetchall()
	except sqlite3.OperationalError:
		print("Table not found")
		return

	if not database_Rows:
		print("Database empty")
	for database_Rows in database_Rows:
		print(database_Rows)


#Options
DB_choice = input("Input C to create the database,\nInput I to insert into database,\nInput V to view the database:\n").lower()
if DB_choice == "c":
	print("Create database has been chosen (C)")
	create_DB()
elif DB_choice == "i":
	print("Insert into database has been chosen (I)")
	insert_DB()
elif DB_choice == "v":
	print("View database has been chosen (V)")
	view_DB()
else:
	print("Invalid Input")

con.close()
