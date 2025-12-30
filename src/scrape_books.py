import requests
from bs4 import BeautifulSoup
import pandas as pd

base_url = "https://books.toscrape.com/catalogue/page-{}.html"

all_books = []

for page in range(1, 4): #looping halaman
    print(f"Scraping Page {page}")

    url = base_url.format(page)
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books: #looping buku dalam halaman
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text
        rating = book.find("p", class_="star-rating")["class"][1]

        all_books.append({
            "title": title,
            "price": price,
            "rating": rating,
            "page": page
        })

df = pd.DataFrame(all_books)
df.to_csv("../data/books.csv", index=False)

print("Scrapping selesai. Data disimpan ke data/books.csv")