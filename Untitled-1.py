#zpppppip install pandas

import pandas as pd

# Load the Excel file
file_path = "01 Call-Center-Dataset.xlsx"  # Update with the correct file path
xls = pd.ExcelFile(file_path)

# Check sheet names
print(xls.sheet_names)

# Load data from the first sheet
df = pd.read_excel(xls, sheet_name=xls.sheet_names[0])

# Display the first few rows
df.head()
