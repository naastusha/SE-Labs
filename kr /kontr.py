import requests
import re

URL = "https://catalog.onliner.by/sdapi/catalog.api/search/dram?group=0&group_limit=0&limit=30&mfr%5B0%5D=kingston"
response = requests.get(URL)
data = response.json()
products = data.get("products", [])

best = None
for p in products:
    name = p.get("name", "")
    price_str = p.get("prices", {}).get("min")

    if not price_str:
        continue

    price = float(price_str)

    match = re.search(r'(\d+)\s*[Гг][Бб]', name)
    if not match:
        continue

    volume = int(match.group(1))
    price_per_gb = price / volume

    if best is None or price_per_gb < best["per_gb"]:
        best = {
            "name": name,
            "price": price,
            "volume": volume,
            "per_gb": price_per_gb,
        }
if best:
    print("Самая выгодная оперативка (по цене за ГБ):")
    print(f"Название: {best['name']}")
    print(f"Цена: {best['price']} BYN")
    print(f"Объём: {best['volume']} ГБ")
    print(f"Цена за 1 ГБ: {round(best['per_gb'], 2)} BYN")
else:
    print("Не удалось найти подходящие товары.")