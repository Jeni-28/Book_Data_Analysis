import os
import requests
import mysql.connector
from dotenv import load_dotenv

# ===============================
# Load Environment Variables
# ===============================
load_dotenv()

# ===============================
# Connect to MySQL
# ===============================
db = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

cursor = db.cursor()

# ===============================
# Book Name
# ===============================
book_name = "Atomic Habits"

# ===============================
# API Request
# ===============================
url = f"https://openlibrary.org/search.json?title={book_name}"

response = requests.get(url)

data = response.json()

# ===============================
# Check Book Exists
# ===============================
if data["numFound"] == 0:
    print("❌ Book not found.")
    db.close()
    exit()

book = data["docs"][0]

# ===============================
# Extract Details
# ===============================
title = book.get("title", "Unknown")

author = ", ".join(book.get("author_name", ["Unknown"]))

publish_year = book.get("first_publish_year")

edition_count = book.get("edition_count", 0)

language = ", ".join(book.get("language", ["Unknown"]))


# ===============================
# Insert into Database
# ===============================
query = """
INSERT INTO books
(title, author, publish_year,
edition_count, language)

VALUES (%s,%s,%s,%s,%s)
"""

values = (
    title,
    author,
    publish_year,
    edition_count,
    language
)

cursor.execute(query, values)

db.commit()

print("✅ Book inserted successfully!\n")

print("Title :", title)
print("Author :", author)
print("Publish Year :", publish_year)
print("Edition Count :", edition_count)
print("Language :", language)

cursor.close()
db.close()