import requests


# ------------------ TASK 3.1 A ------------------
def fetch_all_products():
    """
    Fetches all products from DummyJSON API
    """
    url = "https://dummyjson.com/products?limit=100"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        products = data.get("products", [])
        print(f"API Fetch Successful. Total products fetched: {len(products)}")
        return products
    except Exception as e:
        print("API Fetch Failed:", e)
        return []


# ------------------ TASK 3.1 B ------------------
def create_product_mapping(api_products):
    """
    Creates mapping of product ID → product info
    """
    product_mapping = {}

    for product in api_products:
        product_mapping[product["id"]] = {
            "title": product.get("title"),
            "category": product.get("category"),
            "brand": product.get("brand"),
            "rating": product.get("rating")
        }

    print(f"Product mapping created for {len(product_mapping)} products.")
    return product_mapping


# ------------------ TASK 3.2 ------------------
def enrich_sales_data(transactions, product_mapping):
    """
    Enriches transaction data with API product information
    """
    enriched_transactions = []

    for tx in transactions:
        enriched_tx = tx.copy()

        try:
            # Extract numeric ID (P101 → 101)
            numeric_id = int(tx["ProductID"].replace("P", ""))
            api_product = product_mapping.get(numeric_id)

            if api_product:
                enriched_tx["API_Category"] = api_product["category"]
                enriched_tx["API_Brand"] = api_product["brand"]
                enriched_tx["API_Rating"] = api_product["rating"]
                enriched_tx["API_Match"] = True
            else:
                enriched_tx["API_Category"] = None
                enriched_tx["API_Brand"] = None
                enriched_tx["API_Rating"] = None
                enriched_tx["API_Match"] = False

        except Exception:
            enriched_tx["API_Category"] = None
            enriched_tx["API_Brand"] = None
            enriched_tx["API_Rating"] = None
            enriched_tx["API_Match"] = False

        enriched_transactions.append(enriched_tx)

    print(f"Enrichment completed for {len(enriched_transactions)} transactions.")
    return enriched_transactions


# ------------------ Helper: Save to File ------------------
def save_enriched_data(enriched_transactions, filename="data/enriched_sales_data.txt"):
    """
    Saves enriched transactions to file
    """
    header = [
        "TransactionID","Date","ProductID","ProductName",
        "Quantity","UnitPrice","CustomerID","Region",
        "API_Category","API_Brand","API_Rating","API_Match"
    ]

    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write("|".join(header) + "\n")

            for tx in enriched_transactions:
                row = [
                    str(tx.get("TransactionID", "")),
                    str(tx.get("Date", "")),
                    str(tx.get("ProductID", "")),
                    str(tx.get("ProductName", "")),
                    str(tx.get("Quantity", "")),
                    str(tx.get("UnitPrice", "")),
                    str(tx.get("CustomerID", "")),
                    str(tx.get("Region", "")),
                    str(tx.get("API_Category", "")),
                    str(tx.get("API_Brand", "")),
                    str(tx.get("API_Rating", "")),
                    str(tx.get("API_Match", ""))
                ]
                f.write("|".join(row) + "\n")

        print(f"Enriched sales data saved successfully to {filename}")

    except Exception as e:
        print("Failed to save enriched data:", e)
