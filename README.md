# 📚 Book Data Analysis using Open Library API

A Python-based data analysis project that collects book information from the **Open Library REST API**, stores it in a **MySQL database**, exports the data to **CSV**, and generates meaningful visualizations using **Matplotlib**.

---

## 📖 Project Overview

This project demonstrates an end-to-end data analysis workflow by collecting real-world book data from a public API and transforming it into meaningful insights.

The workflow includes:

- 📥 Collecting book data from the Open Library REST API
- 🗄️ Storing records in a MySQL database
- 🔍 Querying data using SQL
- 📊 Analyzing data using Pandas
- 📁 Exporting cleaned data to CSV
- 📈 Visualizing insights using Matplotlib

The dataset contains information for **100+ books** across various genres, including self-help, fantasy, science fiction, finance, programming, and classic literature.

---

## 🚀 Features

- Fetch details of a single book
- Fetch details for multiple books automatically
- Store data in MySQL
- Prevent duplicate records
- Export data to CSV
- Perform data analysis using Pandas
- Generate insightful visualizations using Matplotlib

---

## 🛠️ Technologies Used

- Python
- MySQL
- Open Library REST API
- Pandas
- Matplotlib
- Requests
- python-dotenv
- VS Code
- Git & GitHub

---

## 📂 Project Structure

```
book-data-analysis/
│
├── book.sql
├── book_single.py
├── book_multiple.py
├── book_analysis.py
├── book_names.txt
├── requirements.txt
├── .gitignore
├── .env
├── README.md
│
├── outputs/
│   ├── books_data.csv
│   ├── edition_chart.png
│   ├── publish_year_chart.png
│   ├── authors_chart.png
│   ├── top_languages_chart.png
│   └── language_chart.png
│
└── screenshots/
    ├── edition_chart.png
    ├── publish_year_chart.png
    ├── authors_chart.png
    ├── top_languages_chart.png
    └── language_chart.png
```

---

## 📊 Visualizations

The project generates the following charts:

- 📚 Top 10 Books by Edition Count
- 📅 Books Published by Year
- ✍️ Top 10 Authors
- 🌍 Top 10 Languages
- 🥧 Language Distribution

---

# 📸 Project Outputs

## 📚 Top 10 Books by Edition Count

![Edition Chart](screenshots/top_10_books.png)

---

## 📅 Books Published by Year

![Publish Year Chart](screenshots/publish_year.png)

---

## ✍️ Top 10 Authors

![Authors Chart](screenshots/top_10_authors.png)

---

## 🌍 Top 10 Languages

![Languages Chart](screenshots/top_10_languages.png)

---

## 🥧 Language Distribution

![Language Distribution](screenshots/language_distribution.png)

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/Jeni-28/Book_Data_Analysis.git
```

Move into the project folder

```bash
cd Book_Data_Analysis
```

Install the required packages

```bash
pip install -r requirements.txt
```

Create a `.env` file

```text
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=book_db
```

Create the MySQL database

```bash
mysql -u root -p < book.sql
```

---

## ▶️ Running the Project

### Fetch a Single Book

```bash
python book_single.py
```

### Fetch Multiple Books

```bash
python book_multiple.py
```

### Perform Data Analysis

```bash
python book_analysis.py
```

---

## 📈 Sample Insights

- Collected and analyzed information for over **100 books**.
- English is the most frequently occurring language.
- Some authors appear multiple times because multiple books by the same author were included.
- Edition count provides insight into widely published books.
- Publication year analysis shows the distribution of books across different years.

---

## 💡 Skills Demonstrated

- REST API Integration
- Data Collection
- JSON Parsing
- SQL Database Management
- Data Cleaning
- Data Analysis
- Data Visualization
- CSV Export
- Python Programming
- Git & GitHub

---

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Working with REST APIs
- Collecting real-world data
- Storing data in relational databases
- SQL querying
- Data cleaning using Pandas
- Creating visualizations with Matplotlib
- Managing environment variables using python-dotenv
- Organizing Python projects
- Version control using Git & GitHub

---

## 👩‍💻 Author

**Jeni Melchius**

🎓 MCA Graduate (2025)

📊 Aspiring Data Analyst

🔗 GitHub: https://github.com/Jeni-28

💼 LinkedIn: https://www.linkedin.com/in/jenihelan-m/

---

## 📄 License

This project is created for learning, portfolio, and educational purposes.