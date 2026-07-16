# Sales Report Automation

> Automate weekly sales reporting by merging multiple CSV files into a single clean report.

## Overview

Many businesses receive sales data as multiple CSV exports generated throughout the week. Combining these reports manually is repetitive, time-consuming, and prone to errors such as duplicate invoices.

**Sales Report Automation** streamlines this workflow by automatically merging all sales CSV files within a folder, removing duplicate invoices, generating key sales statistics, and exporting a consolidated report ready for further analysis.

---

## Workflow

```text
Multiple CSV Files
        │
        ▼
Read All CSV Files
        │
        ▼
Merge Into One Dataset
        │
        ▼
Remove Duplicate Invoices
        │
        ▼
Generate Sales Statistics
        │
        ▼
Export Clean Report
```

---

## Features

- Merge multiple sales CSV files automatically
- Detect and remove duplicate invoices
- Calculate total sales revenue
- Identify the best-selling product
- Generate a weekly sales summary
- Export a clean consolidated CSV report
- Preserve all original columns in the output

---

## Technologies

- Python 3
- Pandas
- pathlib

---

## Project Structure

```text
sales-report-automation/
│
├── main.py
├── requirements.txt
├── README.md
├── sample_data/
│   ├── sales_week_part_1.csv
│   ├── sales_week_part_2.csv
│   └── ...
└── Weekly_report.csv
```

---

## Installation

Clone the repository.

```bash
git clone https://github.com/<your-username>/sales-report-automation.git
```

Move into the project directory.

```bash
cd sales-report-automation
```

Install dependencies.

```bash
pip install -r requirements.txt
```

---

## Usage

Run the application.

```bash
python main.py
```

When prompted, enter the folder containing your sales CSV files.

Example:

```text
Enter the path of the folder:

C:\Users\Diwash\Downloads\Sales
```

The application automatically:

- Reads every CSV file
- Merges the datasets
- Removes duplicate invoices
- Calculates sales statistics
- Generates a consolidated report

---

## Example Output

```text
Weekly Summary
----------------------

Files Processed      : 5
Invoices             : 48
Revenue              : $5120
Best Selling Product : Mouse
Removed Duplicates   : 2

Report exported successfully.

Output:
Weekly_report.csv
```

---

## Input Requirements

Each CSV file should contain the following columns.

| Column | Description |
|---------|-------------|
| Invoice No | Invoice identifier |
| Product | Product name |
| Quantity | Quantity sold |
| Price | Unit price |

Additional columns are preserved in the exported report.

---

## Design Decisions

- Duplicate invoices are identified using the **Invoice No** column.
- All CSV files are merged before analysis begins.
- Sales revenue is calculated after duplicate removal to prevent inflated totals.
- The exported report preserves all original data while removing redundant records.

---

## Current Limitations

- Supports CSV files only
- Assumes consistent column names across all files
- Does not currently validate missing or malformed columns
- Console-based interface only

---

## Future Improvements

- Excel (.xlsx) support
- Input validation
- Improved exception handling
- Command-line arguments (`argparse`)
- JSON summary export
- Logging
- Unit tests

---

## Sample Dataset

The repository includes sample CSV files inside the **sample_data** directory, allowing the project to be tested immediately without creating custom datasets.

---

## License

This project is licensed under the MIT License.