import requests
from bs4 import BeautifulSoup

def main():
    url = "https://books.toscrape.com/"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        response.encoding = "utf-8"
    except requests.RequestException as e:
        print(f"網頁請求失敗：{e}")
        return

    soup = BeautifulSoup(response.text, "html.parser")
    articles = soup.select("article.product_pod")

    books = []
    for article in articles:
        title = article.select_one("h3 a")["title"]
        price_text = article.select_one("p.price_color").get_text(strip=True)
        price = float(price_text.replace("£", "").strip())
        books.append({"title": title, "price": price})

    if not books:
        print("未擷取到任何書籍資料")
        return

    total_books = len(books)
    avg_price = round(sum(book["price"] for book in books) / total_books, 2)
    max_book = max(books, key=lambda x: x["price"])
    min_book = min(books, key=lambda x: x["price"])

    print("===== 書籍統計 =====")
    print(f"書籍總數：{total_books} 本")
    print(f"平均價格：£{avg_price:.2f}")
    print()
    print("價格最高的書籍：")
    print(f"{max_book['title']}：£{max_book['price']:.2f}")
    print()
    print("價格最低的書籍：")
    print(f"{min_book['title']}：£{min_book['price']:.2f}")


if __name__ == "__main__":
    main()
