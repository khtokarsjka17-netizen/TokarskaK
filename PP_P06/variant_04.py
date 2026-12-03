def build_price_table(site: dict) -> str:
    items = site["items"]

    if not items:
        raise ValueError("Немає позицій")

    for item in items:
        if item["price"] < 0:
            raise ValueError(f"Некоректна ціна: {item['name']}")

    def price_text(value):
        if float(value).is_integer():
            return str(int(value))
        return f"{value:.2f}".replace(".", ",")

    avg = round(sum(item["price"] for item in items) / len(items), 2)

    html = f'''<table class="price-table">
<caption>Ціни: {site["title"]}</caption>
<thead>
<tr>
<th>Назва</th>
<th>Примітка</th>
<th>Ціна, грн</th>
</tr>
</thead>
<tbody>
'''

    for item in items:
        html += f'''<tr>
<td>{item["name"]}</td>
<td>{item["note"]}</td>
<td class="num">{price_text(item["price"])}</td>
</tr>
'''

    html += f'''</tbody>
</table>
<p class="average">Середня ціна: {price_text(avg)} грн</p>'''

    return html