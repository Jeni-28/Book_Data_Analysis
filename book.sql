CREATE DATABASE IF NOT EXISTS book_db;
USE book_db;

SHOW DATABASES;

DROP TABLE IF EXISTS books;

CREATE TABLE books (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255),
    author VARCHAR(500),
    publish_year INT,
    edition_count INT,
    language VARCHAR(500)
);

SHOW TABLES;
DESCRIBE books; -- to view table structure

SELECT * FROM books;
DESCRIBE books;
SELECT COUNT(*) FROM books;
SELECT DATABASE();

ALTER TABLE books
ADD COLUMN publisher VARCHAR(255),
ADD COLUMN pages INT;
DELETE from books;

ALTER TABLE books
DROP COLUMN publisher,
DROP COLUMN pages;




