import os
import pandas as pd

def clean_excel_data(file_path):
    """
    Cleans raw Excel/CSV data by removing duplicates, 
    handling missing values, and formatting columns.
    """
    if not os.path.exists(file_path):
        print(f"Error: File {file_path} not found.")
        return None

    # Load Dataset
    df = pd.read_csv(file_path) if file_path.endswith('.csv') else pd.read_excel(file_path)
    
    # Data Cleaning Process
    df.drop_duplicates(inplace=True)
    df.fillna({'Notes': 'N/A'}, inplace=True)
    
    print("Data Cleaning Complete. Summary:")
    print(df.info())
    
    return df

if __name__ == "__main__":
    print("Automation script initialized successfully.")
