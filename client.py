import requests
from requests.exceptions import RequestException

class HTMLClient:
    """
    Responsible for fetching raw HTML from a given URL.
    Handles errors, retries, and returns HTML as text.
    """

    def __init__(self, retries: int = 3, timeout: int = 10):
        self.retries = retries
        self.timeout = timeout
        self.headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/123.0 Safari/537.36"
            )
        }

    def get_html(self, url: str) -> str:
        """
        Fetch HTML from a URL.
        Returns raw HTML text or raises an exception after retries.
        """

        for attempt in range(1, self.retries + 1):
            try:
                response = requests.get(url, headers=self.headers, timeout=self.timeout)

                if response.status_code != 200:
                    raise RequestException(
                        f"Non-200 status code: {response.status_code}"
                    )
                
                return response.text
            
            except RequestException as e:
                print(f"[Attempt {attempt}/{self.retries}] Error fetching {url}: {e}")

                if attempt == self.retries:
                    raise

        return ""