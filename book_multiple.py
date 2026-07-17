import os
import requests
import mysql.connector
from dotenv import load_dotenv

# ==========================
# Load Environment Variables
# ==========================
load_dotenv()

# ==========================
# Connect to MySQL
# ==========================
db = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

cursor = db.cursor()

# ==========================
# Read Book Names
# ==========================
with open("book_names.txt", "r", encoding="utf-8") as file:
    books = [line.strip() for line in file if line.strip()]

print(f"\n📚 Total Books Found: {len(books)}\n")

inserted = 0
skipped = 0

# ==========================
# Fetch Books
# ==========================
for i, book_name in enumerate(books, start=1):

    print(f"[{i}/{len(books)}] Fetching: {book_name}")

    try:
        url = f"https://openlibrary.org/search.json?title={book_name}"

        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        if data["numFound"] == 0:
            print("   ❌ Book not found\n")
            skipped += 1
            continue

        book = data["docs"][0]

        title = book.get("title", "Unknown")

        author = ", ".join(book.get("author_name", ["Unknown"]))

        publish_year = book.get("first_publish_year")

        edition_count = book.get("edition_count", 0)

        language = book.get("language", ["Unknown"])[0]


        # ==========================
        # Duplicate Check
        # ==========================
        cursor.execute(
            "SELECT COUNT(*) FROM books WHERE title=%s",
            (title,)
        )

        if cursor.fetchone()[0] > 0:
            print("   ⚠ Already exists\n")
            skipped += 1
            continue

        # ==========================
        # Insert Record
        # ==========================
        query = """
        INSERT INTO books
        (
            title,
            author,
            publish_year,
            edition_count,
            language
        )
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

        inserted += 1

        print("   ✅ Inserted\n")

    except Exception as e:
        print(f"   ❌ Error: {e}\n")
        skipped += 1

# ==========================
# Close Connection
# ==========================
cursor.close()
db.close()

# ==========================
# Summary
# ==========================
print("=" * 40)
print("🎉 PROCESS COMPLETED")
print("=" * 40)
print(f"✅ Inserted : {inserted}")
print(f"⚠ Skipped  : {skipped}")
print("=" * 40)

