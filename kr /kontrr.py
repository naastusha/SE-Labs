import requests
import re

headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "application/json"
}

url_list = "https://catalog.onliner.by/sdapi/catalog.api/search/dram?group=0&group_limit=0&limit=30"
products = requests.get(url_list, headers=headers).json().get('products', [])

best_price_for_gb = 999999
best_name = ""

for product in products:
    try:
        name = product['name']
        product_id = product['id']

        match = re.search(r'(\d+)[xхXХ](\d+)|(\d+)\s*(?:ГБ|GB|Gb)', name, re.IGNORECASE)
        if not match:
            continue

        if match.group(1):
            volume = int(match.group(1)) * int(match.group(2))
        else:
            volume = int(match.group(3))

        url_price = f"https://catalog.onliner.by/sdapi/catalog.api/products/{product_id}/offers"
        price_data = requests.get(url_price, headers=headers).json()

        if price_data and 'offers' in price_data:
            price = float(price_data['offers'][0]['price']['amount'])

            price_for_gb = price / volume
            if price_for_gb < best_price_for_gb:
                best_price_for_gb = price_for_gb
                best_name = f"{name} (Цена: {price} BYN, Объем: {volume} ГБ)"

    except Exception:
        continue

print("--- РЕЗУЛЬТАТ ---")
if best_name:
    print("Самая выгодная память:")
    print(best_name)
    print("Цена за 1 ГБ:", round(best_price_for_gb, 2), "BYN")
else:
    print("Не удалось найти цены.")