import pandas as pd
import os

def process_data(input_path, output_path):
    # Read Excel file
    df = pd.read_excel(input_path)
    
    # Clean column names
    # Remove trailing spaces
    df.columns = df.columns.str.strip()
    
    # Rename columns for standardization
    rename_map = {
        'DILIST_ID': 'DILIst_ID',
        'CompoundName': 'Compound_Name',
        'DILIst Classification': 'DILIst_Classification',
        'Routs of Administration': 'Route_of_Administration'
    }
    df = df.rename(columns=rename_map)
    
    # Ensure ID is string or int consistently? It looks like int.
    # Compound_Name to lower case? The example showed 'mercaptopurine' (lowercase).
    # I'll keep the case as in the file but maybe strip whitespace.
    df['Compound_Name'] = df['Compound_Name'].astype(str).str.strip()
    
    # Create brick directory
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    # Save to parquet
    df.to_parquet(output_path, index=False)
    print(f"Saved processed data to {output_path}")
    print(f"Shape: {df.shape}")

if __name__ == "__main__":
    input_path = "download/DILIst_Supplementary_Table.xlsx"
    output_path = "brick/fda_dilist.parquet"
    process_data(input_path, output_path)
