# Power BI Dashboard Setup Guide - Supply Chain Pilot

Follow these steps to build the dashboard using the exports I generated in `data/exports/`.

## 1. Import Data
1.  In Power BI Desktop, click **Get Data** > **Excel workbook**.
2.  Import these 3 files from `data/exports/`:
    *   `alertes_kpi.xlsx`
    *   `kpi_fournisseurs.xlsx`
    *   `ruptures_stock.xlsx`
3.  Click **Transform Data** and ensure column headers are correct, then click **Close & Apply**.

## 2. Dashboard Layout (Page 1: Executive Summary)

### **A. KPI Cards (The "Big Numbers")**
Create 4 **Card** visuals for the main metrics from `alertes_kpi`:
*   **OTIF**: Show `Value` where `KPI` is "OTIF (%)".
*   **Global Late Rate**: Show `Value` where `KPI` is "Global Late Rate (%)".
*   **Service Level**: Show `Value` where `KPI` is "Service Level (%)".
*   **Avg Delay**: Show `Value` where `KPI` is "Avg Delay (Days)".

**Pro Tip**: Use *Conditional Formatting* on the background or font color:
*   Red if Status = "ALERTE"
*   Orange if Status = "ATTENTION"
*   Green if Status = "OK"

### **B. Supplier Performance (Bar Chart)**
*   Use **Clustered Bar Chart**.
*   **Axis**: `category_name` (from `kpi_fournisseurs`).
*   **Values**: `delai_livraison_jours`.
*   **Title**: "Average Delay by Category".

### **C. Inventory Risk (Scatter Plot or Table)**
*   Use a **Table** visual for high-risk items from `ruptures_stock`.
*   **Columns**: `product_name`, `abc_class`, `safety_stock`, `avg_lead_time`.
*   **Filter**: Set a visual filter to show only `abc_class` = "A" (the most important products).

## 3. Advanced DAX Measures
To make your dashboard truly "Smart", add these measures:

```dax
// 1. Alert Icon for cards
Status Icon = 
SWITCH(
    SELECTEDVALUE(alertes_kpi[Status]),
    "OK", "✅",
    "ATTENTION", "⚠️",
    "ALERTE", "🚨",
    "❓"
)

// 2. Dynamic Title
Dashboard Title = "Supply Chain Pilot - " & FORMAT(TODAY(), "MMMM YYYY")

// 3. Safety Stock Warning
Stock Risk Level = 
IF(
    SUM(ruptures_stock[safety_stock]) > 100, 
    "High Capital Lockup", 
    "Optimal"
)
```

## 4. Visual Style & Polish
*   **Theme**: Go to the **View** tab and select the **"Solar"** or **"Innovate"** theme.
*   **Background**: Use a light grey background (`#F3F3F3`) to make the white cards stand out.
*   **Interactivity**: Ensure "Edit Interactions" is on so that clicking a slice in the ABC Pie Chart filters the Supplier Delay bar chart.

## 5. Final Step: The Showcase Screenshot
Once you are happy with the visuals:
1.  Take a high-quality screenshot.
2.  Save it as `reports/figures/dashboard.png`.
3.  This image will automatically appear in your main project README!

