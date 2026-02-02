# Variable Specification: Indoor Allergen Exposure and Allergic Sensitization

## NHANES 2005-2006 Study

---

## Overview

This document specifies all variables for the allergen exposure-sensitization study, including their roles, transformations, and derived measures.

---

## 1. Exposure Variables (ALDUST_D)

### 1.1 Dust Mite Allergens

| Variable | Label | Units | Role | Transformation |
|----------|-------|-------|------|----------------|
| DSXDP1 | Der p 1 (D. pteronyssinus Group 1) | microg/g dust | Primary Exposure | log10(x + 0.001) |
| DSXDF1 | Der f 1 (D. farinae Group 1) | microg/g dust | Primary Exposure | log10(x + 0.001) |

**Derived Variable:**
- `dust_mite_total`: Max(DSXDP1, DSXDF1) - highest dust mite concentration
- `dust_mite_high`: Binary, 1 if either >=2 microg/g (sensitization threshold)

### 1.2 Pet Allergens

| Variable | Label | Units | Role | Transformation |
|----------|-------|-------|------|----------------|
| DSXCF1 | Can f 1 (Dog allergen) | microg/g dust | Primary Exposure | log10(x + 0.001) |
| DSXFD1 | Fel d 1 (Cat allergen) | microg/g dust | Primary Exposure | log10(x + 0.001) |

**Derived Variables:**
- `cat_allergen_high`: Binary, 1 if Fel d 1 >=8 microg/g
- `dog_allergen_high`: Binary, 1 if Can f 1 >=10 microg/g

### 1.3 Cockroach Allergens

| Variable | Label | Units | Role | Transformation |
|----------|-------|-------|------|----------------|
| DSXBG1 | Bla g 1 (German cockroach 1) | U/g dust | Primary Exposure | log10(x + 0.001) |
| DSXBG2 | Bla g 2 (German cockroach 2) | U/g dust | Primary Exposure | log10(x + 0.001) |

**Derived Variables:**
- `cockroach_total`: Max(DSXBG1, DSXBG2)
- `cockroach_high`: Binary, 1 if either >=8 U/g

### 1.4 Rodent Allergens

| Variable | Label | Units | Role | Transformation |
|----------|-------|-------|------|----------------|
| DSXMM1 | Mus m 1 (Mouse urinary protein) | microg/g dust | Secondary Exposure | log10(x + 0.001) |
| DSXRN1 | Rat n 1 (Rat allergen) | microg/g dust | Secondary Exposure | log10(x + 0.001) |

**Derived Variable:**
- `rodent_detected`: Binary, 1 if either mouse or rat allergen detectable

### 1.5 Mold Allergens

| Variable | Label | Units | Role | Transformation |
|----------|-------|-------|------|----------------|
| DSXAA1 | Alt a 1 (Alternaria alternata) | microg/g dust | Primary Exposure | log10(x + 0.001) |
| DSXAF1 | Asp f 1 (Aspergillus fumigatus) | microg/g dust | Secondary Exposure | log10(x + 0.001) |

### 1.6 Endotoxin

| Variable | Label | Units | Role | Transformation |
|----------|-------|-------|------|----------------|
| DSXEND | Endotoxin | EU/mg dust | Effect Modifier | log10(x + 0.001), tertiles |

---

## 2. Outcome Variables (AL_IGE_D)

### 2.1 Total IgE

| Variable | Label | Units | Role | Transformation |
|----------|-------|-------|------|----------------|
| LBXIGE | Serum total IgE | kU/L | Secondary Outcome | log10(x) |
| LBDIGELC | Total IgE comment code | - | Quality flag | Filter: keep 0 or 1 |

**Derived Variable:**
- `total_ige_elevated`: Binary, 1 if LBXIGE >=100 kU/L

### 2.2 Allergen-Specific IgE (Primary Outcomes)

| Variable | Label | Units | Corresponding Exposure | Threshold |
|----------|-------|-------|------------------------|-----------|
| LBXID1 | D. pteronyssinus IgE | kU/L | DSXDP1 | >=0.35 |
| LBXID2 | D. farinae IgE | kU/L | DSXDF1 | >=0.35 |
| LBXIE1 | Cat IgE | kU/L | DSXFD1 | >=0.35 |
| LBXIE5 | Dog IgE | kU/L | DSXCF1 | >=0.35 |
| LBXII6 | German cockroach IgE | kU/L | DSXBG1, DSXBG2 | >=0.35 |
| LBXIM6 | Alternaria alternata IgE | kU/L | DSXAA1 | >=0.35 |

**Derived Sensitization Binary Variables:**
- `sens_dustmite`: 1 if LBXID1 >=0.35 OR LBXID2 >=0.35
- `sens_cat`: 1 if LBXIE1 >=0.35
- `sens_dog`: 1 if LBXIE5 >=0.35
- `sens_cockroach`: 1 if LBXII6 >=0.35
- `sens_alternaria`: 1 if LBXIM6 >=0.35
- `sens_any_indoor`: 1 if sensitized to any indoor allergen
- `polysensitization_count`: Sum of all binary sensitization indicators (0-6)
- `polysensitized`: 1 if polysensitization_count >=3

### 2.3 Comment Codes (Quality Filters)

| Variable | Use |
|----------|-----|
| LBDID1LC | D. pteronyssinus limit code (0=detected, 1=below LOD) |
| LBDID2LC | D. farinae limit code |
| LBDIE1LC | Cat limit code |
| LBDIE5LC | Dog limit code |
| LBDII6LC | Cockroach limit code |
| LBDIM6LC | Alternaria limit code |

---

## 3. Covariate Variables

### 3.1 Demographics (DEMO_D)

| Variable | Label | Type | Role | Coding |
|----------|-------|------|------|--------|
| SEQN | Respondent sequence number | ID | Merge key | - |
| RIDAGEYR | Age in years | Continuous | Covariate | Continuous + categorical (1-5, 6-17, 18-39, 40-59, 60+) |
| RIAGENDR | Gender | Categorical | Covariate | 1=Male, 2=Female |
| RIDRETH1 | Race/Ethnicity | Categorical | Covariate/Stratifier | 1=Mexican American, 2=Other Hispanic, 3=Non-Hispanic White, 4=Non-Hispanic Black, 5=Other |
| DMDEDUC2 | Education (adults 20+) | Categorical | Covariate | 1-5 scale |
| INDFMPIR | Poverty income ratio | Continuous | Covariate/Stratifier | 0-5 scale, categories: <1, 1-2, 2-3, >=3 |

### 3.2 Allergy History (AGQ_D)

| Variable | Label | Type | Role | Coding |
|----------|-------|------|------|--------|
| AGQ010 | Doctor told hay fever | Binary | Validation/Covariate | 1=Yes, 2=No |
| AGQ030 | Hay fever episode past 12 months | Binary | Secondary outcome | 1=Yes, 2=No |
| AGQ040 | Doctor told allergies | Binary | Validation/Covariate | 1=Yes, 2=No |
| AGQ060 | Allergy symptoms past 12 months | Binary | Secondary outcome | 1=Yes, 2=No |
| AGQ070 | Removed pet due to allergy | Binary | Behavioral modifier | 1=Yes, 2=No |
| AGQ090 | Avoided pets due to allergy | Binary | Behavioral modifier | 1=Yes, 2=No |

### 3.3 Housing Characteristics (ALDUST_D)

| Variable | Label | Type | Role |
|----------|-------|------|------|
| AADEXSTS | Dust allergen data status | Categorical | Quality filter (1=Complete, 2=Partial) |
| AAXBDST | Bed sample status | Binary | Quality filter |
| AAXFLST | Floor sample status | Binary | Quality filter |
| AADBDTYP | Type of bed | Categorical | Housing covariate |
| AAXFLTYP | Type of floor covering | Categorical | Housing covariate |
| AAXRMDES | Room description | Categorical | Housing covariate |

---

## 4. Sample Weights

### Primary Weight

| Variable | Label | Use |
|----------|-------|-----|
| WTAL2YR | Dust Allergen Subsample 2-Year Weight | All analyses involving dust allergen data |

**Note:** The dust allergen subsample is a subset of the full NHANES sample. Use WTAL2YR for all primary analyses to obtain nationally representative estimates.

### Survey Design Variables (DEMO_D)

| Variable | Label | Use |
|----------|-------|-----|
| SDMVPSU | Masked variance pseudo-PSU | Taylor series variance estimation |
| SDMVSTRA | Masked variance pseudo-stratum | Taylor series variance estimation |

---

## 5. Derived Variables Summary

### 5.1 Exposure-Derived

| Derived Variable | Definition | Type |
|------------------|------------|------|
| log_dustmite_dp1 | log10(DSXDP1 + 0.001) | Continuous |
| log_dustmite_df1 | log10(DSXDF1 + 0.001) | Continuous |
| log_cat | log10(DSXFD1 + 0.001) | Continuous |
| log_dog | log10(DSXCF1 + 0.001) | Continuous |
| log_cockroach_bg1 | log10(DSXBG1 + 0.001) | Continuous |
| log_cockroach_bg2 | log10(DSXBG2 + 0.001) | Continuous |
| log_mouse | log10(DSXMM1 + 0.001) | Continuous |
| log_alternaria | log10(DSXAA1 + 0.001) | Continuous |
| log_endotoxin | log10(DSXEND + 0.001) | Continuous |
| endotoxin_tertile | Tertiles of log_endotoxin | Categorical (1-3) |
| exposure_count | Count of detectable allergen types | Integer (0-10) |
| high_exposure_count | Count of allergens above threshold | Integer (0-6) |

### 5.2 Outcome-Derived

| Derived Variable | Definition | Type |
|------------------|------------|------|
| sens_dustmite | LBXID1 >=0.35 OR LBXID2 >=0.35 | Binary |
| sens_cat | LBXIE1 >=0.35 | Binary |
| sens_dog | LBXIE5 >=0.35 | Binary |
| sens_cockroach | LBXII6 >=0.35 | Binary |
| sens_alternaria | LBXIM6 >=0.35 | Binary |
| sens_any | Any of above = 1 | Binary |
| polysens_count | Sum of sensitization binaries | Integer (0-5+) |
| polysensitized | polysens_count >=3 | Binary |
| log_total_ige | log10(LBXIGE) | Continuous |
| elevated_ige | LBXIGE >=100 kU/L | Binary |

### 5.3 Demographic-Derived

| Derived Variable | Definition | Type |
|------------------|------------|------|
| age_group | Categorical age (1-5y, 6-17y, 18-39y, 40-59y, 60+y) | Categorical |
| child | RIDAGEYR <18 | Binary |
| poverty_cat | PIR <1, 1-2, 2-3, >=3 | Categorical |
| low_income | INDFMPIR <1.0 | Binary |

---

## 6. Inclusion/Exclusion Criteria

### Inclusion Criteria
1. Age >= 1 year at screening (RIDAGEYR >=1)
2. Participated in MEC examination (RIDSTATR = 2)
3. Dust allergen data collected (AADEXSTS = 1 or 2)
4. Serum IgE data available (LBXIGE not missing)
5. Valid subsample weight (WTAL2YR > 0)

### Exclusion Criteria
1. Missing demographic data (RIDAGEYR, RIAGENDR, RIDRETH1)
2. Missing all allergen exposure data
3. Missing all allergen-specific IgE data
4. Extreme outliers in continuous variables (|z| > 4)

---

## 7. Variable Transformation Rationale

### Log Transformation for Allergen Concentrations
- Allergen concentrations are highly right-skewed with many zeros/below-detection values
- Adding small constant (0.001) before log transformation handles zeros
- Log transformation improves normality for regression assumptions
- Back-transformation allows interpretation on original scale

### Sensitization Binary Threshold
- Standard clinical threshold: >=0.35 kU/L indicates sensitization
- Based on ImmunoCAP assay detection limits
- Consistent with NHANES documentation and published literature

### Categorical Variables for Stratification
- Age groups reflect developmental periods relevant to allergen sensitization
- PIR categories align with federal poverty guidelines
- Race/ethnicity categories follow NHANES coding standards

---

## 8. Data Merge Strategy

```
Primary merge on: SEQN

1. DEMO_D (Demographics) - baseline
2. LEFT JOIN ALDUST_D (Dust allergens) on SEQN
3. LEFT JOIN AL_IGE_D (Serum IgE) on SEQN
4. LEFT JOIN AGQ_D (Allergy questionnaire) on SEQN
```

**Expected Sample Size:**
- Full NHANES 2005-2006: ~10,348
- With dust allergen data (AADEXSTS 1 or 2): ~6,963
- With IgE data: ~8,336
- Analytic sample (both dust + IgE): ~5,500-6,500 (estimated overlap)

---

*Document created: 2026-02-02*
*NHANES Cycle: 2005-2006*
*Status: Ready for methods development*
