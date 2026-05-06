# Books to Scrape – Category Scraper

A simple, modular Python scraper that extracts book data from any category on
https://books.toscrape.com and saves it into a CSV file.

## Features

- Fetches HTML pages with retry logic
- Parses book cards (title, price, rating, availability, URL)
- Follows pagination automatically
- Writes results to CSV without duplicates
- Fully modular codebase:
  - `client.py` – HTTP client
  - `parser.py` – HTML parsing
  - `pagination.py` – next-page detection
  - `writer.py` – CSV writing
  - `runner.py` – category scraper
  - `main.py` – entry point

## Installation

```bash
git clone https://github.com/murspi/scraper.git
cd scraper
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

Edit `main.py` and set the category URL you want to scrape:

```python
start_url = "https://books.toscrape.com/catalogue/category/books/historical-fiction_4/index.html"
csv_path = "books.csv"
```

Then run:

```bash
python main.py
```

The scraper will:

- Fetch all pages in the category
- Extract book data
- Save everything to `books.csv`

## Output Format

The CSV contains:

- `title`
- `price`
- `rating`
- `availability`
- `url`

## Project Structure

```
client.py
parser.py
pagination.py
writer.py
runner.py
main.py
requirements.txt
.gitignore
README.md
```