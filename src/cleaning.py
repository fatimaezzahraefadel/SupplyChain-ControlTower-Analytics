import pandas as pd
import numpy as np

def clean_column_names(df):
    """Standardize column names to snake_case without special characters."""
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(' ', '_')
        .str.replace('(', '')
        .str.replace(')', '')
        .str.replace('-', '_')
    )
    return df

def process_supply_chain_data(input_path, output_path):
    """Main cleaning pipeline."""
    print(f"Loading data from {input_path}...")
    df = pd.read_csv(input_path, encoding='ISO-8859-1')
    
    # 1. Clean column names
    df = clean_column_names(df)
    
    # 2. Date conversions
    date_cols = ['order_date_dateorders', 'shipping_date_dateorders']
    for col in date_cols:
        df[col] = pd.to_datetime(df[col])
    
    # 3. Handle missing values
    # For this dataset, we'll drop columns with too many nulls that aren't useful
    # and fill others if needed.
    critical_cols = ['days_for_shipping_real', 'days_for_shipment_scheduled', 'delivery_status']
    df = df.dropna(subset=critical_cols)
    
    # 4. Create derived features
    # Delay in days
    df['delai_livraison_jours'] = df['days_for_shipping_real'] - df['days_for_shipment_scheduled']
    
    # Boolean for late delivery
    df['en_retard'] = df['delai_livraison_jours'] > 0
    
    # 5. Export cleaned data
    print(f"Exporting cleaned data to {output_path}...")
    df.to_csv(output_path, index=False)
    print("Cleaning complete.")
    return df

if __name__ == "__main__":
    process_supply_chain_data(
        'data/raw/DataCoSupplyChainDataset.csv',
        'data/processed/supply_chain_clean.csv'
    )
