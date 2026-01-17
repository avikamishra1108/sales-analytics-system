from utils.file_handler import (
    read_sales_data,
    parse_transactions,
    validate_and_filter
)

from utils.data_processor import (
    calculate_total_revenue,
    region_wise_sales,
    top_selling_products,
    customer_analysis,
    daily_sales_trend,
    find_peak_sales_day,
    low_performing_products
)

from utils.api_handler import (
    fetch_all_products,
    create_product_mapping,
    enrich_sales_data,
    save_enriched_data
)

from utils.report_generator import generate_sales_report

def main():
    try:
        print("\n========================================")
        print("         SALES ANALYTICS SYSTEM          ")
        print("========================================\n")

        # Step 1: Read sales data
        print("[1/10] Reading sales data...")
        raw_lines = read_sales_data("data/sales_data.txt")
        print(f"✓ Successfully read {len(raw_lines)} transaction lines\n")

        # Step 2: Parse transactions
        print("[2/10] Parsing and cleaning data...")
        parsed_transactions = parse_transactions(raw_lines)
        print(f"✓ Parsed {len(parsed_transactions)} records\n")

        # Step 3: Show filter options
        print("[3/10] Filter Options Available:")
        regions = sorted(set(txn.get('Region', '') for txn in parsed_transactions))
        amount_values = [txn.get('Quantity', 0) * txn.get('UnitPrice', 0) for txn in parsed_transactions if 'Quantity' in txn and 'UnitPrice' in txn]
        min_amount, max_amount = min(amount_values), max(amount_values) if amount_values else (0,0)
        print(f"Regions: {', '.join([r for r in regions if r])}")
        print(f"Amount Range: ₹{min_amount:,.2f} - ₹{max_amount:,.2f}")

        # Ask user to filter or not
        apply_filter = input("\nDo you want to filter data? (y/n): ").strip().lower()
        filter_region = None
        filter_min = None
        filter_max = None
        if apply_filter == 'y':
            filter_region = input("Enter region to filter (leave blank for none): ").strip()
            if filter_region == '':
                filter_region = None
            try:
                min_inp = input("Enter minimum amount filter (leave blank for none): ").strip()
                filter_min = float(min_inp) if min_inp else None
                max_inp = input("Enter maximum amount filter (leave blank for none): ").strip()
                filter_max = float(max_inp) if max_inp else None
            except ValueError:
                print("Invalid amount input, ignoring amount filters.")

        # Step 4: Validate and filter
        print("\n[4/10] Validating transactions...")
        valid_transactions, invalid_count, summary = validate_and_filter(parsed_transactions, region=filter_region, min_amount=filter_min, max_amount=filter_max)
        print(f"✓ Valid: {summary['final_count']} | Invalid: {summary['invalid']}\n")

        # Step 5: Perform data analyses
        print("[5/10] Analyzing sales data...")
        total_revenue = calculate_total_revenue(valid_transactions)
        region_stats = region_wise_sales(valid_transactions)
        top_products = top_selling_products(valid_transactions, n=5)
        customers = customer_analysis(valid_transactions)
        daily_trend = daily_sales_trend(valid_transactions)
        peak_day = find_peak_sales_day(valid_transactions)
        low_products = low_performing_products(valid_transactions, threshold=10)
        print("✓ Analysis complete\n")

        # Step 6: Fetch product data from API
        print("[6/10] Fetching product data from API...")
        api_products = fetch_all_products()
        print(f"✓ Fetched {len(api_products)} products\n")

        # Step 7: Enrich sales data
        print("[7/10] Enriching sales data...")
        product_mapping = create_product_mapping(api_products)
        enriched_transactions = enrich_sales_data(valid_transactions, product_mapping)
        success_rate = (len(enriched_transactions) / len(valid_transactions)) * 100 if valid_transactions else 0
        print(f"✓ Enriched {len(enriched_transactions)}/{len(valid_transactions)} transactions ({success_rate:.1f}%)\n")

        # Step 8: Save enriched data
        print("[8/10] Saving enriched data...")
        save_enriched_data(enriched_transactions)
        print("✓ Saved to: data/enriched_sales_data.txt\n")

        # Step 9: Generate report
        print("[9/10] Generating report...")
        generate_sales_report(valid_transactions, enriched_transactions)
        print("✓ Report saved to: output/sales_report.txt\n")

        # Step 10: Complete
        print("[10/10] Process Complete!")
        print("========================================\n")

    except Exception as e:
        print("\nAn unexpected error occurred:")
        print(f"Error: {e}")
        print("Please check inputs and try again.")

if __name__ == "__main__":
    main()
