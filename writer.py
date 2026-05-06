import csv
import os

def ensure_csv_exists(filepath: str, fieldnames: list[str]) -> None:
    # Create the CSV file with headers if it doesn't exist.

    if not os.path.exists(filepath):
        with open(filepath, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()

def load_existing_urls(filepath: str) -> set[str]:
    # Load URLs already written to the CSV to avoid duplicates.
    if not os.path.exists(filepath):
        return set()
    
    urls = set()
    with open(filepath, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            urls.add(row["url"])

    return urls

def write_books(filepath: str, books: list[dict]) -> int:
    """
    Append new books to the CSV, skipping duplicates.
    Returns the number of new rows written.
    """

    fieldnames = ["title", "price", "rating", "availability", "url"]

    ensure_csv_exists(filepath, fieldnames)
    existing_urls = load_existing_urls(filepath)

    new_count = 0

    with open(filepath, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)

        for book in books:
            if book["url"] in existing_urls:
                continue

            writer.writerow(book)
            existing_urls.add(book["url"])
            new_count += 1

    return new_count