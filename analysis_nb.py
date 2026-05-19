import nbformat as nbf
import os

nb = nbf.v4.new_notebook()

# Cell 1: Intro
nb['cells'].append(nbf.v4.new_markdown_cell('# Supplier Delay Analysis\nNow that we have clean data, I want to dig into where the delays are actually coming from. Is it specific categories? Specific regions? Or just general logistics issues?'))

# Cell 2: Imports
nb['cells'].append(nbf.v4.new_code_cell('import pandas as pd\nimport matplotlib.pyplot as plt\nimport seaborn as sns\n\n# Standard setup\n%matplotlib inline\nsns.set_theme(style="whitegrid")\n\ndf = pd.read_csv("../data/processed/supply_chain_clean.csv")\ndf["order_date_dateorders"] = pd.to_datetime(df["order_date_dateorders"])'))

# Cell 3: Delay by Category
nb['cells'].append(nbf.v4.new_markdown_cell('First, let\'s look at which categories have the worst delays. Some products might be harder to ship than others.'))
nb['cells'].append(nbf.v4.new_code_cell('category_delay = df.groupby("category_name")["delai_livraison_jours"].mean().sort_values(ascending=False)\n\nplt.figure(figsize=(10, 12))\ncategory_delay.plot(kind="barh", color="salmon")\nplt.title("Average Delay by Product Category (Days)")\nplt.xlabel("Days")\nplt.ylabel("Category")\nplt.show()'))

# Cell 4: Late delivery % by Market
nb['cells'].append(nbf.v4.new_markdown_cell('Is it a regional thing? Let\'s check the late delivery percentage by market.'))
nb['cells'].append(nbf.v4.new_code_cell('market_late = df.groupby("market")["en_retard"].mean() * 100\nmarket_late = market_late.sort_values(ascending=False)\n\nsns.barplot(x=market_late.values, y=market_late.index, palette="viridis")\nplt.title("% of Late Deliveries by Market")\nplt.xlabel("Percentage (%)")\nplt.show()'))

# Cell 5: Delay Distribution
nb['cells'].append(nbf.v4.new_markdown_cell('Most deliveries seem to have a specific delay pattern. Let\'s see the distribution of the delay days.'))
nb['cells'].append(nbf.v4.new_code_cell('plt.figure(figsize=(10, 6))\nsns.histplot(df["delai_livraison_jours"], bins=30, kde=True, color="skyblue")\nplt.title("Distribution of Delivery Delays")\nplt.xlabel("Days (Positive = Late, Negative = Early)")\nplt.axvline(0, color="red", linestyle="--", label="On Time")\nplt.legend()\nplt.show()'))

# Cell 6: Top 5 Worst Categories
nb['cells'].append(nbf.v4.new_markdown_cell('Summary of the top 5 worst performing categories in terms of delays.'))
nb['cells'].append(nbf.v4.new_code_cell('print("Top 5 Categories with highest average delay:")\nprint(category_delay.head(5))'))

# Save notebook
with open("notebooks/03_analyse_delais.ipynb", "w", encoding="utf-8") as f:
    nbf.write(nb, f)

print("Notebook 03_analyse_delais.ipynb created.")
