import requests
import re
URL = "https://catalog.onliner.by/sdapi/catalog.api/search/dram?group=0&group_limit=0&limit=30"
data = requests.get(URL).json().get('products', [])

results = []

for p in data:
    price = float(p['offers']['price']['amount'])

    m = re.search(r'(\d+)[xхXХ](\d+)|(\d+)\s*(?:ГБ|GB)', p['name'], re.IGNORECASE)

    if m:
        vol = int(m.group(1)) * int(m.group(2)) if m.group(1) else int(m.group(3))
        results.append((price / vol, p['name'], price, vol))

if results:
    best = sorted(results)[0]
    print(f"Цена за 1 ГБ: {best[0]:.2f} BYN\nНазвание: {best[1]}\nОбщая цена: {best[2]} BYN\nОбъем: {best[3]} ГБ")