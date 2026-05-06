from runner import scrape_category

def main():
    # Starting URL for the category you want to scrape.
    start_url = "https://books.toscrape.com/catalogue/category/books/historical-fiction_4/index.html"

    # Output CSV file
    csv_path = "books.csv"

    print("Starting scraper...")
    scrape_category(start_url, csv_path)
    print("All done! Data saved to ", csv_path)

if __name__ == "__main__":
    main()