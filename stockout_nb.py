import nbformat as nbf
import os

nb = nbf.v4.new_notebook()

# Cell 1: Intro
nb['cells'].append(nbf.v4.new_markdown_cell('# Stockout and Inventory Analysis\nIn this phase, I am looking at stockouts and how delivery delays might be causing them. I will also classify products using ABC analysis and calculate a basic safety stock to help the supply chain team.'))

# Cell 2: Imports
nb['cells'].append(nbf.v4.new_code_cell('import pandas as pd\nimport numpy as np\nimport matplotlib.pyplot as plt\nimport seaborn as sns\n\n# Standard setup\n%matplotlib inline\nsns.set_theme(style="whitegrid")\n\ndf = pd.read_csv("../data/processed/supply_chain_clean.csv")'))

# Cell 3: Stockout Rate by Product
nb['cells'].append(nbf.v4.new_markdown_cell('Let\'s identify which products are most frequently out of stock or have delivery issues.'))
nb['cells'].append(nbf.v4.new_code_cell('product_late_rate = df.groupby("product_name")["en_retard"].mean().sort_values(ascending=False)\n\nprint("Top 10 Products with highest Late Delivery Rate:")\nprint(product_late_rate.head(10))'))

# Cell 4: ABC Analysis
nb['cells'].append(nbf.v4.new_markdown_cell('ABC Analysis: Classifying products by their total sales value. \n- A: Top 80% of revenue\n- B: Next 15%\n- C: Bottom 5%'))
nb['cells'].append(nbf.v4.new_code_cell('# Calculate total sales per product\nabc_df = df.groupby("product_name")["sales"].sum().sort_values(ascending=False).reset_index()\nabc_df["cum_sales"] = abc_df["sales"].cumsum()\nabc_df["cum_perc"] = 100 * abc_df["cum_sales"] / abc_df["sales"].sum()\n\ndef classify_abc(perc):\n    if perc <= 80:\n        return "A"\n    elif perc <= 95:\n        return "B"\n    else:\n        return "C"\n\nabc_df["abc_class"] = abc_df["cum_perc"].apply(classify_abc)\n\nprint("ABC Classification Summary:")\nprint(abc_df["abc_class"].value_counts())\n\nplt.figure(figsize=(8, 5))\nsns.countplot(x="abc_class", data=abc_df, palette="muted", order=["A", "B", "C"])\nplt.title("Number of Products by ABC Class")\nplt.show()'))

# Cell 5: Safety Stock Calculation (Simple version)
nb['cells'].append(nbf.v4.new_markdown_cell('Calculating Safety Stock. \nFormula: Safety Stock = Z * std_dev_demand * sqrt(avg_lead_time)\nUsing Z=1.65 for a 95% service level.'))
nb['cells'].append(nbf.v4.new_code_cell('Z = 1.65\n\n# Group by product to get demand variance and lead time stats\ninventory_stats = df.groupby("product_name").agg({\n    "sales": ["mean", "std"],\n    "days_for_shipping_real": "mean"\n}).reset_index()\n\ninventory_stats.columns = ["product_name", "avg_demand", "std_demand", "avg_lead_time"]\ninventory_stats["std_demand"] = inventory_stats["std_demand"].fillna(0)\n\n# Calculate Safety Stock\ninventory_stats["safety_stock"] = Z * inventory_stats["std_demand"] * np.sqrt(inventory_stats["avg_lead_time"])\n\nprint("Top 5 Products by Recommended Safety Stock:")\nprint(inventory_stats.sort_values("safety_stock", ascending=False).head())\n\n# Export to Excel\ninventory_stats.to_excel("../data/exports/ruptures_stock.xlsx", index=False)'))

# Save notebook
with open("notebooks/04_ruptures_stock.ipynb", "w", encoding="utf-8") as f:
    nbf.write(nb, f)

print("Notebook 04_ruptures_stock.ipynb created.")
