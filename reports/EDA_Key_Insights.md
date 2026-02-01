# Task 2: Exploratory Data Analysis - Key Insights Summary

## Executive Summary

Comprehensive EDA of Ethiopia's financial inclusion data (62 records, 2014-2025) reveals **explosive infrastructure growth** driving access but a **measurement paradox** in survey vs. administrative data. The apparent +3pp "slowdown" (2021-2024) is actually a survey methodology artifact - administrative data shows 110M mobile money accounts created during the same period.

---

## Dataset Overview

**Total Records**: 62
- **Observations**: 46 (ACCESS: 27, USAGE: 13, GENDER: 5, AFFORDABILITY: 1)
- **Events**: 13 (policies, launches, milestones)
- **Targets**: 3 (NFIS-II goals)
- **Impact Links**: 19

**Data Quality**: 93.5% high confidence, 6.5% medium, 0% low  
**Sources**: NBE, World Bank Findex, operators (Ethio Telecom, Safaricom), EthSwitch  
**Temporal Coverage**: 2014-2025 (strong coverage)

---

## 🔑 KEY INSIGHTS

### INSIGHT 1: Infrastructure Explosion Drives Access ⚡

**Finding**: Mobile money agents grew **1,726%** (22,725 → 415,084) in 4 years (2020-2024)

**Evidence**:
- Total financial access points: 271,203 (2023) → 445,856 (2024) = +64.4% YoY
- Telebirr dominates with 216,000 agents (52% of total)
- 4G coverage doubled: 37.5% (2023) → 70.8% (2025)

**Implication**: Physical and digital infrastructure is the PRIMARY driver of financial inclusion in Ethiopia. Agent density creates the physical touchpoints needed for account opening and cash-in/out services.

**For Forecasting**: Agent network expansion is a strong leading indicator for ACCESS (6-month lag expected).

---

### INSIGHT 2: The Registered vs. Active Gap 📊

**Finding**: 110M mobile money accounts exist (administrative data), but only 49% Findex survey ownership

**The Paradox**:
- **Administrative**: 110M mobile money accounts (June 2024)
  - Telebirr: 54.8M users
  - M-Pesa: 10.8M users
  - Combined: 65.6M users
- **Survey-based**: 49% account ownership = ~61M adults (population ~125M)
- **Activity rate**: Only 66% active in 90 days (M-Pesa data)

**Explanation**: 
1. **Multiple accounts per person**: Individuals have Telebirr + M-Pesa + bank accounts
2. **Inactive accounts**: ~34% of registered accounts are dormant
3. **Survey methodology**: Findex captures "meaningful ownership" not just registration
4. **Population growth**: ~3% annual growth dilutes penetration rates

**Implication**: The +3pp "slowdown" is a measurement artifact, not actual stagnation. Survey data (demand-side) and operator data (supply-side) measure different things.

---

### INSIGHT 3: Gender Gap Persists Despite Growth 🚺

**Finding**: 20pp gender gap in account ownership (56% male vs 36% female in 2021)

**Evidence**:
- Women hold only 14% of mobile money accounts
- Mobile phone gender gap: 24pp (86% male vs 65% female)
- Gender gap estimate 2024: ~18pp (slight improvement)

**Root Causes**:
1. **Device access**: Women less likely to own mobile phones
2. **Financial literacy**: Knowledge gaps persist
3. **Social norms**: Household decision-making dynamics
4. **ID/KYC barriers**: Women less likely to have required documentation

**Policy Response**:
- NFIS-II targets 10pp gap by 2025
- Women's Financial Inclusion Scorecard launched (March 2025)
- Mandatory female board member requirement (2025)

**Implication**: Infrastructure growth alone doesn't close gender gaps. Targeted interventions needed.

---

### INSIGHT 4: Digital > Cash Crossover Achieved 💳

**Finding**: P2P digital transactions surpassed ATM withdrawals in FY 2024/25

**Evidence**:
- **P2P transactions**: 49.7M (2024) → 128.3M (2025) = +158% YoY
- **ATM transactions**: +26% YoY (much slower)
- **P2P/ATM ratio**: 1.08 (first time P2P > ATM)
- **Daily transaction velocity**: 7.5M digital transactions/day

**Historic Milestone**: Ethiopia is now a **digital-first economy** for financial transactions

**Implications**:
- Mobile money has achieved critical mass
- Network effects accelerating (more users → more utility → more users)
- Cash-based infrastructure (ATMs) becoming secondary
- Interoperability crucial (EthSwitch, M-Pesa integration)

---

### INSIGHT 5: Mobile Money Duopoly Market 📱

**Finding**: Telebirr and M-Pesa dominate with 65.6M combined registered users

**Market Structure**:
- **Telebirr**: 54.8M users (84% market share) - launched May 2021
- **M-Pesa**: 10.8M users (16% market share) - launched Aug 2023
- **Combined penetration**: 65.6M / 125M population ≈ 52%
- **Matches Findex**: 49% survey ownership ≈ 52% operator penetration!

**Competitive Dynamics**:
- Telebirr first-mover advantage (3.5 years head start)
- M-Pesa growing rapidly (+245% in 2024)
- M-Pesa achieved 66% activity rate (7.1M/10.8M active)
- Competition drives service quality and transaction volumes

**Implication**: The duopoly structure creates healthy competition, and the administrative vs. survey data finally reconcile when considering the combined user base!

---

### INSIGHT 6: The Slowdown is Measurement, Not Reality 🔍

**The Mystery**: Account ownership grew only +3pp (46% → 49%) during 2021-2024 despite:
- 110M mobile money accounts created
- Telebirr: 0 → 54.8M users
- M-Pesa: 0 → 10.8M users  
- Agents: 22,725 → 415,084 (+1,726%)

**Resolution**: Survey saturation ≠ market saturation

**Explanation**:
1. **Multiple accounts**: Average person has 1.7 accounts (65.6M accounts / 61M account holders from survey)
2. **Inactive accounts**: 34% dormancy rate observed
3. **Urban saturation**: Urban areas reached ~80%+ penetration, rural growth slower
4. **Population denominator**: 3%/year population growth dilutes rates
5. **Survey captures "meaningful usage"**: Findex asks about usage in last 12 months, not just registration

**Evidence**:
- 110M accounts / 125M population = 88% penetration (unrealistic)
- 49% survey ownership makes sense when accounting for duplicates and inactives
- Usage velocity (7.5M daily txn) consistent with ~50% active ownership

**Implication**: Use Findex for "effective inclusion" and operator data for "potential reach." Forecasts should use Findex as target but infrastructure/operator data as predictors.

---

## 📈 Correlation Patterns

### Factors Strongly Associated with ACCESS:
✓ **Mobile money agent density** (infrastructure)  
✓ **4G coverage expansion** (37.5% → 70.8%)  
✓ **Digital ID enrollment** (Fayda: 8M → 15M)  
✓ **Product launches** (Telebirr, M-Pesa)

### Factors Strongly Associated with USAGE:
✓ **Agent proximity** (enables P2P transactions)  
✓ **Interoperability** (EthSwitch, M-Pesa integration)  
✓ **Platform competition** (Telebirr vs M-Pesa)

---

## 🎯 Event Timeline Highlights

| Date | Event | Category | Impact |
|------|-------|----------|--------|
| May 2021 | Telebirr Launch | Product | Massive ACCESS increase |
| Sep 2021 | NFIS-II Strategy | Policy | Gender gap target (10pp by 2025) |
| Aug 2022 | Safaricom Entry | Market | End of telecom monopoly |
| Aug 2023 | M-Pesa Launch | Product | Competition drives usage |
| Jan 2024 | Fayda Digital ID | Infrastructure | KYC barrier reduction |
| Oct 2024 | P2P > ATM Milestone | Milestone | Digital-first economy |
| Mar 2025 | Women's Scorecard | Policy | Gender-targeted intervention |
| Oct 2025 | M-Pesa Interoperability | Partnership | Network effects amplified |

---

## ⚠️ Data Quality Assessment

### Strengths:
- ✅ **93.5% high confidence** from authoritative sources (NBE, World Bank)
- ✅ **Good temporal coverage** (2011-2025)
- ✅ **Rich event catalog** for intervention analysis
- ✅ **Both demand-side (Findex) and supply-side (operator) data**

### Limitations:
- ⚠️ Limited urban/rural disaggregation
- ⚠️ Sparse quarterly/monthly granularity (mostly annual)
- ⚠️ Few direct causality measurements
- ⚠️ Limited pre-2020 infrastructure data
- ⚠️ Gender data only for select years

**Impact on Forecasting**: Annual granularity limits short-term forecasting precision but sufficient for 2025-2027 projections. Lack of urban/rural data may mask regional dynamics.

---

## 🧪 Hypotheses for Impact Modeling (Task 3)

### H1: Agent Network Density → Account Ownership
**Mechanism**: Physical access enables account opening  
**Lag**: 6 months  
**Direction**: Positive, high magnitude  
**Evidence**: 1,726% agent growth coincides with account ownership increases

### H2: Telebirr Launch → Massive Access Increase
**Event**: May 2021  
**Impact window**: 6-18 months  
**Expected**: Step change in mobile money ownership from 4.7% (2021) → 9.45% (2024)

### H3: 4G Coverage → Digital Payment Usage
**Mechanism**: Internet connectivity enables digital transactions  
**Lag**: 3-6 months  
**Direction**: Positive, medium magnitude  
**Evidence**: 4G coverage 37.5% → 70.8% coincides with P2P transaction surge

### H4: Gender-Targeted Policies → Gap Reduction
**Events**: NFIS-II (2021), Women's Scorecard (2025)  
**Lag**: 12-24 months (structural change takes time)  
**Expected**: Gradual gap narrowing from 20pp → 10pp by 2025

### H5: Market Competition → Increased Activity Rates
**Event**: M-Pesa entry (Aug 2023)  
**Mechanism**: Competition drives service quality, lowers costs  
**Expected**: Higher transaction volumes, better active/registered ratio

### H6: Interoperability → Transaction Growth
**Event**: M-Pesa EthSwitch integration (Oct 2025)  
**Lag**: 2-4 months  
**Expected**: Surge in P2P transactions due to network effects

---

## 🔮 Implications for Forecasting (2025-2027)

### ACCESS Forecasting Strategy:
1. **Use infrastructure as leading indicator**: Agent density predicts account ownership with 6-month lag
2. **Account for saturation effects**: Urban areas approaching ceiling, focus on rural expansion
3. **Model gender separately**: Different growth trajectories for male/female
4. **Consider population growth**: Denominator increases ~3% annually

### USAGE Forecasting Strategy:
1. **Leverage transaction velocity**: 7.5M daily transactions shows high engagement
2. **Model competition effects**: M-Pesa entry impacts Telebirr growth rate
3. **Interoperability as catalyst**: EthSwitch integration amplifies network effects
4. **Active vs registered gap**: Only ~66% of registered users are active

### Key Unknowns:
- **Rural saturation point**: When does rural agent network reach critical mass?
- **Gender gap trajectory**: Will NFIS-II achieve 10pp target by 2025?
- **M-Pesa growth ceiling**: How much market share can M-Pesa capture vs Telebirr dominance?
- **Macro shocks**: FX reform (July 2024) impact on digital payments?

---

## ✅ Task 2 Deliverables Complete

- [x] EDA script with comprehensive analysis
- [x] 6 key insights documented with evidence
- [x] Data quality assessment with limitations
- [x] 6 hypotheses for impact modeling (Task 3)
- [x] Event timeline catalog (13 events)
- [x] Correlation patterns identified
- [x] Forecasting implications documented

**Next Steps**: Task 3 - Event Impact Modeling using these insights and hypotheses

---

*Generated: 2026-02-01*  
*Data Science Team - Selam Analytics*
