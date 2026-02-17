import requests
from dotenv import load_dotenv
import os

class NewsMesh:
    def __init__(self):
        load_dotenv()
        self.api_key = os.getenv("API_KEY")
        self.base_url = os.getenv("BASE_URL")

    def get_news_trending(self, limit=10):
        params = {
            "apiKey": self.api_key,
            "limit": limit
        }

        response = requests.get(self.base_url + "/trending", params=params)


        if response.status_code == 200:
            return response.json().get("data", [])
            # raw_data = response.json().get("data", [])
            # articles = [Article(**item) for item in raw_data]
            
            # for article in articles:
            #     ArticleScraper.scrape(article)

            # return articles        
        else:
            print(f"Error fetching trending news: {response.status_code}")
            return []
        
    def get_news_latest(self, category=["general"], country="us", sourceCountry="us", limit=10):
        if isinstance(category, list):
            category = ",".join(category)
        
        params = {
            "apiKey": self.api_key,
            "category": category,
            "country": country,
            "sourceCountry": sourceCountry,
            "limit": limit,
        }

        if "general" in category:
            params.pop("category")
        
        response = requests.get(self.base_url + "/latest", params=params)

        if response.status_code == 200:
            return response.json().get("data", [])
            # raw_data = response.json().get("data", [])
            # articles = [Article(**item) for item in raw_data]
            
            # for article in articles:
            #     ArticleScraper.scrape(article)

            # return articles
        else:
            print(f"Error fetching news: {response.status_code}")
            return []
        

def test_newsmesh():
    newsmesh = NewsMesh()
    trending_news = newsmesh.get_news_trending(limit=1)
    print("Trending News:")
    for news in trending_news:
        print(f"{news['title']} - {news['source']}")

    # latest_news = newsmesh.get_news_latest(category=["technology"], limit=5)
    # print("\nLatest Technology News:")
    # for article in latest_news:
    #     print(f"- {article['title']}")

if __name__ == "__main__":
    test_newsmesh()