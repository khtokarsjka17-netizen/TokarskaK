def revenue_by_city(payload: dict) -> list:
    """Підраховує кількість оплачених замовлень і виторг за містами."""

    status = payload.get("status")

    if status != "ok":
        raise ValueError("Помилка API: {}".format(status))

    data = payload.get("data")

    if not isinstance(data, list):
        raise ValueError("Немає даних")

    cities = {}
    seen_ids = set()

    total_orders = 0
    total_revenue = 0

    for order in data:
        order_id = order.get("id")


        if order_id in seen_ids:
            continue

        seen_ids.add(order_id)


        if order.get("status") != "paid":
            continue

        customer = order.get("customer")
        city = "Невідомо"

        if isinstance(customer, dict):
            city_value = customer.get("city")
            if city_value:
                city = city_value

        order_sum = 0

        for item in order.get("items", []):
            qty = item.get("qty")
            price = item.get("price_kop")
            discount = item.get("discount", 0)

            if (
                not isinstance(qty, int)
                or isinstance(qty, bool)
                or qty <= 0
                or not isinstance(price, int)
                or isinstance(price, bool)
                or price < 0
                or not isinstance(discount, (int, float))
                or isinstance(discount, bool)
                or not 0 <= discount <= 100
            ):
                raise ValueError(
                    "Некоректна позиція в замовленні {}".format(order_id)
                )

            item_sum = int(qty * price * (100 - discount) // 100)
            order_sum += item_sum

        if city not in cities:
            cities[city] = [0, 0]

        cities[city][0] += 1
        cities[city][1] += order_sum

        total_orders += 1
        total_revenue += order_sum

    if total_orders == 0:
        return ["Немає оплачених замовлень"]

    def format_money(kop):
        hryvnias = kop // 100
        kopecks = kop % 100

        hryvnias_text = "{:,}".format(hryvnias).replace(",", " ")

        return "{},{}".format(hryvnias_text, str(kopecks).zfill(2))

    result = []

    sorted_cities = sorted(
        cities.items(),
        key=lambda city: (-city[1][1], city[0])
    )

    for city, values in sorted_cities:
        count, revenue = values

        result.append(
            "{}: {} замовл., {} грн".format(
                city, count, format_money(revenue)
            )
        )

    result.append(
        "Усього: {} замовл., {} грн".format(
            total_orders, format_money(total_revenue)
        )
    )

    return result