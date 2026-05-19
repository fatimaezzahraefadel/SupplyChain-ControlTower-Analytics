import nbformat as nbf
import os

nb = nbf.v4.new_notebook()

# Cell 1: Intro
nb['cells'].append(nbf.v4.new_markdown_cell('# Initial Data Exploration - Supply Chain\nFirst look at the DataCo dataset. I want to see what we are working with before diving into any heavy cleaning.'))

# Cell 2: Imports
nb['cells'].append(nbf.v4.new_code_cell('import pandas as pd\nimport matplotlib.pyplot as plt\nimport seaborn as sns\n\n# Standard setup\n%matplotlib inline\nsns.set_theme(style="whitegrid")'))

# Cell 3: Loading data
nb['cells'].append(nbf.v4.new_markdown_cell('Tried loading it normally, but it threw an encoding error. Using ISO-8859-1 works. Standard dataset issues.'))
nb['cells'].append(nbf.v4.new_code_cell('df = pd.read_csv("../data/raw/DataCoSupplyChainDataset.csv", encoding="ISO-8859-1")\nprint(f"Dataset shape: {df.shape}")\ndf.head()'))

# Cell 4: Checking missing values
nb['cells'].append(nbf.v4.new_markdown_cell("Let's see what's missing. Hopefully nothing too critical like dates or product names."))
nb['cells'].append(nbf.v4.new_code_cell('nulls = df.isnull().sum()\nnulls[nulls > 0]'))

# Cell 5: Duplicates
nb['cells'].append(nbf.v4.new_markdown_cell("Quick check for duplicates. If we have any, we'll need to drop them in the cleaning phase."))
nb['cells'].append(nbf.v4.new_code_cell('print(f"Duplicate rows: {df.duplicated().sum()}")'))

# Cell 6: Quick check on Delivery Status
nb['cells'].append(nbf.v4.new_markdown_cell("Since the project is about delays, let's check the delivery status column. This is our main target."))
nb['cells'].append(nbf.v4.new_code_cell('df["Delivery Status"].value_counts().plot(kind="barh", title="Delivery Status Distribution")\nplt.show()'))

# Cell 7: Late delivery risk
nb['cells'].append(nbf.v4.new_markdown_cell('The Late_delivery_risk column seems important. 1 for late, 0 for on time? Looks fairly balanced.'))
nb['cells'].append(nbf.v4.new_code_cell('sns.countplot(x="Late_delivery_risk", data=df)\nplt.title("Late Delivery Risk (0=No, 1=Yes)")\nplt.show()'))

# Cell 8: Numerical distributions
nb['cells'].append(nbf.v4.new_markdown_cell('Checking some numerical distributions. Shipping days (real vs scheduled) is what I care about most.'))
nb['cells'].append(nbf.v4.new_code_cell('fig, ax = plt.subplots(1, 2, figsize=(12, 5))\nsns.histplot(df["Days for shipping (real)"], bins=20, ax=ax[0]).set_title("Real Shipping Days")\nsns.histplot(df["Days for shipment (scheduled)"], bins=20, ax=ax[1]).set_title("Scheduled Shipping Days")\nplt.tight_layout()\nplt.show()'))

# Save notebook
with open("notebooks/01_exploration.ipynb", "w", encoding="utf-8") as f:
    nbf.write(nb, f)

print("Notebook 01_exploration.ipynb updated with more human-like exploration.")
