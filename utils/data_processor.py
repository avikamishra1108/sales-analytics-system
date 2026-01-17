from collections import defaultdict
from datetime import datetime

# 2.1 A) Total Revenue
def calculate_total_revenue(transactions):
    total = 0.0
    for t in transactions:
        total += t["Quantity"] * t["UnitPrice"]
    return round(total, 2)


# 2.1 B) Region Wise Sales
def region_wise_sales(transactions):
    region_data = defaultdict(lambda: {"total_sales": 0.0, "transaction_count": 0})

    total_revenue = calculate_total_revenue(transactions)

    for t in transactions:
        amount = t["Quantity"] * t["UnitPrice"]
        region = t["Region"]
        region_data[region]["total_sales"] += amount
        region_data[region]["transaction_count"] += 1

    # Calculate percentages
    for region in region_data:
        sales = region_data[region]["total_sales"]
        region_data[region]["percentage"] = round((sales / total_revenue) * 100, 2)

    # Sort by total_sales descending
    sorted_regions = dict(
        sorted(region_data.items(), key=lambda x: x[1]["total_sales"], reverse=True)
    )

    return sorted_regions


# 2.1 C) Top Selling Products
def top_selling_products(transactions, n=5):
    product_data = defaultdict(lambda: {"quantity": 0, "revenue": 0.0})

    for t in transactions:
        product = t["ProductName"]
        qty = t["Quantity"]
        revenue = qty * t["UnitPrice"]

        product_data[product]["quantity"] += qty
        product_data[product]["revenue"] += revenue

    # Convert to list of tuples
    result = [
        (product, data["quantity"], round(data["revenue"], 2))
        for product, data in product_data.items()
    ]

    # Sort by quantity descending
    result.sort(key=lambda x: x[1], reverse=True)

    return result[:n]


# 2.1 D) Customer Purchase Analysis
def customer_analysis(transactions):
    customer_data = defaultdict(lambda: {
        "total_spent": 0.0,
        "purchase_count": 0,
        "products_bought": set()
    })

    for t in transactions:
        customer = t["CustomerID"]
        amount = t["Quantity"] * t["UnitPrice"]

        customer_data[customer]["total_spent"] += amount
        customer_data[customer]["purchase_count"] += 1
        customer_data[customer]["products_bought"].add(t["ProductName"])

    # Final formatting
    for customer in customer_data:
        total = customer_data[customer]["total_spent"]
        count = customer_data[customer]["purchase_count"]
        customer_data[customer]["avg_order_value"] = round(total / count, 2)
        customer_data[customer]["products_bought"] = list(customer_data[customer]["products_bought"])
        customer_data[customer]["total_spent"] = round(total, 2)

    # Sort by total_spent descending
    sorted_customers = dict(
        sorted(customer_data.items(), key=lambda x: x[1]["total_spent"], reverse=True)
    )

    return sorted_customers


# 2.2 A) Daily Sales Trend
def daily_sales_trend(transactions):
    daily_data = defaultdict(lambda: {
        "revenue": 0.0,
        "transaction_count": 0,
        "unique_customers": set()
    })

    for t in transactions:
        date = t["Date"]
        amount = t["Quantity"] * t["UnitPrice"]

        daily_data[date]["revenue"] += amount
        daily_data[date]["transaction_count"] += 1
        daily_data[date]["unique_customers"].add(t["CustomerID"])

    # Final formatting
    for date in daily_data:
        daily_data[date]["revenue"] = round(daily_data[date]["revenue"], 2)
        daily_data[date]["unique_customers"] = len(daily_data[date]["unique_customers"])

    # Sort chronologically
    sorted_daily = dict(
        sorted(daily_data.items(), key=lambda x: datetime.strptime(x[0], "%Y-%m-%d"))
    )

    return sorted_daily


# 2.2 B) Peak Sales Day
def find_peak_sales_day(transactions):
    daily = daily_sales_trend(transactions)

    peak_date = None
    peak_revenue = 0
    peak_count = 0

    for date, data in daily.items():
        if data["revenue"] > peak_revenue:
            peak_revenue = data["revenue"]
            peak_date = date
            peak_count = data["transaction_count"]

    return (peak_date, peak_revenue, peak_count)


# 2.3 A) Low Performing Products
def low_performing_products(transactions, threshold=10):
    product_data = defaultdict(lambda: {"quantity": 0, "revenue": 0.0})

    for t in transactions:
        product = t["ProductName"]
        qty = t["Quantity"]
        revenue = qty * t["UnitPrice"]

        product_data[product]["quantity"] += qty
        product_data[product]["revenue"] += revenue

    low_products = []

    for product, data in product_data.items():
        if data["quantity"] < threshold:
            low_products.append(
                (product, data["quantity"], round(data["revenue"], 2))
            )

    # Sort by quantity ascending
    low_products.sort(key=lambda x: x[1])

    return low_products
