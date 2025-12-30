“Web scraping with pagination and structured HTML using BeautifulSoup and pandas”

# Web Scraping Pagination - Books to Scrape

## Project Overview
This project demonstrates a web scraping implementation with pagination using Python. The scraper extracts book information from the *Books to Scrape* website across multiple pages and stores the data in a structured CSV format.

---

## Objectives
- Perform web scraping on a website with pagination
- extract structured data from multiple pages
- Store scrapped data in a CSV file

---

## Tech Stack
- **Python**
- **requests** – HTTP requests to fetch web pages
- **BeautifulSoup (bs4)** – HTML parsing and data extraction
- **pandas** – Data processing and CSV export

---
## Project Structure
web-scrapping-pagination/
│
├── data/
│ └── books.csv # Scraped data output
│
├── src/
│ └── scrape_books.py # Main scraping script
│
├── requirements.txt # Project dependencies
└── README.md # Project documentation


---

## Data Collected
For each book, the following attributes are extracted:
- **title** – Book title
- **price** – Book price
- **rating** – Star rating
- **page** – Page number where the book was found

---

## How It Works
1. The script loops through multiple pages using a pagination-based URL pattern.
2. Each page is requested using the `requests` library.
3. HTML content is parsed with `BeautifulSoup`.
4. Book data is extracted from HTML elements.
5. All extracted data is stored in a list of dictionaries.
6. The data is converted into a pandas DataFrame.
7. The final result is exported as a CSV file.

---

## How to Run the Project

### 1. Install dependencies
```bash
pip install -r requirements.txt

2. Run the scraper
python src/scrape_books.py

3. Output

The scraped data will be saved to:

data/books.csv

Notes

This project uses a public practice website intended for web scraping exercises.

Scraping is limited to a small number of pages for demonstration purposes.

Author

Fathima Umar