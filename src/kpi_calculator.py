import pandas as pd

def calculate_kpis(df):
    """Calculate high-level supply chain KPIs."""
    
    # 1. OTIF (On-Time In-Full) - Simplified as On-Time for this dataset
    otif = (df['en_retard'] == False).mean() * 100
    
    # 2. Service Level (Orders not canceled or suspected fraud)
    # Let's check 'order_status' for this
    valid_orders = df[~df['order_status'].isin(['CANCELED', 'SUSPECTED_FRAUD'])]
    service_level = (len(valid_orders) / len(df)) * 100
    
    # 3. Average Delay (only for late orders)
    avg_delay = df[df['en_retard'] == True]['delai_livraison_jours'].mean()
    
    # 4. Global Late Rate
    late_rate = df['en_retard'].mean() * 100
    
    return {
        'OTIF (%)': otif,
        'Service Level (%)': service_level,
        'Avg Delay (Days)': avg_delay,
        'Global Late Rate (%)': late_rate
    }

def generate_alerts(kpis):
    """Generate alerts based on KPI thresholds."""
    alerts = []
    
    # Thresholds
    thresholds = {
        'OTIF (%)': 85.0,
        'Service Level (%)': 90.0,
        'Avg Delay (Days)': 5.0,
        'Global Late Rate (%)': 10.0
    }
    
    for kpi, value in kpis.items():
        status = "OK"
        if kpi == 'Avg Delay (Days)' or kpi == 'Global Late Rate (%)':
            if value > thresholds[kpi]:
                status = "ALERTE"
            elif value > thresholds[kpi] * 0.8:
                status = "ATTENTION"
        else:
            if value < thresholds[kpi]:
                status = "ALERTE"
            elif value < thresholds[kpi] * 1.1: # Close to threshold
                status = "ATTENTION"
                
        alerts.append({
            'KPI': kpi,
            'Value': round(value, 2),
            'Threshold': thresholds[kpi],
            'Status': status
        })
    
    return pd.DataFrame(alerts)

if __name__ == "__main__":
    df = pd.read_csv('data/processed/supply_chain_clean.csv')
    
    # Calculate
    kpis = calculate_kpis(df)
    alerts_df = generate_alerts(kpis)
    
    # Export
    print("Exporting KPI alerts to data/exports/alertes_kpi.xlsx...")
    alerts_df.to_excel('data/exports/alertes_kpi.xlsx', index=False)
    print("KPI calculation complete.")
    print(alerts_df)
