# SupplyChain Pulse AI - Universal BOM Parser 📋

This is the first module of an agentic AI system designed to solve electrical engineering supply chain challenges. This parser standardizes messy Bill of Materials (BOM) files into a machine-readable format.

## 🚀 Features
- **File Ingestion:** Supports `.xlsx` and `.csv` files using Pandas.
- **Pattern Recognition:** Uses fuzzy keyword matching to identify critical columns (MPN, Qty, Designator).
- **Data Standardization:** Discards "noise" and exports a clean, standardized Excel file.
- **Virtual Environment:** Isolated setup for dependency management.

## 🛠️ Tech Stack
- **Python 3.x**
- **Pandas**: Data manipulation
- **Openpyxl**: Excel integration
- **Regex**: Pattern matching logic

## 📂 Project Structure
- `parser.py`: The core logic for identifying and cleaning BOM data.
- `create_dummy.py`: Utility script to generate test data.
- `test_bom.xlsx`: Example messy input file.

## 🏗️ Setup
1. Create a virtual environment: `python -m venv .venv`
2. Activate it: `.venv\Scripts\activate` (Windows)
3. Install dependencies: `pip install pandas openpyxl`
4. Run the parser: `python parser.py`
