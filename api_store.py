import requests

def fakestore_search(query):

    url = "https://fakestoreapi.com/products"

    try:
        r = requests.get(url, timeout=10)

        if r.status_code != 200:
            return []

        data = r.json()

    except Exception as e:
        print("FakeStore API error:", e)
        return []

    items = []

    for p in data:
        if query.lower() in p["title"].lower():
            items.append({
                "name": p["title"],
                "price": p["price"],
                "source": "FakeStore"
            })

    return items[:5]