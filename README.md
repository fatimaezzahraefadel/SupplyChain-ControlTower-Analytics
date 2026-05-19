# Supply Chain Analytics Dashboard 🚀

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Status](https://img.shields.io/badge/Status-Completed-success.svg)]()

## 📝 Project Overview
This project demonstrates an end-to-end data analytics pipeline applied to Supply Chain Management. Using the **DataCo Smart Supply Chain** dataset, I built a system to track delivery delays, identify stockout risks, and calculate critical KPIs for operational decision-making.

The final output is an interactive **Power BI Dashboard** that simulates a "Control Tower" for supply chain managers.

![Supply Chain Dashboard](reports/figures/dashboard.png)

## 🛠️ Tech Stack
- **Data Engineering**: Python (`pandas`, `numpy`, `uv`)
- **Exploration & Analysis**: Jupyter Notebooks, `matplotlib`, `seaborn`
- **Testing**: `pytest`
- **Visualization**: Power BI Desktop
- **Project Management**: `PROJECT_PLAN.md` (Structured tracking)

## 📁 Project Structure
```
supply-chain-analytics/
├── data/
│   ├── raw/             # Raw dataset (Kaggle)
│   ├── processed/       # Standardized snake_case data
│   └── exports/         # Ready-to-use Excel files for Power BI
├── notebooks/           # Step-by-step analysis (Exploration to Safety Stock)
├── src/                 # Reusable cleaning and KPI modules
├── tests/               # Unit tests for KPI logic
├── powerbi/             # Dashboard documentation and setup guide
└── PROJECT_PLAN.md      # Detailed roadmap and status
```

## 📊 Key Insights & KPIs
- **OTIF (On-Time In-Full)**: Currently at **42.7%**, signaling a major need for logistics optimization.
- **Late Delivery Rate**: **57.3%** of orders face delays, primarily in specific product categories.
- **ABC Analysis**: Identified "Class A" products that generate 80% of revenue, ensuring they get priority safety stock.
- **Safety Stock**: Automated calculation based on lead time variability and demand standard deviation.

## 🚀 How to Run
1. **Setup**:
   ```bash
   uv sync
   ```
2. **Run Pipeline**:
   ```bash
   uv run python src/cleaning.py
   # Then run notebooks/ in order
   uv run python src/kpi_calculator.py
   ```
3. **Test**:
   ```bash
   uv run pytest tests/ -v
   ```

## 🛡️ License
Distributed under the MIT License. See `LICENSE` for more information.

---
*Developed as a professional portfolio project - May 2026*
