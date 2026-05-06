from bs4 import BeautifulSoup
from urllib.parse import urljoin

def parse_book_list(html: str, base_url: str) -> list[dict]:
    soup = BeautifulSoup(html, "html.parser")
    book_cards = soup.find_all("article", class_="product_pod")

    books = []
    for card in book_cards:
        book = parse_book_card(card, base_url)
        books.append(book)

    return books


def parse_book_card(card, base_url: str) -> dict:
    # Title (BooksToScrape sometimes uses title="", sometimes text)
    title = card.h3.a.get("title") or card.h3.a.text.strip()

    # Product page URL
    relative_url = card.h3.a["href"]
    product_url = urljoin(base_url, relative_url)

    # Price
    price_tag = card.find("p", class_="price_color")
    price = price_tag.text.strip() if price_tag else "Unknown"

    # Rating
    rating_tag = card.find("p", class_="star-rating")
    rating = rating_tag["class"][1] if rating_tag else "Unknown"

    # Availability (THIS is where your crash was)
    availability_tag = card.find("p", class_="instock_availability")
    availability = (
        availability_tag.text.strip().replace("\n", "")
        if availability_tag else "Unknown"
    )

    return {
        "title": title,
        "price": price,
        "rating": rating,
        "availability": availability,
        "url": product_url,
    }
