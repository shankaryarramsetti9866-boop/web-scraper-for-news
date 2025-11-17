import requests
print("Requests working!")
from bs4 import BeautifulSoup
def scrape_headlines(url):
    response = requests.get(url)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    headlines = []
    for tag in soup.find_all(["h2", "title"]):
        text = tag.get_text(strip=True)
        if text:
            headlines.append(text)
    return headlines
def save_to_txt(headlines, filename="headlines.txt"):
    with open(filename, "w", encoding="utf-8") as f:
        for h in headlines:
            f.write(h + "\n")
if __name__ == "__main__":
    url = "https://www.tv9.com/"  
    headline = scrape_headlines(url)
    print(headline)
    save_to_txt(headline)
    print("Headlines saved to headlines.txt")