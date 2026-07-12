from flask import Flask, render_template
import sqlite3
import requests

app = Flask(__name__)

DATABASE = "database.db"


# Create database
def init_db():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS quotes(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        quote TEXT,
        author TEXT
    )
    """)

    conn.commit()
    conn.close()


@app.route("/")
def home():

    # Fetch random quote
    url = "https://dummyjson.com/quotes/random"

    response = requests.get(url)

    data = response.json()

    quote = data["quote"]
    author = data["author"]

    # Save to database
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO quotes(quote,author) VALUES(?,?)",
        (quote, author)
    )

    conn.commit()

    # Get history
    cursor.execute("SELECT quote,author FROM quotes ORDER BY id DESC LIMIT 10")

    history = cursor.fetchall()

    conn.close()

    return render_template(
        "index.html",
        quote=quote,
        author=author,
        history=history
    )


if __name__ == "__main__":
    init_db()
    app.run(debug=True)