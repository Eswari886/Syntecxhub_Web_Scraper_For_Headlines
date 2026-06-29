import requests
from bs4 import BeautifulSoup
import pandas as pd
import json
import time

url = "https://news.ycombinator.com/"

try:
    headers = {
        "User-Agent": "Mozilla/5.0"
    }
    response = requests.get(url, headers=headers)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    headlines = []

    for item in soup.select(".titleline a"):
        title = item.get_text()
        link = item.get("href")

        headlines.append({
            "Title": title,
            "URL": link
        })

    # Save CSV
    df = pd.DataFrame(headlines)
    df.to_csv("headlines.csv", index=False)

    # Save JSON
    with open("headlines.json", "w") as file:
        json.dump(headlines, file, indent=4)

    print("Top Headlines:\n")

    for news in headlines:
        print(news["Title"])
        print(news["URL"])
        print()

    print("Data saved successfully.")

    time.sleep(2)

except Exception as e:
    print("Error:", e)