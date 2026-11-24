import requests
import re

URL = "https://catalog.onliner.by/sdapi/catalog.api/search/dram?group=0&group_limit=0&page=2&limit=30&dramkit%5B0%5D=ddr4dimm"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "application/json",
}

best_deal = None
min_price_gb = float('inf')
total_pages = 1
current_page = 1

print("Начало парсинга Onliner...")

while current_page <= total_pages:
    if "page=" in URL:
        url = re.sub(r'page=\d+', f'page={current_page}', URL)
    else:
        url = f"{URL}&page={current_page}"

    try:
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()
        data = response.json()
    except Exception as e:
        print(f"Ошибка на странице {current_page}: {e}")
        break

    if current_page == 1:
        page_info = data.get("page", {})
        total_pages = page_info.get("last", 1)
        print(f"Всего страниц: {total_pages}")

    products = data.get("products", [])

    if not products:
        break

    for item in products:
        name = item.get("full_name", "")
        if not name:
            continue

        price = None

        prices_dict = item.get("prices")
        if isinstance(prices_dict, dict):
            price_min_dict = prices_dict.get("price_min")
            if isinstance(price_min_dict, dict):
                price = price_min_dict.get("amount")

        if not price:
            price = item.get("price")

        if not price:
            sale_dict = item.get("sale")
            if isinstance(sale_dict, dict):
                price = sale_dict.get("price")

        if not price:
            continue

        vol_match = re.search(r"(\d+)\s*(?:ГБ|GB)", name, re.I)
        if not vol_match:
            continue

        volume = int(vol_match.group(1))
        if volume == 0:
            continue

        price_gb = float(price) / volume

        if price_gb < min_price_gb:
            min_price_gb = price_gb
            best_deal = {
                "name": name,
                "price": float(price),
                "volume": volume,
                "per_gb": price_gb
            }

    current_page += 1

if best_deal:
    print("Самая дешевая память за 1гб:")
    print(f"Название товара: {best_deal['name']}")
    print(f"Объём памяти: {best_deal['volume']} ГБ")
    print(f"Цена: {best_deal['price']:.2f} BYN")
    print(f"Цена за 1 ГБ: {best_deal['per_gb']:.2f} BYN")
else:
    print("\nНет нужных товаров")
