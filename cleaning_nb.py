import nbformat as nbf
import os

nb = nbf.v4.new_notebook()

# Cell 1: Intro
nb['cells'].append(nbf.v4.new_markdown_cell('# Data Cleaning and Transformation\nNow that we have explored the data, it is time to clean it up. I will standardize the columns, handle dates, and create the features needed for our supply chain analysis.'))

# Cell 2: Imports
nb['cells'].append(nbf.v4.new_code_cell('import pandas as pd\nimport sys\nos.chdir("..") # Go to project root\nsys.path.append("src")\nfrom cleaning import clean_column_names'))

# Cell 3: Loading and Initial Cleaning
nb['cells'].append(nbf.v4.new_markdown_cell('Loading the raw data again and applying our snake_case name standardization.'))
nb['cells'].append(nbf.v4.new_code_cell('df = pd.read_csv("data/raw/DataCoSupplyChainDataset.csv", encoding="ISO-8859-1")\ndf = clean_column_names(df)\nprint(f"Columns standardized. New names sample: {df.columns[:5].tolist()}")'))

# Cell 4: Feature Engineering
nb['cells'].append(nbf.v4.new_markdown_cell('Converting dates and calculating the actual delay. This is the heart of our analysis.'))
nb['cells'].append(nbf.v4.new_code_cell('df["order_date_dateorders"] = pd.to_datetime(df["order_date_dateorders"])\ndf["shipping_date_dateorders"] = pd.to_datetime(df["shipping_date_dateorders"])\n\n# Calculate delay\ndf["delai_livraison_jours"] = df["days_for_shipping_real"] - df["days_for_shipment_scheduled"]\ndf["en_retard"] = df["delai_livraison_jours"] > 0\n\nprint("Calculated delay and late status.")\ndf[["days_for_shipping_real", "days_for_shipment_scheduled", "delai_livraison_jours", "en_retard"]].head()'))

# Cell 5: Exporting
nb['cells'].append(nbf.v4.new_markdown_cell('Saving the cleaned version to the processed folder. This file will be the base for all upcoming analysis notebooks.'))
nb['cells'].append(nbf.v4.new_code_cell('df.to_csv("data/processed/supply_chain_clean.csv", index=False)\nprint("Cleaned data exported to data/processed/supply_chain_clean.csv")'))

# Save notebook
with open("notebooks/02_cleaning.ipynb", "w", encoding="utf-8") as f:
    nbf.write(nb, f)

print("Notebook 02_cleaning.ipynb created.")
