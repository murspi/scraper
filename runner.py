from client import HTMLClient
from parser import parse_book_list
from pagination import get_next_page_url
from writer import write_books

def scrape_category(start_url: str, csv_path: str) -> None:
    # Scrape all pages of a category and write results to CSV.

    client = HTMLClient()
    current_url = start_url

    while current_url:
        print(f"Scraping: {current_url}")

        # Fetch HTML
        html = client.get_html(current_url)

        # Parse books
        books = parse_book_list(html, base_url=current_url)

        # Write to CSV
        added = write_books(csv_path, books)
        print(f"Added {added} new books")

        # Move to next page
        current_url = get_next_page_url(html, current_url)

    print("Scraping complete.")