import pandas as pd
import re

# 1. Our 'Standard' mapping dictionary
COLUMN_MAP = {
    "mpn": ["mpn", "mfg part", "manufacturer part", "part number", "item code"],
    "qty": ["qty", "quantity", "count", "amount"],
    "designator": ["designator", "ref des", "reference", "unit"]
}

def identify_columns(df):
    headers = df.columns.tolist()
    mapping = {}

    for header in headers:
        clean_header = str(header).lower().strip()
        for field, keywords in COLUMN_MAP.items():
            if any(kw in clean_header for kw in keywords):
                # We store the 'Old Name' as the value and 'Standard Name' as the key
                mapping[header] = field 
                
    return mapping

def process_and_save(input_file, output_file):
    # Load the messy BOM
    df = pd.read_excel(input_file)
    
    # Identify which column is which
    mapping = identify_columns(df)
    
    # 2. The Logic: Rename columns and keep ONLY what we identified
    # This ignores 'trash' columns like 'Internal Notes' or 'Weight'
    df_standardized = df.rename(columns=mapping)
    
    # We only keep the columns that match our standard keys
    standard_columns = list(COLUMN_MAP.keys())
    # We check which of our standard columns were actually found
    columns_to_keep = [col for col in standard_columns if col in df_standardized.columns]
    
    final_df = df_standardized[columns_to_keep]
    
    # 3. Save the clean version
    final_df.to_excel(output_file, index=False)
    print(f"✅ Success! Cleaned BOM saved as: {output_file}")
    print("--- Preview of standardized data ---")
    print(final_df.head())

if __name__ == "__main__":
    process_and_save("test_bom.xlsx", "standardized_bom.xlsx")