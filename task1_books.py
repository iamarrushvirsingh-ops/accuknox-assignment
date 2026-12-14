import requests
import sqlite3

def fetch_and_save_books():
    api_url = "https://api.example.com/books"
    
    try:
        response = requests.get(api_url)
        book_list = response.json()
    except Exception as err:
        print("Failed to get books:", err)
        return

    db_conn = sqlite3.connect("books.db")
    cursor = db_conn.cursor()

    cursor.execute("CREATE TABLE books (title text, author text, year int)")

    for book in book_list:
        title = book["title"]
        author = book["author"]
        pub_year = book["publication_year"]
        cursor.execute(f"INSERT INTO books VALUES ('{title}', '{author}', {pub_year})")

    all_rows = cursor.execute("SELECT * FROM books")
    for row in all_rows:
        print(row)

    db_conn.close()

fetch_and_save_books()
