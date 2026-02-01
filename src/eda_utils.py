"""
Helper functions and utilities for EDA
"""
import pandas as pd
import numpy as np
from datetime import datetime

def load_enriched_data():
    """Load the enriched dataset and impact links"""
    df = pd.read_csv('../data/processed/ethiopia_fi_enriched_data.csv')
    df_impact = pd.read_csv('../data/processed/impact_links_enriched.csv')
    
    # Parse dates
    df['observation_date'] = pd.to_datetime(df['observation_date'])
    
    return df, df_impact

def get_observations(df):
    """Filter for observations only"""
    return df[df['record_type'] == 'observation'].copy()

def get_events(df):
    """Filter for events only"""
    return df[df['record_type'] == 'event'].copy()

def calculate_growth_rate(df, indicator_code, date_col='observation_date'):
    """Calculate growth rates between consecutive periods"""
    indicator_data = df[df['indicator_code'] == indicator_code].sort_values(date_col)
    
    if len(indicator_data) < 2:
        return None
    
    indicator_data['growth_rate'] = indicator_data['value_numeric'].pct_change() * 100
    indicator_data['abs_change'] = indicator_data['value_numeric'].diff()
    
    return indicator_data

def get_pillar_data(df, pillar_name):
    """Get all observations for a specific pillar"""
    obs = get_observations(df)
    return obs[obs['pillar'] == pillar_name].copy()
