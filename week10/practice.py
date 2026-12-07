import requests
url = "https://books.toscrape.com/"
res = requests.get(url, timeout=10)
res.encoding = "utf-8"
print(res.status_code) 