import csv
import sqlite3

def import_users_from_csv():
    db_conn = sqlite3.connect("users.db")
    cursor = db_conn.cursor()

    cursor.execute("CREATE TABLE IF NOT EXISTS users (name TEXT, email TEXT)")

    try:
        csv_file = open("users.csv", "r")
        csv_reader = csv.reader(csv_file)

        # note: the header row (name,email) also gets saved as a row in the table
        for row in csv_reader:
            user_name = row[0]
            user_email = row[1]
            cursor.execute("INSERT INTO users (name, email) VALUES (?, ?)", (user_name, user_email))

        db_conn.commit()
        csv_file.close()
        print("Done")
    except FileNotFoundError:
        print("Could not find users.csv")

    db_conn.close()

import_users_from_csv()
