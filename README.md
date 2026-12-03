# Business Sales Analyzer

A Python data analysis project that uses **Pandas** to clean sales data, calculate revenue, and generate business reports.

## Project Overview

This project analyzes business sales records to help understand sales performance, identify top-performing products and customers, and compare monthly revenue.

## Features

- Load sales data from a CSV file
- Convert dates and numeric columns into the correct data types
- Remove duplicate orders
- Handle missing and invalid records
- Calculate revenue for each order
- Calculate total sales and average order value
- Identify the best-selling product by revenue
- Identify the top customer by revenue
- Find the best-performing month
- Generate product and monthly sales reports

## Technologies Used

- Python
- Pandas
- CSV

## Project Structure

```text
Business_Sales_Analyzer/
│
├── sales.csv
├── main.py
├── product_report.csv
├── monthly_report.csv
├── sales_summary.csv
└── README.md
```

## Installation

Make sure Python is installed on your computer.

Install Pandas:

```bash
pip install pandas
```

## How to Run

1. Download or clone this repository.
2. Open the project folder in your terminal.
3. Run:

```bash
python main.py
```

The program will analyze the sales data and generate CSV reports.

## Reports Generated

| Report | Description |
|---|---|
| `product_report.csv` | Total quantity and revenue for each product |
| `monthly_report.csv` | Monthly revenue analysis |
| `sales_summary.csv` | Key business metrics |

## Example Insights

The program can answer questions such as:

- What is the total revenue?
- Which product generated the highest revenue?
- Which customer spent the most?
- What was the best-performing month?
- What is the average order value?

## Learning Goals

This project helped me practice:

- Data cleaning with Pandas
- DataFrame operations
- Grouping and aggregation
- Sorting and filtering
- Working with CSV files
- Automating business reports

## Author

Abdullah Khalid

GitHub: [abdullahkhalid10027-eng](https://github.com/abdullahkhalid10027-eng)
