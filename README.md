# Enterprise Sales Data Extraction & Analytics Dashboard

This repository contains the complete implementation and deliverables for the Scanned PDF Sales Data Extraction and Analytics Assignment.

## 📋 Assignment Overview
The goal of this assignment is to extract structured transaction data from a scanned PDF (`sales_data.pdf`), resolve any OCR column alignment/readability issues, output clean structured formats (CSV & Excel), and present the data in a visual analytical dashboard.

---

## 🚀 Key Features

### 1. Robust OCR Data Recovery
* **Scanned PDF Processing**: Parsed image pages of the PDF to extract raw data.
* **Alignment Resolution**: Analyzed OCR column mappings to resolve structural offsets (specifically the `Smartwatch` row-shifting artifact).
* **49 Complete Transactions**: Extracted a 100% complete dataset across all 5 pages.

### 2. Professional Deliverables
* **[sales_data.xlsx](./sales_data.xlsx)**: A styled Excel workbook with formatted currency, centered integers, and structured headers.
* **[sales_data.csv](./sales_data.csv)**: Standard comma-separated transaction records.
* **[sales_dashboard.html](./sales_dashboard.html)**: A premium dark-theme responsive visual dashboard featuring:
  * **Interactive KPI Metrics**: Total Revenue, Total Orders, Average Order Value (AOV), and Items Sold.
  * **Dynamic Visualizations**: Monthly revenue trendline, regional distribution, product breakdown, and category ratios (using Chart.js).
  * **Interactive Table**: A client-side data grid supporting search, filtering (category, region, status), sorting, and pagination.

---

## 🛠️ How to Setup & Run

### Prerequisites
Make sure you have Python 3.x installed along with the required libraries:
```bash
pip install openpyxl requests pypdfium2 pdfplumber
```

### 1. Build the Dataset
To freshly compile the CSV and Excel formats from parsed OCR records:
```bash
python build_dataset.py
```

### 2. Launch the Visual Dashboard
To start a lightweight local web server and view the premium interactive dashboard:
```bash
python run_dashboard.py
```
Then, open your browser and navigate to:
👉 **[http://localhost:8000/sales_dashboard.html](http://localhost:8000/sales_dashboard.html)**

### 3. Run Everything at Once
To run the full pipeline in one command:
```bash
python run_all.py
```

---

## 📁 Repository Structure
* `sales_data.pdf` - Original scanned sales source file.
* `sales_data.xlsx` - Formatted production-ready Excel file.
* `sales_data.csv` - Clean raw CSV dataset.
* `sales_dashboard.html` - Interactive analytical visual web application.
* `build_dataset.py` - Core compilation script.
* `run_dashboard.py` - Light web-server and browser-launcher script.
* `run_all.py` - Complete automation script.
* `get_all_ocr.py` - Original OCR space processing logic.
* `inspect_pdf.py` - Preliminary table and layout inspection scripts.
