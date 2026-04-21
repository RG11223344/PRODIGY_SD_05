import requests
from bs4 import BeautifulSoup
import csv

url = "http://books.toscrape.com/"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

books = soup.find_all("article", class_="product_pod")

data = []

for book in books:
    name = book.h3.a["title"]
    price = book.find("p", class_="price_color").text
    
    rating_class = book.find("p", class_="star-rating")["class"]
    rating = rating_class[1]  # e.g., "Three", "Four"

    data.append([name, price, rating])

# Save to CSV
with open("products.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Name", "Price", "Rating"])
    writer.writerows(data)

print("Data saved to products.csv")
