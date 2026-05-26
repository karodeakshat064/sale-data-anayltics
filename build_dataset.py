import os
import openpyxl

data = [
    # Page 1
    {"order_id": 1001, "customer_id": "C001", "order_date": "1/5/2024", "product": "Laptop", "category": "Electronics", "quantity": 2, "price_per_unit": 50000, "region": "North", "delivery_status": "Delivered"},
    {"order_id": 1002, "customer_id": "C002", "order_date": "1/7/2024", "product": "Smartphone", "category": "Electronics", "quantity": 1, "price_per_unit": 30000, "region": "South", "delivery_status": "Delivered"},
    {"order_id": 1003, "customer_id": "C001", "order_date": "1/10/2024", "product": "Tablet", "category": "Electronics", "quantity": 3, "price_per_unit": 20000, "region": "East", "delivery_status": "Pending"},
    {"order_id": 1004, "customer_id": "C003", "order_date": "2/2/2024", "product": "Desk", "category": "Furniture", "quantity": 1, "price_per_unit": 15000, "region": "West", "delivery_status": "Delivered"},
    {"order_id": 1005, "customer_id": "C004", "order_date": "2/5/2024", "product": "Chair", "category": "Furniture", "quantity": 4, "price_per_unit": 5000, "region": "North", "delivery_status": "Delivered"},
    {"order_id": 1006, "customer_id": "C002", "order_date": "2/7/2024", "product": "Monitor", "category": "Electronics", "quantity": 2, "price_per_unit": 12000, "region": "South", "delivery_status": "Cancelled"},
    {"order_id": 1007, "customer_id": "C005", "order_date": "3/1/2024", "product": "Laptop", "category": "Electronics", "quantity": 1, "price_per_unit": 52000, "region": "East", "delivery_status": "Delivered"},
    {"order_id": 1008, "customer_id": "C004", "order_date": "3/5/2024", "product": "Sofa", "category": "Furniture", "quantity": 1, "price_per_unit": 35000, "region": "West", "delivery_status": "Delivered"},
    {"order_id": 1009, "customer_id": "C003", "order_date": "3/10/2024", "product": "Tablet", "category": "Electronics", "quantity": 2, "price_per_unit": 22000, "region": "North", "delivery_status": "Pending"},
    {"order_id": 1010, "customer_id": "C005", "order_date": "3/15/2024", "product": "Smartphone", "category": "Electronics", "quantity": 3, "price_per_unit": 31000, "region": "South", "delivery_status": "Delivered"},
    
    # Page 2
    {"order_id": 1011, "customer_id": "C006", "order_date": "4/1/2024", "product": "Headphones", "category": "Electronics", "quantity": 5, "price_per_unit": 4000, "region": "North", "delivery_status": "Delivered"},
    {"order_id": 1012, "customer_id": "C007", "order_date": "4/2/2024", "product": "Chair", "category": "Furniture", "quantity": 6, "price_per_unit": 6000, "region": "East", "delivery_status": "Cancelled"},
    {"order_id": 1013, "customer_id": "C008", "order_date": "4/5/2024", "product": "Smartwatch", "category": "Electronics", "quantity": 2, "price_per_unit": 15000, "region": "South", "delivery_status": "Delivered"},
    {"order_id": 1014, "customer_id": "C009", "order_date": "4/7/2024", "product": "Laptop", "category": "Electronics", "quantity": 1, "price_per_unit": 55000, "region": "West", "delivery_status": "Delivered"},
    {"order_id": 1015, "customer_id": "C010", "order_date": "4/9/2024", "product": "Desk", "category": "Furniture", "quantity": 3, "price_per_unit": 14000, "region": "North", "delivery_status": "Delivered"},
    {"order_id": 1016, "customer_id": "C011", "order_date": "4/11/2024", "product": "Tablet", "category": "Electronics", "quantity": 4, "price_per_unit": 21000, "region": "East", "delivery_status": "Pending"},
    {"order_id": 1017, "customer_id": "C012", "order_date": "5/1/2024", "product": "Smartphone", "category": "Electronics", "quantity": 2, "price_per_unit": 32000, "region": "North", "delivery_status": "Delivered"},
    {"order_id": 1018, "customer_id": "C013", "order_date": "5/3/2024", "product": "Sofa", "category": "Furniture", "quantity": 1, "price_per_unit": 36000, "region": "South", "delivery_status": "Delivered"},
    {"order_id": 1019, "customer_id": "C014", "order_date": "5/5/2024", "product": "Monitor", "category": "Electronics", "quantity": 3, "price_per_unit": 12500, "region": "West", "delivery_status": "Cancelled"},
    {"order_id": 1020, "customer_id": "C015", "order_date": "5/7/2024", "product": "Laptop", "category": "Electronics", "quantity": 1, "price_per_unit": 53000, "region": "East", "delivery_status": "Delivered"},
    
    # Page 3
    {"order_id": 1021, "customer_id": "C001", "order_date": "5/9/2024", "product": "Smartwatch", "category": "Electronics", "quantity": 2, "price_per_unit": 14500, "region": "North", "delivery_status": "Delivered"},
    {"order_id": 1022, "customer_id": "C002", "order_date": "5/12/2024", "product": "Chair", "category": "Furniture", "quantity": 1, "price_per_unit": 5500, "region": "South", "delivery_status": "Delivered"},
    {"order_id": 1023, "customer_id": "C003", "order_date": "5/15/2024", "product": "Desk", "category": "Furniture", "quantity": 2, "price_per_unit": 16000, "region": "East", "delivery_status": "Delivered"},
    {"order_id": 1024, "customer_id": "C004", "order_date": "5/17/2024", "product": "Tablet", "category": "Electronics", "quantity": 1, "price_per_unit": 23000, "region": "West", "delivery_status": "Pending"},
    {"order_id": 1025, "customer_id": "C005", "order_date": "5/20/2024", "product": "Headphones", "category": "Electronics", "quantity": 3, "price_per_unit": 4200, "region": "North", "delivery_status": "Delivered"},
    {"order_id": 1026, "customer_id": "C006", "order_date": "6/1/2024", "product": "Smartphone", "category": "Electronics", "quantity": 1, "price_per_unit": 31000, "region": "South", "delivery_status": "Delivered"},
    {"order_id": 1027, "customer_id": "C007", "order_date": "6/3/2024", "product": "Sofa", "category": "Furniture", "quantity": 2, "price_per_unit": 37000, "region": "West", "delivery_status": "Delivered"},
    {"order_id": 1028, "customer_id": "C008", "order_date": "6/5/2024", "product": "Laptop", "category": "Electronics", "quantity": 2, "price_per_unit": 54000, "region": "East", "delivery_status": "Cancelled"},
    {"order_id": 1029, "customer_id": "C009", "order_date": "6/7/2024", "product": "Monitor", "category": "Electronics", "quantity": 4, "price_per_unit": 11800, "region": "North", "delivery_status": "Delivered"},
    {"order_id": 1030, "customer_id": "C010", "order_date": "6/9/2024", "product": "Tablet", "category": "Electronics", "quantity": 2, "price_per_unit": 22500, "region": "South", "delivery_status": "Delivered"},
    
    # Page 4
    {"order_id": 1031, "customer_id": "C011", "order_date": "6/11/2024", "product": "Smartwatch", "category": "Electronics", "quantity": 5, "price_per_unit": 15000, "region": "East", "delivery_status": "Delivered"},
    {"order_id": 1032, "customer_id": "C012", "order_date": "6/13/2024", "product": "Chair", "category": "Furniture", "quantity": 3, "price_per_unit": 5800, "region": "West", "delivery_status": "Delivered"},
    {"order_id": 1033, "customer_id": "C013", "order_date": "6/15/2024", "product": "Desk", "category": "Furniture", "quantity": 1, "price_per_unit": 15500, "region": "North", "delivery_status": "Pending"},
    {"order_id": 1034, "customer_id": "C014", "order_date": "6/17/2024", "product": "Headphones", "category": "Electronics", "quantity": 6, "price_per_unit": 3900, "region": "South", "delivery_status": "Delivered"},
    {"order_id": 1035, "customer_id": "C015", "order_date": "6/19/2024", "product": "Laptop", "category": "Electronics", "quantity": 1, "price_per_unit": 51000, "region": "East", "delivery_status": "Delivered"},
    {"order_id": 1036, "customer_id": "C001", "order_date": "7/1/2024", "product": "Tablet", "category": "Electronics", "quantity": 3, "price_per_unit": 21500, "region": "North", "delivery_status": "Delivered"},
    {"order_id": 1037, "customer_id": "C002", "order_date": "7/3/2024", "product": "Sofa", "category": "Furniture", "quantity": 1, "price_per_unit": 34000, "region": "West", "delivery_status": "Delivered"},
    {"order_id": 1038, "customer_id": "C003", "order_date": "7/5/2024", "product": "Smartphone", "category": "Electronics", "quantity": 2, "price_per_unit": 30500, "region": "South", "delivery_status": "Cancelled"},
    {"order_id": 1039, "customer_id": "C004", "order_date": "7/7/2024", "product": "Desk", "category": "Furniture", "quantity": 2, "price_per_unit": 15200, "region": "East", "delivery_status": "Delivered"},
    {"order_id": 1040, "customer_id": "C005", "order_date": "7/9/2024", "product": "Monitor", "category": "Electronics", "quantity": 3, "price_per_unit": 13000, "region": "North", "delivery_status": "Delivered"},
    
    # Page 5
    {"order_id": 1041, "customer_id": "C006", "order_date": "7/11/2024", "product": "Smartwatch", "category": "Electronics", "quantity": 2, "price_per_unit": 16200, "region": "South", "delivery_status": "Delivered"},
    {"order_id": 1042, "customer_id": "C007", "order_date": "7/13/2024", "product": "Laptop", "category": "Electronics", "quantity": 4, "price_per_unit": 52500, "region": "West", "delivery_status": "Delivered"},
    {"order_id": 1043, "customer_id": "C008", "order_date": "7/15/2024", "product": "Chair", "category": "Furniture", "quantity": 2, "price_per_unit": 5900, "region": "East", "delivery_status": "Pending"},
    {"order_id": 1044, "customer_id": "C009", "order_date": "7/17/2024", "product": "Tablet", "category": "Electronics", "quantity": 5, "price_per_unit": 24000, "region": "North", "delivery_status": "Delivered"},
    {"order_id": 1045, "customer_id": "C010", "order_date": "7/19/2024", "product": "Headphones", "category": "Electronics", "quantity": 1, "price_per_unit": 4100, "region": "South", "delivery_status": "Delivered"},
    {"order_id": 1046, "customer_id": "C011", "order_date": "7/21/2024", "product": "Sofa", "category": "Furniture", "quantity": 2, "price_per_unit": 35500, "region": "West", "delivery_status": "Delivered"},
    {"order_id": 1047, "customer_id": "C012", "order_date": "7/23/2024", "product": "Laptop", "category": "Electronics", "quantity": 1, "price_per_unit": 50500, "region": "East", "delivery_status": "Delivered"},
    {"order_id": 1048, "customer_id": "C013", "order_date": "7/25/2024", "product": "Tablet", "category": "Electronics", "quantity": 3, "price_per_unit": 21000, "region": "North", "delivery_status": "Cancelled"},
    {"order_id": 1049, "customer_id": "C014", "order_date": "7/27/2024", "product": "Monitor", "category": "Electronics", "quantity": 2, "price_per_unit": 12500, "region": "South", "delivery_status": "Delivered"}
]

# Calculate total sales
for row in data:
    row["total_sales"] = row["quantity"] * row["price_per_unit"]

# 1. Save to Excel using openpyxl
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Sales Transactions"

# Write headers
headers = ["Order ID", "Customer ID", "Order Date", "Product", "Category", "Quantity", "Price Per Unit", "Region", "Delivery Status", "Total Sales"]
ws.append(headers)

# Write data rows
for row in data:
    ws.append([
        row["order_id"],
        row["customer_id"],
        row["order_date"],
        row["product"],
        row["category"],
        row["quantity"],
        row["price_per_unit"],
        row["region"],
        row["delivery_status"],
        row["total_sales"]
    ])

# Apply simple styling (header styling)
header_font = openpyxl.styles.Font(name="Arial", size=11, bold=True, color="FFFFFF")
header_fill = openpyxl.styles.PatternFill(start_color="1F497D", end_color="1F497D", fill_type="solid")
for col_num in range(1, 11):
    cell = ws.cell(row=1, column=col_num)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = openpyxl.styles.Alignment(horizontal="center")

# Format columns
for r in range(2, len(data) + 2):
    # Format Currency for Price and Total Sales
    ws.cell(row=r, column=7).number_format = '"$"#,##0.00'
    ws.cell(row=r, column=10).number_format = '"$"#,##0.00'
    # Format integers for Qty and Order ID
    ws.cell(row=r, column=1).alignment = openpyxl.styles.Alignment(horizontal="center")
    ws.cell(row=r, column=6).alignment = openpyxl.styles.Alignment(horizontal="center")

# Save workbook
excel_path = "sales_data.xlsx"
wb.save(excel_path)
print(f"Excel file successfully saved to {excel_path}!")

# 2. Save to CSV
import csv
csv_path = "sales_data.csv"
with open(csv_path, 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=list(data[0].keys()))
    writer.writeheader()
    writer.writerows(data)
print(f"CSV file successfully saved to {csv_path}!")
