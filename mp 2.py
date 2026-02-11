import requests
import pandas as pd
from bs4 import BeautifulSoup

def run_scraper():
    print("Starting IMDb Scraper (No Selenium)...")

    url = "https://www.imdb.com/chart/top/"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print("Failed to fetch page")
        return

    soup = BeautifulSoup(response.text, "html.parser")

    movies_data = []

    movie_items = soup.select("li.ipc-metadata-list-summary-item")
    print(f"Found {len(movie_items)} movies")

    for item in movie_items:
        try:
            title = item.select_one("h3.ipc-title__text").get_text(strip=True)
            year = item.select("span.cli-title-metadata-item")[0].get_text(strip=True)
            rating = item.select_one("span.ipc-rating-star--rating").get_text(strip=True)

            movies_data.append({
                "Title": title,
                "Year": year,
                "Rating": rating
            })
        except:
            continue

    df = pd.DataFrame(movies_data)
    df.to_csv("imdb_top_250_results.csv", index=False)

    print("✅ Data saved to imdb_top_250_results.csv")

if __name__ == "__main__":
    run_scraper()
