"""
Data Enrichment Script
Adds enriched records to the Ethiopia FI unified dataset based on research
"""

import pandas as pd
from datetime import datetime

# Load existing data
df_main = pd.read_csv('../data/raw/ethiopia_fi_unified_data.csv')
df_impact = pd.read_csv('../data/raw/impact_links.csv')

print(f"Original main data: {len(df_main)} records")
print(f"Original impact links: {len(df_impact)} records")

# Define new observations
new_observations = [
    # Gender disaggregation - Findex 2021
    {
        'record_id': 'OBS_031', 'record_type': 'observation', 'category': None,
        'pillar': 'ACCESS', 'indicator': 'Account ownership rate (male)',
        'indicator_code': 'ACC_OWNERSHIP_MALE', 'indicator_direction': 'higher_better',
        'value_numeric': 56.0, 'value_text': None, 'value_type': 'percentage',
        'unit': '%', 'observation_date': '2021-06-01', 'period_start': '2020-07-01',
        'period_end': '2021-06-30', 'gender': 'male', 'location': 'national',
        'source_type': 'survey', 'source_name': 'Global Findex 2021', 
        'source_url': 'https://www.worldbank.org/en/publication/globalfindex',
        'confidence': 'high', 'relationship_type': None, 'impact_direction': None,
        'impact_magnitude': None, 'impact_estimate': None, 'lag_months': None,
        'evidence_basis': None, 'comparable_country': None,
        'collected_by': 'AI Assistant', 'collection_date': '2026-02-01',
        'original_text': '56% of men owned accounts compared to only 36% of women in 2021',
        'notes': 'Findex 2021 gender disaggregation for Ethiopia'
    },
    {
        'record_id': 'OBS_032', 'record_type': 'observation', 'category': None,
        'pillar': 'ACCESS', 'indicator': 'Account ownership rate (female)',
        'indicator_code': 'ACC_OWNERSHIP_FEMALE', 'indicator_direction': 'higher_better',
        'value_numeric': 36.0, 'value_text': None, 'value_type': 'percentage',
        'unit': '%', 'observation_date': '2021-06-01', 'period_start': '2020-07-01',
        'period_end': '2021-06-30', 'gender': 'female', 'location': 'national',
        'source_type': 'survey', 'source_name': 'Global Findex 2021',
        'source_url': 'https://www.worldbank.org/en/publication/globalfindex',
        'confidence': 'high', 'relationship_type': None, 'impact_direction': None,
        'impact_magnitude': None, 'impact_estimate': None, 'lag_months': None,
        'evidence_basis': None, 'comparable_country': None,
        'collected_by': 'AI Assistant', 'collection_date': '2026-02-01',
        'original_text': '56% of men owned accounts compared to only 36% of women in 2021',
        'notes': 'Findex 2021 gender disaggregation for Ethiopia'
    },
    {
        'record_id': 'OBS_033', 'record_type': 'observation', 'category': None,
        'pillar': 'GENDER', 'indicator': 'Gender gap in account ownership',
        'indicator_code': 'GENDER_GAP_ACC', 'indicator_direction': 'lower_better',
        'value_numeric': 19.0, 'value_text': None, 'value_type': 'gap_pp',
        'unit': 'pp', 'observation_date': '2021-06-01', 'period_start': '2020-07-01',
        'period_end': '2021-06-30', 'gender': 'all', 'location': 'national',
        'source_type': 'survey', 'source_name': 'Global Findex 2021',
        'source_url': 'https://www.worldbank.org/en/publication/globalfindex',
        'confidence': 'high', 'relationship_type': None, 'impact_direction': None,
        'impact_magnitude': None, 'impact_estimate': None, 'lag_months': None,
        'evidence_basis': None, 'comparable_country': None,
        'collected_by': 'AI Assistant', 'collection_date': '2026-02-01',
        'original_text': 'The gap in account ownership between men and women stood at 19 percentage points',
        'notes': 'One of the largest gender gaps in Sub-Saharan Africa'
    },
    {
        'record_id': 'OBS_034', 'record_type': 'observation', 'category': None,
        'pillar': 'USAGE', 'indicator': 'Mobile money account ownership (female)',
        'indicator_code': 'MM_ACC_FEMALE', 'indicator_direction': 'higher_better',
        'value_numeric': 14.0, 'value_text': None, 'value_type': 'percentage',
        'unit': '%', 'observation_date': '2021-06-01', 'period_start': '2020-07-01',
        'period_end': '2021-06-30', 'gender': 'female', 'location': 'national',
        'source_type': 'survey', 'source_name': 'Global Findex 2021',
        'source_url': 'https://www.worldbank.org/en/publication/globalfindex',
        'confidence': 'medium', 'relationship_type': None, 'impact_direction': None,
        'impact_magnitude': None, 'impact_estimate': None, 'lag_months': None,
        'evidence_basis': None, 'comparable_country': None,
        'collected_by': 'AI Assistant', 'collection_date': '2026-02-01',
        'original_text': 'Women held only 14% of mobile money accounts',
        'notes': 'Women 1.5x less likely to have mobile money access'
    },
    # Infrastructure - Mobile Money Agents
    {
        'record_id': 'OBS_035', 'record_type': 'observation', 'category': None,
        'pillar': 'ACCESS', 'indicator': 'Mobile money agents',
        'indicator_code': 'INFRA_MM_AGENTS', 'indicator_direction': 'higher_better',
        'value_numeric': 22725, 'value_text': None, 'value_type': 'count',
        'unit': 'agents', 'observation_date': '2020-06-30', 'period_start': '2019-07-01',
        'period_end': '2020-06-30', 'gender': 'all', 'location': 'national',
        'source_type': 'regulator', 'source_name': 'NBE Financial Stability Report',
        'source_url': 'https://www.nbe.gov.et/',
        'confidence': 'high', 'relationship_type': None, 'impact_direction': None,
        'impact_magnitude': None, 'impact_estimate': None, 'lag_months': None,
        'evidence_basis': None, 'comparable_country': None,
        'collected_by': 'AI Assistant', 'collection_date': '2026-02-01',
        'original_text': 'Mobile money agents increased from 22,725 in 2019/20',
        'notes': 'Baseline for infrastructure expansion tracking'
    },
    {
        'record_id': 'OBS_036', 'record_type': 'observation', 'category': None,
        'pillar': 'ACCESS', 'indicator': 'Mobile money agents',
        'indicator_code': 'INFRA_MM_AGENTS', 'indicator_direction': 'higher_better',
        'value_numeric': 415084, 'value_text': None, 'value_type': 'count',
        'unit': 'agents', 'observation_date': '2024-06-30', 'period_start': '2023-07-01',
        'period_end': '2024-06-30', 'gender': 'all', 'location': 'national',
        'source_type': 'regulator', 'source_name': 'NBE Financial Stability Report Nov 2024',
        'source_url': 'https://www.nbe.gov.et/',
        'confidence': 'high', 'relationship_type': None, 'impact_direction': None,
        'impact_magnitude': None, 'impact_estimate': None, 'lag_months': None,
        'evidence_basis': None, 'comparable_country': None,
        'collected_by': 'AI Assistant', 'collection_date': '2026-02-01',
        'original_text': 'Mobile money agents grew to 415,084 by June 2024 (+1,726%)',
        'notes': 'Explosive infrastructure growth enabling broader access'
    },
    {
        'record_id': 'OBS_037', 'record_type': 'observation', 'category': None,
        'pillar': 'ACCESS', 'indicator': 'Ethio Telecom agents',
        'indicator_code': 'INFRA_ETHIOTEL_AGENTS', 'indicator_direction': 'higher_better',
        'value_numeric': 216000, 'value_text': None, 'value_type': 'count',
        'unit': 'agents', 'observation_date': '2024-06-30', 'period_start': '2023-07-01',
        'period_end': '2024-06-30', 'gender': 'all', 'location': 'national',
        'source_type': 'operator', 'source_name': 'Ethio Telecom via NBE Report',
        'source_url': 'https://www.nbe.gov.et/',
        'confidence': 'high', 'relationship_type': None, 'impact_direction': None,
        'impact_magnitude': None, 'impact_estimate': None, 'lag_months': None,
        'evidence_basis': None, 'comparable_country': None,
        'collected_by': 'AI Assistant', 'collection_date': '2026-02-01',
        'original_text': 'Ethio telecom accounted for approximately 216,000 agents as of June 2024',
        'notes': 'Telebirr dominance in agent network'
    },
    # Digital Accounts
    {
        'record_id': 'OBS_038', 'record_type': 'observation', 'category': None,
        'pillar': 'ACCESS', 'indicator': 'Digital payment accounts (total)',
        'indicator_code': 'ACC_DIGITAL_TOTAL', 'indicator_direction': 'higher_better',
        'value_numeric': 102800000, 'value_text': None, 'value_type': 'count',
        'unit': 'accounts', 'observation_date': '2023-06-30', 'period_start': '2022-07-01',
        'period_end': '2023-06-30', 'gender': 'all', 'location': 'national',
        'source_type': 'regulator', 'source_name': 'NBE Report',
        'source_url': 'https://banksethiopia.com/',
        'confidence': 'high', 'relationship_type': None, 'impact_direction': None,
        'impact_magnitude': None, 'impact_estimate': None, 'lag_months': None,
        'evidence_basis': None, 'comparable_country': None,
        'collected_by': 'AI Assistant', 'collection_date': '2026-02-01',
        'original_text': 'Digital accounts surpassed 102.8 million as of June 30, 2023',
        'notes': 'Includes mobile money and internet banking'
    },
    {
        'record_id': 'OBS_039', 'record_type': 'observation', 'category': None,
        'pillar': 'ACCESS', 'indicator': 'Digital payment accounts (total)',
        'indicator_code': 'ACC_DIGITAL_TOTAL', 'indicator_direction': 'higher_better',
        'value_numeric': 198000000, 'value_text': None, 'value_type': 'count',
        'unit': 'accounts', 'observation_date': '2024-06-30', 'period_start': '2023-07-01',
        'period_end': '2024-06-30', 'gender': 'all', 'location': 'national',
        'source_type': 'regulator', 'source_name': 'NBE Financial Stability Report Nov 2024',
        'source_url': 'https://banksethiopia.com/',
        'confidence': 'high', 'relationship_type': None, 'impact_direction': None,
        'impact_magnitude': None, 'impact_estimate': None, 'lag_months': None,
        'evidence_basis': None, 'comparable_country': None,
        'collected_by': 'AI Assistant', 'collection_date': '2026-02-01',
        'original_text': 'Digital payment accounts exceeded 198 million by June 2024',
        'notes': 'Near-doubling in one year showing explosive growth'
    },
    {
        'record_id': 'OBS_040', 'record_type': 'observation', 'category': None,
        'pillar': 'ACCESS', 'indicator': 'Mobile money accounts',
        'indicator_code': 'ACC_MM_TOTAL', 'indicator_direction': 'higher_better',
        'value_numeric': 110000000, 'value_text': None, 'value_type': 'count',
        'unit': 'accounts', 'observation_date': '2024-06-30', 'period_start': '2023-07-01',
        'period_end': '2024-06-30', 'gender': 'all', 'location': 'national',
        'source_type': 'regulator', 'source_name': 'NBE Financial Stability Report Nov 2024',
        'source_url': 'https://www.nbe.gov.et/',
        'confidence': 'high', 'relationship_type': None, 'impact_direction': None,
        'impact_magnitude': None, 'impact_estimate': None, 'lag_months': None,
        'evidence_basis': None, 'comparable_country': None,
        'collected_by': 'AI Assistant', 'collection_date': '2026-02-01',
        'original_text': 'Over 110 million mobile money accounts as of June 2024',
        'notes': 'Mobile money driving account ownership growth'
    },
    {
        'record_id': 'OBS_041', 'record_type': 'observation', 'category': None,
        'pillar': 'USAGE', 'indicator': 'Daily digital transactions',
        'indicator_code': 'USG_DAILY_TXN', 'indicator_direction': 'higher_better',
        'value_numeric': 7500000, 'value_text': None, 'value_type': 'count',
        'unit': 'transactions/day', 'observation_date': '2024-06-30', 'period_start': '2024-01-01',
        'period_end': '2024-06-30', 'gender': 'all', 'location': 'national',
        'source_type': 'regulator', 'source_name': 'NBE Financial Stability Report Nov 2024',
        'source_url': 'https://banksethiopia.com/',
        'confidence': 'high', 'relationship_type': None, 'impact_direction': None,
        'impact_magnitude': None, 'impact_estimate': None, 'lag_months': None,
        'evidence_basis': None, 'comparable_country': None,
        'collected_by': 'AI Assistant', 'collection_date': '2026-02-01',
        'original_text': 'Ecosystem processing over 7.5 million transactions daily',
        'notes': 'High transaction velocity indicates active USAGE'
    },
    # Financial Access Points
    {
        'record_id': 'OBS_042', 'record_type': 'observation', 'category': None,
        'pillar': 'ACCESS', 'indicator': 'POS terminals',
        'indicator_code': 'INFRA_POS', 'indicator_direction': 'higher_better',
        'value_numeric': 12016, 'value_text': None, 'value_type': 'count',
        'unit': 'terminals', 'observation_date': '2023-06-30', 'period_start': '2022-07-01',
        'period_end': '2023-06-30', 'gender': 'all', 'location': 'national',
        'source_type': 'regulator', 'source_name': 'NBE Report',
        'source_url': 'https://www.argusmedia.com/',
        'confidence': 'high', 'relationship_type': None, 'impact_direction': None,
        'impact_magnitude': None, 'impact_estimate': None, 'lag_months': None,
        'evidence_basis': None, 'comparable_country': None,
        'collected_by': 'AI Assistant', 'collection_date': '2026-02-01',
        'original_text': 'As of June 2023, there were 12,016 POS terminals',
        'notes': 'Digital payment acceptance infrastructure'
    },
    {
        'record_id': 'OBS_043', 'record_type': 'observation', 'category': None,
        'pillar': 'ACCESS', 'indicator': 'ATMs',
        'indicator_code': 'INFRA_ATM', 'indicator_direction': 'higher_better',
        'value_numeric': 7858, 'value_text': None, 'value_type': 'count',
        'unit': 'ATMs', 'observation_date': '2023-06-30', 'period_start': '2022-07-01',
        'period_end': '2023-06-30', 'gender': 'all', 'location': 'national',
        'source_type': 'regulator', 'source_name': 'NBE Report',
        'source_url': 'https://www.argusmedia.com/',
        'confidence': 'high', 'relationship_type': None, 'impact_direction': None,
        'impact_magnitude': None, 'impact_estimate': None, 'lag_months': None,
        'evidence_basis': None, 'comparable_country': None,
        'collected_by': 'AI Assistant', 'collection_date': '2026-02-01',
        'original_text': 'As of June 2023, there were 7,858 ATMs in Ethiopia',
        'notes': 'Cash withdrawal infrastructure'
    },
    {
        'record_id': 'OBS_044', 'record_type': 'observation', 'category': None,
        'pillar': 'ACCESS', 'indicator': 'Financial access points (total)',
        'indicator_code': 'INFRA_ACCESS_POINTS', 'indicator_direction': 'higher_better',
        'value_numeric': 271203, 'value_text': None, 'value_type': 'count',
        'unit': 'touchpoints', 'observation_date': '2023-06-30', 'period_start': '2022-07-01',
        'period_end': '2023-06-30', 'gender': 'all', 'location': 'national',
        'source_type': 'regulator', 'source_name': 'NBE',
        'source_url': 'https://www.nbe.gov.et/',
        'confidence': 'high', 'relationship_type': None, 'impact_direction': None,
        'impact_magnitude': None, 'impact_estimate': None, 'lag_months': None,
        'evidence_basis': None, 'comparable_country': None,
        'collected_by': 'AI Assistant', 'collection_date': '2026-02-01',
        'original_text': 'Financial access points at 271,203 in June 2023',
        'notes': 'Includes branches, ATMs, POS, agents'
    },
    {
        'record_id': 'OBS_045', 'record_type': 'observation', 'category': None,
        'pillar': 'ACCESS', 'indicator': 'Financial access points (total)',
        'indicator_code': 'INFRA_ACCESS_POINTS', 'indicator_direction': 'higher_better',
        'value_numeric': 445856, 'value_text': None, 'value_type': 'count',
        'unit': 'touchpoints', 'observation_date': '2024-06-30', 'period_start': '2023-07-01',
        'period_end': '2024-06-30', 'gender': 'all', 'location': 'national',
        'source_type': 'regulator', 'source_name': 'NBE Financial Stability Report Nov 2024',
        'source_url': 'https://www.nbe.gov.et/',
        'confidence': 'high', 'relationship_type': None, 'impact_direction': None,
        'impact_magnitude': None, 'impact_estimate': None, 'lag_months': None,
        'evidence_basis': None, 'comparable_country': None,
        'collected_by': 'AI Assistant', 'collection_date': '2026-02-01',
        'original_text': 'Access points surged 64.4% to 445,856 by June 2024',
        'notes': '64.4% YoY growth in physical/digital touchpoints'
    },
    {
        'record_id': 'OBS_046', 'record_type': 'observation', 'category': None,
        'pillar': 'ACCESS', 'indicator': 'Bank branches',
        'indicator_code': 'INFRA_BANK_BRANCHES', 'indicator_direction': 'higher_better',
        'value_numeric': 12426, 'value_text': None, 'value_type': 'count',
        'unit': 'branches', 'observation_date': '2024-06-30', 'period_start': '2023-07-01',
        'period_end': '2024-06-30', 'gender': 'all', 'location': 'national',
        'source_type': 'regulator', 'source_name': 'NBE',
        'source_url': 'https://www.nbe.gov.et/',
        'confidence': 'high', 'relationship_type': None, 'impact_direction': None,
        'impact_magnitude': None, 'impact_estimate': None, 'lag_months': None,
        'evidence_basis': None, 'comparable_country': None,
        'collected_by': 'AI Assistant', 'collection_date': '2026-02-01',
        'original_text': 'Total bank branches reached 12,426 by end of 2023/24',
        'notes': 'One branch per 8,812 people (pop 109.5M)'
    },
]

# Define new events
new_events = [
    {
        'record_id': 'EVT_011', 'record_type': 'event', 'category': 'policy',
        'pillar': None, 'indicator': 'National Financial Inclusion Strategy II (NFIS-II) 2021-2025',
        'indicator_code': None, 'indicator_direction': None,
        'value_numeric': None, 'value_text': 'Launched', 'value_type': 'text',
        'unit': None, 'observation_date': '2021-01-01', 'period_start': None,
        'period_end': None, 'gender': 'all', 'location': 'national',
        'source_type': 'policy', 'source_name': 'National Bank of Ethiopia',
        'source_url': 'https://www.nbe.gov.et/',
        'confidence': 'high', 'relationship_type': None, 'impact_direction': None,
        'impact_magnitude': None, 'impact_estimate': None, 'lag_months': None,
        'evidence_basis': None, 'comparable_country': None,
        'collected_by': 'AI Assistant', 'collection_date': '2026-02-01',
        'original_text': 'NFIS-II aims to reduce gender gap to 10pp by 2025',
        'notes': 'Major policy framework with explicit inclusion targets'
    },
    {
        'record_id': 'EVT_012', 'record_type': 'event', 'category': 'policy',
        'pillar': None, 'indicator': "Women's Financial Inclusion Scorecard Launch",
        'indicator_code': None, 'indicator_direction': None,
        'value_numeric': None, 'value_text': 'Launched', 'value_type': 'text',
        'unit': None, 'observation_date': '2025-03-01', 'period_start': None,
        'period_end': None, 'gender': 'female', 'location': 'national',
        'source_type': 'policy', 'source_name': 'NBE & World Bank Africa Gender Innovation Lab',
        'source_url': 'https://www.nbe.gov.et/',
        'confidence': 'high', 'relationship_type': None, 'impact_direction': None,
        'impact_magnitude': None, 'impact_estimate': None, 'lag_months': None,
        'evidence_basis': None, 'comparable_country': None,
        'collected_by': 'AI Assistant', 'collection_date': '2026-02-01',
        'original_text': "Ethiopia's first Women's Financial Inclusion Scorecard launched March 2025",
        'notes': 'Tool to assess FI service to women clients/employees/leaders'
    },
    {
        'record_id': 'EVT_013', 'record_type': 'event', 'category': 'regulation',
        'pillar': None, 'indicator': 'Mandatory female board member requirement',
        'indicator_code': None, 'indicator_direction': None,
        'value_numeric': None, 'value_text': 'Implemented', 'value_type': 'text',
        'unit': None, 'observation_date': '2025-01-01', 'period_start': None,
        'period_end': None, 'gender': 'female', 'location': 'national',
        'source_type': 'policy', 'source_name': 'National Bank of Ethiopia',
        'source_url': 'https://www.nbe.gov.et/',
        'confidence': 'high', 'relationship_type': None, 'impact_direction': None,
        'impact_magnitude': None, 'impact_estimate': None, 'lag_months': None,
        'evidence_basis': None, 'comparable_country': None,
        'collected_by': 'AI Assistant', 'collection_date': '2026-02-01',
        'original_text': 'All FIs must have at least one female board member by 2025',
        'notes': 'Regulatory reform supporting gender diversity'
    },
]

# Define new impact links
new_impact_links = [
    {
        'record_id': 'IMP_015', 'parent_id': 'EVT_011', 'record_type': 'impact_link',
        'category': None, 'pillar': 'ACCESS', 'indicator': None,
        'indicator_code': None, 'indicator_direction': None, 'value_numeric': None,
        'value_text': None, 'value_type': None, 'unit': None, 'observation_date': None,
        'period_start': None, 'period_end': None, 'gender': None, 'location': None,
        'source_type': None, 'source_name': None, 'source_url': None, 'confidence': None,
        'relationship_type': 'direct', 'impact_direction': 'increase',
        'impact_magnitude': 'medium', 'impact_estimate': None, 'lag_months': 12,
        'evidence_basis': 'policy', 'comparable_country': None, 'collected_by': 'AI Assistant',
        'collection_date': '2026-02-01', 'original_text': 'NFIS-II targets increased financial inclusion',
        'notes': 'Policy framework with explicit ACCESS targets', 'related_indicator': 'ACC_OWNERSHIP'
    },
    {
        'record_id': 'IMP_016', 'parent_id': 'EVT_011', 'record_type': 'impact_link',
        'category': None, 'pillar': 'GENDER', 'indicator': None,
        'indicator_code': None, 'indicator_direction': None, 'value_numeric': None,
        'value_text': None, 'value_type': None, 'unit': None, 'observation_date': None,
        'period_start': None, 'period_end': None, 'gender': None, 'location': None,
        'source_type': None, 'source_name': None, 'source_url': None, 'confidence': None,
        'relationship_type': 'direct', 'impact_direction': 'decrease',
        'impact_magnitude': 'high', 'impact_estimate': None, 'lag_months': 24,
        'evidence_basis': 'policy', 'comparable_country': None, 'collected_by': 'AI Assistant',
        'collection_date': '2026-02-01', 'original_text': 'NFIS-II aims to reduce gender gap to 10pp by 2025',
        'notes': 'Explicit gender gap reduction target', 'related_indicator': 'GENDER_GAP_ACC'
    },
    {
        'record_id': 'IMP_017', 'parent_id': 'INFRA_GROWTH', 'record_type': 'impact_link',
        'category': None, 'pillar': 'ACCESS', 'indicator': None,
        'indicator_code': None, 'indicator_direction': None, 'value_numeric': None,
        'value_text': None, 'value_type': None, 'unit': None, 'observation_date': None,
        'period_start': None, 'period_end': None, 'gender': None, 'location': None,
        'source_type': None, 'source_name': None, 'source_url': None, 'confidence': None,
        'relationship_type': 'direct', 'impact_direction': 'increase',
        'impact_magnitude': 'high', 'impact_estimate': None, 'lag_months': 6,
        'evidence_basis': 'empirical', 'comparable_country': 'Kenya', 'collected_by': 'AI Assistant',
        'collection_date': '2026-02-01', 'original_text': 'Agent network growth enables account ownership',
        'notes': '1726% agent growth creates physical touchpoints', 'related_indicator': 'ACC_OWNERSHIP'
    },
    {
        'record_id': 'IMP_018', 'parent_id': 'INFRA_GROWTH', 'record_type': 'impact_link',
        'category': None, 'pillar': 'USAGE', 'indicator': None,
        'indicator_code': None, 'indicator_direction': None, 'value_numeric': None,
        'value_text': None, 'value_type': None, 'unit': None, 'observation_date': None,
        'period_start': None, 'period_end': None, 'gender': None, 'location': None,
        'source_type': None, 'source_name': None, 'source_url': None, 'confidence': None,
        'relationship_type': 'direct', 'impact_direction': 'increase',
        'impact_magnitude': 'high', 'impact_estimate': None, 'lag_months': 3,
        'evidence_basis': 'empirical', 'comparable_country': 'Kenya', 'collected_by': 'AI Assistant',
        'collection_date': '2026-02-01', 'original_text': 'Agent proximity increases transaction frequency',
        'notes': 'Agents facilitate P2P and cash-in/out transactions', 'related_indicator': 'USG_P2P_COUNT'
    },
    {
        'record_id': 'IMP_019', 'parent_id': 'EVT_012', 'record_type': 'impact_link',
        'category': None, 'pillar': 'GENDER', 'indicator': None,
        'indicator_code': None, 'indicator_direction': None, 'value_numeric': None,
        'value_text': None, 'value_type': None, 'unit': None, 'observation_date': None,
        'period_start': None, 'period_end': None, 'gender': None, 'location': None,
        'source_type': None, 'source_name': None, 'source_url': None, 'confidence': None,
        'relationship_type': 'enabling', 'impact_direction': 'decrease',
        'impact_magnitude': 'medium', 'impact_estimate': None, 'lag_months': 18,
        'evidence_basis': 'expert', 'comparable_country': None, 'collected_by': 'AI Assistant',
        'collection_date': '2026-02-01', 'original_text': "Scorecard helps FIs assess women's service delivery",
        'notes': 'Diagnostic tool with medium-term implementation effects', 'related_indicator': 'GENDER_GAP_ACC'
    },
]

# Create DataFrames from new data
df_new_obs = pd.DataFrame(new_observations)
df_new_events = pd.DataFrame(new_events)
df_new_impact = pd.DataFrame(new_impact_links)

# Combine with existing data
df_enriched = pd.concat([df_main, df_new_obs, df_new_events], ignore_index=True)
df_impact_enriched = pd.concat([df_impact, df_new_impact], ignore_index=True)

print(f"\n=== ENRICHMENT SUMMARY ===")
print(f"New observations added: {len(df_new_obs)}")
print(f"New events added: {len(df_new_events)}")
print(f"New impact links added: {len(df_new_impact)}")
print(f"\nEnriched main data: {len(df_enriched)} records (+{len(df_enriched) - len(df_main)})")
print(f"Enriched impact links: {len(df_impact_enriched)} records (+{len(df_impact_enriched) - len(df_impact)})")

# Save enriched datasets
df_enriched.to_csv('../data/processed/ethiopia_fi_enriched_data.csv', index=False)
df_impact_enriched.to_csv('../data/processed/impact_links_enriched.csv', index=False)
print("\n✓ Enriched datasets saved to data/processed/")

# Validation checks
print("\n=== VALIDATION CHECKS ===")
print(f"Record types in enriched data:")
print(df_enriched['record_type'].value_counts())

print(f"\nPillar distribution (observations only):")
obs_only = df_enriched[df_enriched['record_type'] == 'observation']
print(obs_only['pillar'].value_counts())

print(f"\nNew indicator codes added:")
new_indicators = df_new_obs['indicator_code'].unique()
for ind in new_indicators:
    print(f"  - {ind}")

print("\n=== ENRICHMENT COMPLETE ===")
