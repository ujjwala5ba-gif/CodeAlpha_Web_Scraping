import requests
from bs4 import BeautifulSoup
import pandas as pd

base_url = "https://books.toscrape.com/catalogue/page-{}.html"

data = []

for page in range(1, 51):

    url = base_url.format(page)

    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:

        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text
        rating = book.p["class"][1]
        availability = book.find("p", class_="instock").text.strip()

        data.append({
            "Title": title,
            "Price": price,
            "Rating": rating,
            "Availability": availability
        })

df = pd.DataFrame(data)

df.to_csv("books_data.csv", index=False)

print("Total books scraped:", len(df))
print("Data saved successfully!")
print("Number of rows:", len(df))
print("Column names:", df.columns.tolist())
print("\nFirst 5 books:")
print(df.head())

print("\nRating counts:")
print(df["Rating"].value_counts())

print("\nAvailability:")
print(df["Availability"].value_counts())