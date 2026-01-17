def read_sales_data(filename):
    """
    Reads sales data from file handling encoding issues

    Returns: list of raw lines (strings), excluding header and empty lines

    Requirements:
    - Use 'with' statement
    - Try encodings: 'utf-8', 'latin-1', 'cp1252'
    - Handle FileNotFoundError with error message
    """
    encodings_to_try = ['utf-8', 'latin-1', 'cp1252']

    for encoding in encodings_to_try:
        try:
            with open(filename, 'r', encoding=encoding) as file:
                lines = file.readlines()
            # Skip header (first line), strip and remove empty lines
            data_lines = [line.strip() for line in lines[1:] if line.strip()]
            return data_lines
        except UnicodeDecodeError:
            # Try next encoding
            continue
        except FileNotFoundError:
            print(f"Error: File '{filename}' not found.")
            return []

    print(f"Error: Unable to read the file '{filename}' with tried encodings.")
    return []


## Task 1.2

def parse_transactions(raw_lines):
    """
    Parses raw lines into clean list of dictionaries

    Returns: list of dictionaries with specified keys and proper data types
    """
    parsed_transactions = []

    for line in raw_lines:
        parts = line.split('|')

        # Skip rows with wrong number of fields
        if len(parts) != 8:
            continue

        parts = [p.strip() for p in parts]

        (transaction_id, date, product_id, product_name,
         quantity, unit_price, customer_id, region) = parts

        # Remove commas inside ProductName
        product_name = product_name.replace(',', '')

        # Remove commas in numeric fields and convert
        try:
            quantity = int(quantity.replace(',', ''))
            unit_price = float(unit_price.replace(',', ''))
        except ValueError:
            continue  # Skip rows with bad numeric formatting

        parsed_transactions.append({
            'TransactionID': transaction_id,
            'Date': date,
            'ProductID': product_id,
            'ProductName': product_name,
            'Quantity': quantity,
            'UnitPrice': unit_price,
            'CustomerID': customer_id,
            'Region': region
        })

    return parsed_transactions

## task 1.3 
def validate_and_filter(transactions, region=None, min_amount=None, max_amount=None):
    """
    Validates transactions and applies optional filters
    """
    valid_transactions = []
    invalid_count = 0

    total_input = len(transactions)

    # Collect regions and transaction amounts for display
    regions = set()
    amounts = []

    for t in transactions:
        regions.add(t.get("Region"))
        amount = t.get("Quantity", 0) * t.get("UnitPrice", 0)
        amounts.append(amount)

    print("Available Regions:", sorted(regions))
    print(f"Transaction Amount Range: {min(amounts):.2f} to {max(amounts):.2f}")

    filtered_by_region = 0
    filtered_by_amount = 0

    for t in transactions:
        # Basic validation
        try:
            if (
                t["Quantity"] <= 0 or
                t["UnitPrice"] <= 0 or
                not t["TransactionID"].startswith("T") or
                not t["ProductID"].startswith("P") or
                not t["CustomerID"].startswith("C") or
                not t["Region"]
            ):
                invalid_count += 1
                continue
        except KeyError:
            invalid_count += 1
            continue

        # Transaction amount
        amount = t["Quantity"] * t["UnitPrice"]

        # Apply region filter
        if region and t["Region"] != region:
            filtered_by_region += 1
            continue

        # Apply amount filters
        if min_amount and amount < min_amount:
            filtered_by_amount += 1
            continue

        if max_amount and amount > max_amount:
            filtered_by_amount += 1
            continue

        valid_transactions.append(t)

    final_count = len(valid_transactions)

    filter_summary = {
        "total_input": total_input,
        "invalid": invalid_count,
        "filtered_by_region": filtered_by_region,
        "filtered_by_amount": filtered_by_amount,
        "final_count": final_count
    }

    print("\n--- Filtering Summary ---")
    print(f"Total input records: {total_input}")
    print(f"Invalid records removed: {invalid_count}")
    print(f"Filtered by region: {filtered_by_region}")
    print(f"Filtered by amount: {filtered_by_amount}")
    print(f"Final valid records: {final_count}")

    return valid_transactions, invalid_count, filter_summary
