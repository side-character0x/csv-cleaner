# CSV Sales Analyzer

A Python command-line application that automates the process of merging multiple sales CSV files into a single report.

The application combines all CSV files in a specified folder, removes duplicate invoices, generates useful sales statistics, and exports a clean report.

---

## Features

- Merge all CSV files from a folder
- Remove duplicate invoices using the **Invoice No** column
- Calculate total revenue
- Find the best-selling product based on quantity sold
- Count the number of duplicate invoices removed
- Generate a clean `weekly_report.csv`
- Simple command-line interface

---

## Technologies Used

- Python 3
- Pandas
- pathlib

---

## Project Structure

```
csv-sales-analyzer/
│
├── main.py
├── requirements.txt
├── README.md
├── sample_data/
│   ├── sales_week_part_1.csv
│   ├── sales_week_part_2.csv
│   └── ...
└── weekly_report.csv
```

---

## Installation

Clone the repository.

```bash
git clone https://github.com/<your-username>/csv-sales-analyzer.git
```

Install the required package.

```bash
pip install -r requirements.txt
```

---

## Usage

Run the application.

```bash
python main.py
```

Enter the folder containing the CSV files when prompted.

Example:

```text
Enter the path of the folder:
C:\Users\Diwash\Downloads\Sales
```

---

## Example Output

```text
Weekly Summary
----------------------
Files Processed: 5
Invoices: 48
Revenue: $5120
Best Product: Mouse
Removed Duplicates: 2
```

A new file named **weekly_report.csv** will be created inside the selected folder.

---

## Input Requirements

Each CSV file should contain the following columns:

- Invoice No
- Product
- Quantity
- Price

Additional columns are preserved in the final report.

---

## Future Improvements

- Better exception handling
- Input validation
- Support for Excel (.xlsx) files
- Logging
- Interactive CLI with progress indicators
- Unit tests

---

## What I Learned

This project helped me practice:

- Reading multiple CSV files
- Working with `pathlib`
- Data manipulation with Pandas
- `pd.concat()`
- `drop_duplicates()`
- `groupby()`
- Basic data analysis
- Designing a complete CLI workflow

---

## License

This project is licensed under the MIT License.