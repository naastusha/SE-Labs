import requests

url = "https://catalog.onliner.by/sdapi/catalog.api/search/dram?group=0&group_limit=0&limit=30"
headers = {"User-Agent": "Mozilla/5.0"}
response = requests.get(url, headers=headers)
products = response.json().get('products', [])

if products:
    print("ВОТ ЧТО ПРИСЛАЛ СЕРВЕР ДЛЯ ПЕРВОГО ТОВАРА:")
    print(products[0])
else:
    print("Товаров вообще нет.")