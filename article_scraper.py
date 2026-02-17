import requests
from bs4 import BeautifulSoup
from article import Article

class ArticleScraper:
    """
    Service class to scrape the full text of an article from its URL. This is a simple implementation and can be enhanced with more robust parsing logic.
    """
    @staticmethod
    def scrape(article: Article) -> str:
        """Fetches the URL and extracts the clean text."""
        try:
            response = requests.get(article.link, timeout=10)
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Simple logic: grab all paragraph text
            paragraphs = soup.find_all('p')
            clean_text = " ".join([p.get_text() for p in paragraphs])
            article.content = clean_text

        except Exception as e:
            return f"Error scraping: {e}"