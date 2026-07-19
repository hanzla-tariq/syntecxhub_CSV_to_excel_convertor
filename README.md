# 📊 CSV to Excel Converter

A simple and efficient **Python utility** that converts a CSV file into an Excel workbook while performing basic data cleaning. The program automatically handles missing values, normalizes column names, attempts to parse date columns, and saves the cleaned data as an Excel (`.xlsx`) file.

---

## ✨ Features

- 🔄 Convert CSV files to Excel format (`.xlsx`)
- 🧹 Automatic data cleaning
- 📝 Normalize column names
- 📊 Fill missing numeric values with the column mean
- 📄 Fill missing text values with `"Unknown"`
- 📅 Attempt automatic date parsing
- 📂 Automatic input file validation
- 📋 Detailed logging for every step
- ⚠️ Error handling for missing files and conversion issues

---

## 📋 Requirements

- 🐍 Python 3.x

### Required Python Libraries

Install the required packages using:

```bash
pip install pandas openpyxl
```

---

## 🚀 How to Run

1. Make sure **Python 3** is installed on your system.
2. Install the required libraries.
3. Place your CSV file in the project folder and name it:

```text
data.csv
```

4. Open a terminal or command prompt.
5. Navigate to the project folder.
6. Run the program:

```bash
python csv_to_excel_converter.py
```

> **Note:** If your system uses `python3` instead of `python`, run:

```bash
python3 csv_to_excel_converter.py
```

---

## 📂 Input & Output

### 📥 Input

```text
data.csv
```

### 📤 Output

```text
output.xlsx
```

The converted Excel file will be created in the same project directory.

---

## 🧹 Data Cleaning Performed

Before exporting to Excel, the program automatically:

- ✅ Removes leading and trailing spaces from column names
- 🔤 Converts column names to lowercase
- 🔗 Replaces spaces with underscores (`_`)
- 📊 Replaces missing numeric values with the column mean
- 📄 Replaces missing text values with `"Unknown"`
- 📅 Attempts to convert date columns into datetime format

---

## 💻 Example

### Input (`data.csv`)

| Name | Age | City |
|------|----:|------|
| Ali | 20 | Lahore |
| Ahmed | | Karachi |
| Sara | 22 | |

### Output (`output.xlsx`)

| name | age | city |
|------|----:|------|
| Ali | 20 | Lahore |
| Ahmed | 21 | Karachi |
| Sara | 22 | Unknown |

---

## 📁 Project Structure

```text
CSV-to-Excel-Converter/
│
├── csv_to_excel_converter.py
├── data.csv
├── output.xlsx
└── README.md
```

---

## ⚙️ Functions

| Function | Purpose |
|----------|---------|
| `clean_data()` | 🧹 Cleans and prepares the data before conversion |
| `convert_csv_to_excel()` | 🔄 Reads the CSV file, processes the data, and exports it as an Excel workbook |

---

## 🛡️ Error Handling

The application safely handles:

- ⚠️ Missing input file
- 📄 Invalid CSV format
- ❌ Conversion failures
- 📋 Detailed logging for troubleshooting

---

## 📦 Technologies Used

- 🐍 Python
- 📊 Pandas
- 📗 OpenPyXL
- 📝 Logging Module
- 📂 OS Module

---

## 🚀 Future Improvements

- 📂 File picker for selecting input files
- 📑 Support for multiple CSV files
- 🎨 Excel formatting (colors, fonts, borders)
- 📊 Charts and pivot tables
- 🔍 Duplicate record removal
- 🖥️ Graphical User Interface (GUI)
- 🌐 Web-based converter using Flask

---

## 👨‍💻 Author

**Muhammad Hanzla**

---

⭐ If you found this project useful, consider giving it a **star** on GitHub!
