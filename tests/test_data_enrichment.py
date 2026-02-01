"""
Basic unit tests for data enrichment
"""
import pytest
import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / 'data'

def test_enriched_data_exists():
    """Test that enriched data files exist"""
    assert (DATA_DIR / 'processed' / 'ethiopia_fi_enriched_data.csv').exists()
    assert (DATA_DIR / 'processed' / 'impact_links_enriched.csv').exists()

def test_enriched_data_structure():
    """Test that enriched data has correct structure"""
    df = pd.read_csv(DATA_DIR / 'processed' / 'ethiopia_fi_enriched_data.csv')
    
    # Check required columns exist
    required_cols = ['record_id', 'record_type', 'pillar', 'indicator', 
                     'value_numeric', 'observation_date', 'confidence']
    for col in required_cols:
        assert col in df.columns, f"Missing column: {col}"
    
    # Check record types
    valid_types = ['observation', 'event', 'target']
    assert df['record_type'].isin(valid_types + [None]).all()
    
def test_enrichment_increased_records():
    """Test that enrichment added records"""
    df_original = pd.read_csv(DATA_DIR / 'raw' / 'ethiopia_fi_unified_data.csv')
    df_enriched = pd.read_csv(DATA_DIR / 'processed' / 'ethiopia_fi_enriched_data.csv')
    
    assert len(df_enriched) > len(df_original), "Enriched data should have more records"
    
def test_no_duplicate_record_ids():
    """Test that record_ids are unique"""
    df = pd.read_csv(DATA_DIR / 'processed' / 'ethiopia_fi_enriched_data.csv')
    
    # Remove NaN record_ids
    df_with_ids = df[df['record_id'].notna()]
    
    assert df_with_ids['record_id'].nunique() == len(df_with_ids), \
        "Duplicate record_ids found"

def test_observations_have_pillar():
    """Test that all observations have a pillar assigned"""
    df = pd.read_csv(DATA_DIR / 'processed' / 'ethiopia_fi_enriched_data.csv')
    observations = df[df['record_type'] == 'observation']
    
    assert observations['pillar'].notna().all(), \
        "All observations must have a pillar"

def test_events_have_no_pillar():
    """Test that events do not have pillar (design principle)"""
    df = pd.read_csv(DATA_DIR / 'processed' / 'ethiopia_fi_enriched_data.csv')
    events = df[df['record_type'] == 'event']
    
    # Events should have null/NaN pillar
    assert events['pillar'].isna().all() or (events['pillar'] == '').all(), \
        "Events should not have pillar assigned (design principle)"

def test_impact_links_structure():
    """Test impact links have required fields"""
    df = pd.read_csv(DATA_DIR / 'processed' / 'impact_links_enriched.csv')
    
    required_cols = ['record_id', 'parent_id', 'pillar', 'impact_direction', 
                     'impact_magnitude', 'lag_months', 'evidence_basis']
    for col in required_cols:
        assert col in df.columns, f"Missing column in impact_links: {col}"
