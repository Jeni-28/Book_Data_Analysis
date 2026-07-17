import os
import pandas as pd
import mysql.connector
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
from dotenv import load_dotenv

# Load Environment Variables

load_dotenv()

# Connect to MySQL

db = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)


# Read Data

query = """
SELECT
    title,
    author,
    publish_year,
    edition_count,
    language
FROM books
"""

df = pd.read_sql(query, db)
db.close()

print(df.head())


# Convert Language Codes


language_map = {
    "eng": "English",
    "fre": "French",
    "ger": "German",
    "spa": "Spanish",
    "por": "Portuguese",
    "ita": "Italian",
    "tur": "Turkish",
    "ind": "Indonesian",
    "jpn": "Japanese",
    "chi": "Chinese",
    "rus": "Russian",
    "kor": "Korean",
    "pol": "Polish",
    "cze": "Czech",
    "dut": "Dutch",
    "ara": "Arabic",
    "hin": "Hindi",
    "ben": "Bengali",
    "tam": "Tamil",
    "tel": "Telugu",
    "mal": "Malayalam",
    "mar": "Marathi",
    "urd": "Urdu",
    "swe": "Swedish",
    "dan": "Danish",
    "nor": "Norwegian",
    "fin": "Finnish",
    "gre": "Greek",
    "lat": "Latin",
    "heb": "Hebrew",
    "ukr": "Ukrainian",
    "ron": "Romanian",
    "hun": "Hungarian",
    "tha": "Thai",
    "vie": "Vietnamese",
    "mul": "Multiple Languages",
    "und": "Unknown"
}

df["language"] = df["language"].replace(language_map)


# Create Output Folder


os.makedirs("outputs", exist_ok=True)


# Export CSV


df.to_csv("outputs/books_data.csv", index=False)

print("✅ CSV Saved")

# Chart 1 - Top 10 Books by Edition Count


top_books = (
    df.nlargest(10, "edition_count")
      .sort_values("edition_count")
)

plt.figure(figsize=(12,6))

plt.barh(
    top_books["title"],
    top_books["edition_count"]
)

plt.title("Top 10 Books by Edition Count")
plt.xlabel("Edition Count")
plt.ylabel("Book Title")

plt.tight_layout()

plt.savefig("outputs/edition_chart.png")
plt.show()
plt.close()


# Chart 2 - Books Published by Year


year_df = (
    df.groupby("publish_year")
      .size()
      .reset_index(name="books")
      .sort_values("publish_year")
)

plt.figure(figsize=(12,6))

plt.plot(
    year_df["publish_year"],
    year_df["books"],
    marker="o"
)

plt.title("Books Published by Year")
plt.xlabel("Publish Year")
plt.ylabel("Number of Books")

plt.grid(True)

# Show only whole numbers on Y-axis
plt.gca().yaxis.set_major_locator(MaxNLocator(integer=True))

plt.tight_layout()

plt.savefig("outputs/publish_year_chart.png")
plt.show()
plt.close()


# Chart 3 - Top 10 Languages


top_languages = (
    df["language"]
      .value_counts()
      .head(10)
      .sort_values()
)

plt.figure(figsize=(10,6))

plt.barh(
    top_languages.index,
    top_languages.values
)

plt.title("Top 10 Languages")
plt.xlabel("Number of Books")
plt.ylabel("Language")

plt.tight_layout()

plt.savefig("outputs/top_languages_chart.png")
plt.show()
plt.close()


# Chart 4 - Top 10 Authors


top_authors = (
    df["author"]
      .value_counts()
      .head(10)
      .sort_values()
)

plt.figure(figsize=(12,6))

plt.barh(
    top_authors.index,
    top_authors.values
)

plt.title("Top 10 Authors")
plt.xlabel("Number of Books")
plt.ylabel("Author")

plt.tight_layout()

plt.savefig("outputs/authors_chart.png")
plt.show()
plt.close()


# Chart 5 - Language Distribution


# Remove Unknown and Multiple Languages
language_distribution = (
    df[
        (df["language"] != "Unknown") &
        (df["language"] != "Multiple Languages")
    ]["language"]
    .value_counts()
    .head(10)
)

plt.figure(figsize=(10,10))

plt.pie(
    language_distribution,
    labels=language_distribution.index,
    autopct="%1.1f%%",
    startangle=90,
    labeldistance=1.15
)

plt.title("Language Distribution")

plt.tight_layout()

plt.savefig("outputs/language_chart.png")
plt.show()
plt.close()

print("\n Aalysis Completed Successfully!")