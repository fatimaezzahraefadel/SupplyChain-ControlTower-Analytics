import pytest
import pandas as pd
import numpy as np
import sys
import os

# Add src to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))
from kpi_calculator import calculate_kpis, generate_alerts

def test_calculate_kpis_logic():
    """Test KPI calculations with a small synthetic dataset."""
    data = {
        'en_retard': [True, False, False, False], # 25% late, 75% OTIF
        'order_status': ['COMPLETE', 'COMPLETE', 'CANCELED', 'COMPLETE'], # 1/4 invalid
        'delai_livraison_jours': [10, 0, 0, 0]
    }
    df = pd.DataFrame(data)
    
    kpis = calculate_kpis(df)
    
    assert kpis['OTIF (%)'] == 75.0
    assert kpis['Service Level (%)'] == 75.0
    assert kpis['Avg Delay (Days)'] == 10.0
    assert kpis['Global Late Rate (%)'] == 25.0

def test_generate_alerts_status():
    """Test if alerts correctly identify 'ALERTE' status."""
    kpis = {
        'OTIF (%)': 50.0, # Should be ALERTE (< 85)
        'Service Level (%)': 95.0, # Should be OK (> 90)
        'Avg Delay (Days)': 10.0, # Should be ALERTE (> 5)
        'Global Late Rate (%)': 60.0 # Should be ALERTE (> 10)
    }
    
    alerts_df = generate_alerts(kpis)
    
    # Check OTIF
    otif_status = alerts_df[alerts_df['KPI'] == 'OTIF (%)']['Status'].values[0]
    assert otif_status == "ALERTE"
    
    # Check Service Level
    sl_status = alerts_df[alerts_df['KPI'] == 'Service Level (%)']['Status'].values[0]
    assert sl_status == "OK" or sl_status == "ATTENTION"
