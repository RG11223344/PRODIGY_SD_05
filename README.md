
# 📚 Book Scraper (Python)

A simple Python web scraping script that extracts book data (title, price, and rating) from [Books to Scrape](http://books.toscrape.com/) and saves it into a CSV file.

---

## 🚀 Features

* Scrapes book information from the homepage:

  * 📖 Title
  * 💰 Price
  * ⭐ Rating
* Stores extracted data in a structured CSV file
* Beginner-friendly and easy to modify

---

## 🛠️ Technologies Used

* Python 3
* `requests` – for sending HTTP requests
* `BeautifulSoup` (bs4) – for parsing HTML
* `csv` – for saving data

---

## 📦 Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/book-scraper.git
cd book-scraper
```

2. Install required dependencies:

```bash
pip install requests beautifulsoup4
```

---

## ▶️ Usage

Run the script using:

```bash
python scraper.py
```

After execution, a file named `products.csv` will be created in the project directory.

---

## 📄 Output Example

| Name                 | Price  | Rating |
| -------------------- | ------ | ------ |
| A Light in the Attic | £51.77 | Three  |
| Tipping the Velvet   | £53.74 | One    |

---

## 🧠 How It Works

1. Sends a GET request to the website.
2. Parses HTML using BeautifulSoup.
3. Extracts:

   * Book title from `<a>` tag
   * Price from `<p class="price_color">`
   * Rating from class name (e.g., `star-rating Three`)
4. Saves the extracted data into a CSV file.

---

## ⚠️ Disclaimer

This project is for educational purposes only. Always check a website’s `robots.txt` and terms of service before scraping.

---

## 📌 Future Improvements

* Scrape multiple pages (pagination support)
* Export data to JSON or database
* Add error handling and logging
* Convert rating text (e.g., "Three") to numeric values

---

## 🤝 Contributing

Pull requests are welcome! Feel free to fork the repo and improve the script.

---

## 📜 License

This project is licensed under the MIT License.

---
