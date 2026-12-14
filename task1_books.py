import requests
import sqlite3

def fetch_and_save_books():
    api_url = "https://openlibrary.org/search.json?q=python&limit=5&fields=title,author_name,first_publish_year"
    
    try:
        response = requests.get(api_url)
        book_list = response.json()["docs"]
    except Exception as err:
        print("Failed to get books:", err)
        return

    db_conn = sqlite3.connect("books.db")
    cursor = db_conn.cursor()

    cursor.execute("CREATE TABLE IF NOT EXISTS books_table (title TEXT, author TEXT, year INTEGER)")  # books_table is the db table, book (in the for loop) is one book from the api

    for book in book_list:
        title = book["title"]
        author = book.get("author_name", ["Unknown"])[0]
        pub_year = book.get("first_publish_year")
        cursor.execute("INSERT INTO books_table VALUES (?, ?, ?)", (title, author, pub_year))

    db_conn.commit()

    all_rows = cursor.execute("SELECT * FROM books_table")
    for row in all_rows:
        print(row)

    db_conn.close()

fetch_and_save_books()
