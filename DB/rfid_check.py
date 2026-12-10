import sqlite3

con = sqlite3.connect("rfid.db")
cur = con.cursor()

valid_card = False

def query_db(check):
	global valid_card
	try:
		rows = cur.execute("SELECT rfid_num FROM rfid")
		db_rows = rows.fetchall()
	except sqlite3.OperationalError:
		print("Table not found")
		return

	for x in db_rows:
		if check == str(x[0]):
			valid_card = True

	print(valid_card)

rfid_card = input()
query_db(rfid_card)
