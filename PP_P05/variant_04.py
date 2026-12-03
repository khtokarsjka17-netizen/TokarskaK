import requests


def conditional_get(base_url: str, resource: str, item_id: int, cache: dict) -> tuple:
    """Виконує умовний запит за ETag і оновлює кеш."""

    url = f"{base_url}/api/v1/{resource}/{item_id}"

    headers = {
        "Accept": "application/json",
        "User-Agent": "pp-p05-student"
    }

    cached = cache.get(item_id)

    if cached and cached.get("etag"):
        headers["If-None-Match"] = cached["etag"]

    response = requests.get(
        url,
        headers=headers,
        timeout=5
    )

    if response.status_code == 304:
        return cache[item_id]["data"], "кеш"

    if response.status_code == 200:
        data = response.json()

        cache[item_id] = {
            "etag": response.headers.get("ETag"),
            "data": data
        }

        return data, "мережа"

    if response.status_code == 404:
        cache.pop(item_id, None)
        return None, "мережа"

    raise RuntimeError(f"Помилка API: {response.status_code}")