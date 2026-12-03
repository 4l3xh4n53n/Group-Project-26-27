import sqlite3

#connect to database/create it
con = sqlite3.connect("rfid.db")
cur = con.cursor()

def create_DB():
	try:
		#create table
		cur.execute("CREATE TABLE rfid(rfid_num, image_hash, priv_lvl)")	
		print("Database Created...")
	except:
		print("Database Already Exists")


def insert_DB():
	#To be changed with RFID scan ONLY TO BE RUN WHEN UPDATING DB
	input_data = "1233123"

	#input into DB
	cur.execute("INSERT INTO rfid (rfid_num) VALUES (?)", (input_data,))
	con.commit()


def view_DB():
	view = cur.execute("SELECT * FROM rfid")
	view.fetchone()
	

#Options 
DB_choice = input("Input C to create the database,\nInput I to insert into database,\nInput V to view the database:\n")
if DB_choice == "c":
	print("Create database has been chosen (C)")
	create_DB()
elif DB_choice == "i":
	print("Insert into database has been chosen (I)")
	insert_DB()
elif DB_choice == "v":
	print("View database has been chosen (V)")
	view_DB
else:
	print("Invalid Input")
