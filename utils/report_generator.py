from datetime import datetime

def generate_sales_report(transactions, enriched_transactions, output_file='output/sales_report.txt'):
    """
    Generates a comprehensive formatted text report

    Sections:
    1. Header
    2. Overall Summary
    3. Region-wise Performance
    4. Top 5 Products
    5. Top 5 Customers
    6. Daily Sales Trend
    7. Product Performance Analysis
    8. API Enrichment Summary
    """
    # Helper formatting functions
    def fmt_currency(val):
        return f"₹{val:,.2f}"

    def pad(text, width):
        return str(text).ljust(width)

    # --- 1. HEADER ---
    title = "SALES ANALYTICS REPORT"
    gen_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    total_records = len(transactions)

    # --- 2. OVERALL SUMMARY ---
    total_revenue = sum(t['Quantity'] * t['UnitPrice'] for t in transactions)
    total_transactions = len(transactions)
    avg_order_value = total_revenue / total_transactions if total_transactions else 0

    dates = [t['Date'] for t in transactions]
    date_range = f"{min(dates)} to {max(dates)}" if dates else "N/A"

    # --- 3. REGION-WISE PERFORMANCE ---
    region_summary = {}
    for t in transactions:
        r = t['Region']
        amt = t['Quantity'] * t['UnitPrice']
        if r not in region_summary:
            region_summary[r] = {'sales': 0, 'transactions': 0}
        region_summary[r]['sales'] += amt
        region_summary[r]['transactions'] += 1

    total_sales_all_regions = sum(r['sales'] for r in region_summary.values())
    for r in region_summary:
        region_summary[r]['percentage'] = (region_summary[r]['sales'] / total_sales_all_regions * 100) if total_sales_all_regions else 0

    # Sort descending by sales
    region_summary = dict(sorted(region_summary.items(), key=lambda x: x[1]['sales'], reverse=True))

    # --- 4. TOP 5 PRODUCTS ---
    product_agg = {}
    for t in transactions:
        pname = t['ProductName']
        qty = t['Quantity']
        revenue = qty * t['UnitPrice']
        if pname not in product_agg:
            product_agg[pname] = {'qty': 0, 'revenue': 0}
        product_agg[pname]['qty'] += qty
        product_agg[pname]['revenue'] += revenue

    top_products = sorted(product_agg.items(), key=lambda x: x[1]['qty'], reverse=True)[:5]

    # --- 5. TOP 5 CUSTOMERS ---
    customer_agg = {}
    for t in transactions:
        cid = t['CustomerID']
        spent = t['Quantity'] * t['UnitPrice']
        if cid not in customer_agg:
            customer_agg[cid] = {'spent': 0, 'orders': 0}
        customer_agg[cid]['spent'] += spent
        customer_agg[cid]['orders'] += 1

    top_customers = sorted(customer_agg.items(), key=lambda x: x[1]['spent'], reverse=True)[:5]

    # --- 6. DAILY SALES TREND ---
    daily_summary = {}
    for t in transactions:
        d = t['Date']
        amt = t['Quantity'] * t['UnitPrice']
        c = t['CustomerID']
        if d not in daily_summary:
            daily_summary[d] = {'revenue': 0, 'transactions': 0, 'unique_customers': set()}
        daily_summary[d]['revenue'] += amt
        daily_summary[d]['transactions'] += 1
        daily_summary[d]['unique_customers'].add(c)

    # Sort by date chronologically
    daily_summary = dict(sorted(daily_summary.items()))

    # --- 7. PRODUCT PERFORMANCE ANALYSIS ---
    # Best selling day by revenue
    best_day, best_day_data = max(daily_summary.items(), key=lambda x: x[1]['revenue'], default=(None, None))

    # Low performing products (qty < 10)
    low_performers = [(p, v['qty'], v['revenue']) for p, v in product_agg.items() if v['qty'] < 10]
    low_performers.sort(key=lambda x: x[1])  # ascending by qty

    # Average transaction value per region
    avg_tx_per_region = {}
    for r, data in region_summary.items():
        count = data['transactions']
        avg_tx_per_region[r] = data['sales'] / count if count else 0

    # --- 8. API ENRICHMENT SUMMARY ---
    total_enriched = len(enriched_transactions)
    enriched_success = sum(1 for t in enriched_transactions if t.get('API_Match', False))
    success_rate = (enriched_success / total_enriched * 100) if total_enriched else 0
    not_enriched = [t['ProductName'] for t in enriched_transactions if not t.get('API_Match', False)]

    # Write report to file
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("="*45 + "\n")
        f.write(f"{title:^45}\n")
        f.write(f"Generated: {gen_time}\n")
        f.write(f"Records Processed: {total_records}\n")
        f.write("="*45 + "\n\n")

        f.write("OVERALL SUMMARY\n")
        f.write("-"*45 + "\n")
        f.write(f"Total Revenue:        {fmt_currency(total_revenue)}\n")
        f.write(f"Total Transactions:   {total_transactions}\n")
        f.write(f"Average Order Value:  {fmt_currency(avg_order_value)}\n")
        f.write(f"Date Range:           {date_range}\n\n")

        f.write("REGION-WISE PERFORMANCE\n")
        f.write("-"*45 + "\n")
        f.write(f"{'Region':<10} {'Sales':>15} {'% of Total':>12} {'Transactions':>15}\n")
        for r, data in region_summary.items():
            f.write(f"{r:<10} {fmt_currency(data['sales']):>15} {data['percentage']:11.2f}% {data['transactions']:>15}\n")
        f.write("\n")

        f.write("TOP 5 PRODUCTS\n")
        f.write("-"*45 + "\n")
        f.write(f"{'Rank':<5} {'Product Name':<25} {'Quantity Sold':>15} {'Revenue':>15}\n")
        for i, (pname, data) in enumerate(top_products, 1):
            f.write(f"{i:<5} {pname:<25} {data['qty']:>15} {fmt_currency(data['revenue']):>15}\n")
        f.write("\n")

        f.write("TOP 5 CUSTOMERS\n")
        f.write("-"*45 + "\n")
        f.write(f"{'Rank':<5} {'Customer ID':<15} {'Total Spent':>15} {'Order Count':>12}\n")
        for i, (cid, data) in enumerate(top_customers, 1):
            f.write(f"{i:<5} {cid:<15} {fmt_currency(data['spent']):>15} {data['orders']:>12}\n")
        f.write("\n")

        f.write("DAILY SALES TREND\n")
        f.write("-"*45 + "\n")
        f.write(f"{'Date':<12} {'Revenue':>15} {'Transactions':>15} {'Unique Customers':>18}\n")
        for d, data in daily_summary.items():
            f.write(f"{d:<12} {fmt_currency(data['revenue']):>15} {data['transactions']:>15} {len(data['unique_customers']):>18}\n")
        f.write("\n")

        f.write("PRODUCT PERFORMANCE ANALYSIS\n")
        f.write("-"*45 + "\n")
        if best_day:
            f.write(f"Best Selling Day: {best_day} with Revenue {fmt_currency(best_day_data['revenue'])}\n\n")
        else:
            f.write("Best Selling Day: N/A\n\n")

        if low_performers:
            f.write("Low Performing Products (Qty < 10):\n")
            f.write(f"{'Product Name':<25} {'Quantity':>10} {'Revenue':>15}\n")
            for pname, qty, rev in low_performers:
                f.write(f"{pname:<25} {qty:>10} {fmt_currency(rev):>15}\n")
        else:
            f.write("No low performing products.\n")
        f.write("\n")

        f.write("Average Transaction Value per Region:\n")
        for r, avg in avg_tx_per_region.items():
            f.write(f"{r}: {fmt_currency(avg)}\n")
        f.write("\n")

        f.write("API ENRICHMENT SUMMARY\n")
        f.write("-"*45 + "\n")
        f.write(f"Total Products Enriched: {total_enriched}\n")
        f.write(f"Successful Enrichments:  {enriched_success} ({success_rate:.2f}%)\n")
        if not_enriched:
            f.write("Products Not Enriched:\n")
            for p in not_enriched:
                f.write(f"- {p}\n")
        else:
            f.write("All products enriched successfully.\n")

    print(f"Report generated and saved to: {output_file}")
