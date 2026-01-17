Sales Analytics System

A comprehensive Python-based Sales Analytics solution designed to load, clean, analyze, enrich, and report sales transactions with real-time product data integration.

Overview

This system processes raw sales data, validates and filters transactions, performs detailed sales analyses, enriches sales records with product details via the DummyJSON API, and generates comprehensive, well-formatted reports. It’s ideal for business analysts seeking actionable insights from sales operations with real-time product enrichment.

## Table of Contents

- [Overview](#overview)  
- [Features](#features)  
- [Installation](#installation)  
- [Usage](#usage)  
- [Project Structure](#project-structure)  
- [API Integration](#api-integration)  
- [Report Generation](#report-generation)  
- [Error Handling](#error-handling)  
- [Future Enhancements](#future-enhancements)  

## Features

- Robust data loading, parsing, validation, and filtering  
- Detailed sales analysis by region, product, customer, and time  
- API integration for real-time product enrichment  
- Generates well-formatted textual sales reports  
- Graceful error handling with clear console status updates

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/avikamishra1108/sales-analytics-system.git
   cd sales-analytics-system

2. Create and activate a Python virtual environment (recommended):
   python -m venv venv
   source venv/bin/activate   # Linux/macOS
   .\venv\Scripts\activate    # Windows 

3. Install Dependencies
   pip install -r requirements.txt

## Usage
   Run the main application script:  
   python main.py

## Project-Structure 
sales-analytics-system/
│
├── data/
│   ├── sales_data.txt               # Raw sales data input file
│   └── enriched_sales_data.txt      # Output enriched data file
│
├── output/
│   └── sales_report.txt             # Generated report file
│
├── utils/
│   ├── api_handler.py               # API fetching and enrichment logic
│   ├── data_processor.py            # Sales data analysis functions
│   ├── file_handler.py              # File reading and parsing functions
│   └── report_generator.py          # Report formatting and writing logic
│
├── main.py                         # Main execution script
├── requirements.txt                # Python dependencies
└── README.md                      # This documentation
 
## api-integration

The system uses the DummyJSON products API (https://dummyjson.com/products) to retrieve product details:

Fetches all products with a limit of 100

Creates a product ID to product info mapping

Enriches transactions by matching product IDs, adding brand, category, and ratings

Handles failures gracefully and reports enrichment success rates

## report-generation 
The generated report (output/sales_report.txt) includes:

Summary of total revenue, transactions, and average order values

Region-wise sales with percentages and transaction counts

Top 5 products and customers by sales and spending

Daily sales trends with unique customer counts

Product performance analysis including best sales day and low performers

API enrichment summary showing success and unmatched products

## error-handling 
Uses try-except blocks for API calls and file operations

Validates transaction data thoroughly before analysis

Ensures program continues execution with meaningful error messages and status updates

