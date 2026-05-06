from bs4 import BeautifulSoup
from urllib.parse import urljoin

def get_next_page_url(html: str, current_url: str) -> str | None:
    """
    Given the HTML of a category page, return the absolute URL
    of the next page if it exists, otherwise return None.
    """

    soup = BeautifulSoup(html, "html.parser")

    next_li = soup.find("li", class_="next")
    if not next_li:
        return None
        
    a_tag = next_li.find("a")
    if not a_tag:
        return None
    
    relative_link = str(a_tag.get("href"))
    next_page_url = urljoin(current_url, relative_link)

    return next_page_url