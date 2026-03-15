from sheets_client import get_all_products


def find_matching_products(query, limit=1):
    words = query.lower().split()
    products = get_all_products()

    for p in products:
        text = f"{p['name']} {p.get('tags','')} {p.get('description','')}".lower()
        for w in words:
            if w in text:
                return [p]

    return []


if __name__ == "__main__":
    # Test: python search_products.py
    print(find_matching_products("red shoes"))
