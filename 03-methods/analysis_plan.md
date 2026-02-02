# Analysis Plan

## Indoor Allergen Exposure and Allergic Sensitization: NHANES 2005-2006

---

## 1. Overview

This document provides a step-by-step analysis workflow for investigating the association between household dust allergen concentrations and allergen-specific IgE sensitization using NHANES 2005-2006 data.

---

## 2. Analysis Workflow

### Phase 1: Data Acquisition and Preparation

#### Step 1.1: Load Required Datasets
```
Required NHANES 2005-2006 Files:
- DEMO_D: Demographics (age, sex, race, education, PIR)
- ALDUST_D: Allergen dust samples (exposure variables)
- AL_IGE_D: Allergen-specific IgE results (outcome variables)
- SAMPLE WEIGHTS: From ALDUST_D or AL_IGE_D (WTAL2YR)
```

#### Step 1.2: Merge Datasets
1. Merge on SEQN (participant identifier)
2. Retain only participants present in all required datasets
3. Document merge statistics (n matched, n unmatched per dataset)

#### Step 1.3: Define Analysis Variables

**Exposure Variables (from ALDUST_D):**
| Raw Variable | Analytic Name | Description |
|--------------|---------------|-------------|
| DSXDP1 | der_p1_conc | Der p 1 dust mite concentration |
| DSXDF1 | der_f1_conc | Der f 1 dust mite concentration |
| DSXFD1 | cat_fel_d1_conc | Cat Fel d 1 concentration |
| DSXCF1 | dog_can_f1_conc | Dog Can f 1 concentration |
| DSXBG1 | cockroach_bla_g1_conc | Cockroach Bla g 1 concentration |
| DSXMM1 | mouse_mus_m1_conc | Mouse Mus m 1 concentration |
| DSXAA1 | mold_alt_a1_conc | Alternaria Alt a 1 concentration |

**Outcome Variables (from AL_IGE_D):**
| Raw Variable | Analytic Name | Description |
|--------------|---------------|-------------|
| [IgE variable] | sens_dustmite | Dust mite sensitization (IgE >= 0.35) |
| [IgE variable] | sens_cat | Cat sensitization (IgE >= 0.35) |
| [IgE variable] | sens_dog | Dog sensitization (IgE >= 0.35) |
| [IgE variable] | sens_cockroach | Cockroach sensitization (IgE >= 0.35) |
| [IgE variable] | sens_mouse | Mouse sensitization (IgE >= 0.35) |
| [IgE variable] | sens_mold | Mold sensitization (IgE >= 0.35) |
| [Derived] | polysensitized | Sensitized to >= 3 allergens |

**Covariates (from DEMO_D):**
| Raw Variable | Analytic Name | Description |
|--------------|---------------|-------------|
| RIDAGEYR | age_years | Age in years |
| RIAGENDR | sex | Sex (1=Male, 2=Female) |
| RIDRETH1 | race_ethnicity | Race/ethnicity (5 categories) |
| DMDEDUC2 | education | Education level (adults) |
| DMDEDUC3 | education_child | Education level (children) |
| INDFMPIR | poverty_ratio | Family poverty income ratio |

**Survey Design Variables:**
| Raw Variable | Analytic Name | Description |
|--------------|---------------|-------------|
| SDMVPSU | psu | Primary sampling unit |
| SDMVSTRA | stratum | Sampling stratum |
| WTAL2YR | weight_allergy | 2-year allergy sample weight |

---

### Phase 2: Data Cleaning and Quality Control

#### Step 2.1: Handle Values Below LOD
```python
# For each allergen exposure variable:
# 1. Identify LOD from data dictionary
# 2. Replace values below LOD with LOD / sqrt(2)
# 3. Apply natural log transformation
# 4. Document % below LOD for each variable
```

#### Step 2.2: Create Binary Outcome Variables
```python
# Define sensitization threshold
SENSITIZATION_THRESHOLD = 0.35  # kU/L

# Create binary sensitization indicators
for each IgE variable:
    sensitized = 1 if IgE >= 0.35 else 0
    
# Create polysensitization variable
polysensitized = 1 if sum(sensitized variables) >= 3 else 0
```

#### Step 2.3: Outlier Screening
```python
# Apply strict outlier rule: |z| > 4

continuous_vars = [
    'log_der_p1', 'log_der_f1', 'log_cat', 'log_dog',
    'log_cockroach', 'log_mouse', 'log_mold',
    'age_years', 'poverty_ratio', 'log_endotoxin'
]

for var in continuous_vars:
    z_score = (df[var] - df[var].mean()) / df[var].std()
    outliers = abs(z_score) > 4
    df = df[~outliers]
    # Document: n_removed, pct_removed
```

#### Step 2.4: Categorical Level Assessment
```python
# Check frequency of categorical levels
for var in ['race_ethnicity', 'education']:
    freq = df[var].value_counts(normalize=True)
    small_levels = freq[freq < 0.05].index
    # Flag for collapsing or exclusion
```

#### Step 2.5: Missing Data Assessment
```python
# Generate missing data report
missing_report = pd.DataFrame({
    'variable': columns,
    'n_missing': df.isnull().sum(),
    'pct_missing': df.isnull().mean() * 100
})

# Exclude observations with missing required variables
analytic_df = df.dropna(subset=required_variables)
```

---

### Phase 3: STROBE Flow Diagram Construction

#### Step 3.1: Document Exclusion Counts
```
Flow Diagram Elements:
1. Total NHANES 2005-2006 participants: N = ____
2. Excluded: No dust allergen data: n = ____
3. Excluded: No IgE testing: n = ____
4. Excluded: Missing covariates: n = ____
   - Missing age: n = ____
   - Missing sex: n = ____
   - Missing race/ethnicity: n = ____
   - Missing education: n = ____
   - Missing PIR: n = ____
5. Excluded: Outliers (|z| > 4): n = ____
6. Final analytic sample: N = ____
```

#### Step 3.2: Create Visual Flow Diagram
Generate STROBE-compliant flow diagram using Python matplotlib/graphviz for inclusion in manuscript.

---

### Phase 4: Descriptive Analysis

#### Step 4.1: Table 1 - Sample Characteristics
```
Stratification: Overall, Sensitized (any), Non-sensitized

Variables to include:
- Demographics: Age, Sex, Race/ethnicity
- Socioeconomic: Education, Poverty ratio
- Allergen exposures: Geometric means and IQR for each
- Sensitization prevalence: % for each allergen
- Polysensitization: % with >= 3 sensitizations

Statistics:
- Continuous: Weighted mean (SE), median [IQR]
- Categorical: Weighted % (95% CI)
- P-values: Design-based t-tests (continuous), chi-square (categorical)
```

#### Step 4.2: Table 2 - Allergen Exposure Distributions
```
For each allergen:
- Geometric mean (95% CI)
- Percentiles: 10th, 25th, 50th, 75th, 90th
- % below LOD
- % above clinically relevant threshold (if established)

Stratification options:
- By race/ethnicity
- By poverty status (PIR < 1.0 vs >= 1.0)
```

#### Step 4.3: Figure 1 - Allergen Exposure Distributions
```
Panel A: Histograms of log-transformed allergen concentrations
Panel B: Box plots by race/ethnicity
Panel C: Correlation matrix heatmap of allergen exposures
```

#### Step 4.4: Table 3 - Sensitization Prevalence
```
Weighted prevalence (95% CI) for each allergen:
- Overall
- By age group (children vs adults)
- By race/ethnicity
- By poverty status
```

---

### Phase 5: Primary Analysis - Logistic Regression

#### Step 5.1: Unadjusted Models
```python
# For each exposure-outcome pair:
# Model: logit(sensitization) ~ log(allergen_exposure)
# Weight: WTAL2YR
# Cluster: SDMVPSU
# Strata: SDMVSTRA

primary_pairs = [
    ('log_der_p1', 'sens_dustmite'),
    ('log_der_f1', 'sens_dustmite'),
    ('log_cat', 'sens_cat'),
    ('log_dog', 'sens_dog'),
    ('log_cockroach', 'sens_cockroach'),
    ('log_mouse', 'sens_mouse'),
    ('log_mold', 'sens_mold')
]

for exposure, outcome in primary_pairs:
    model = survey_logistic(outcome ~ exposure, 
                           weights=WTAL2YR,
                           cluster=SDMVPSU,
                           strata=SDMVSTRA)
    # Extract: OR, 95% CI, p-value
```

#### Step 5.2: Demographics-Adjusted Models
```python
# Add demographic covariates
covariates_demo = ['age_years', 'sex', 'race_ethnicity']

for exposure, outcome in primary_pairs:
    model = survey_logistic(
        outcome ~ exposure + age_years + sex + C(race_ethnicity),
        weights=WTAL2YR,
        cluster=SDMVPSU,
        strata=SDMVSTRA
    )
```

#### Step 5.3: Fully Adjusted Models
```python
# Add socioeconomic covariates
covariates_full = ['age_years', 'sex', 'race_ethnicity', 
                   'education', 'poverty_ratio']

for exposure, outcome in primary_pairs:
    model = survey_logistic(
        outcome ~ exposure + age_years + sex + C(race_ethnicity) + 
                  C(education) + poverty_ratio,
        weights=WTAL2YR,
        cluster=SDMVPSU,
        strata=SDMVSTRA
    )
```

#### Step 5.4: Table 4 - Primary Results
```
Format: Odds Ratios (95% CI) per log-unit increase

Columns:
- Exposure-Outcome Pair
- Unadjusted OR (95% CI)
- Demographics-Adjusted OR (95% CI)
- Fully Adjusted OR (95% CI)
- FDR q-value

Rows: Each allergen exposure-sensitization pair
```

---

### Phase 6: Secondary Analyses

#### Step 6.1: Dose-Response Analysis (Quartiles)
```python
# Create quartile variables for each allergen exposure
for allergen in allergen_vars:
    df[f'{allergen}_quartile'] = pd.qcut(df[allergen], q=4, labels=[1,2,3,4])

# Fit models with quartile indicators
model = survey_logistic(
    outcome ~ C(allergen_quartile, Treatment(reference=1)) + covariates,
    ...
)

# Test for linear trend
model_trend = survey_logistic(
    outcome ~ allergen_quartile_ordinal + covariates,
    ...
)
```

#### Step 6.2: Table 5 - Dose-Response Results
```
Format: OR (95% CI) by exposure quartile

Columns: Q1 (ref), Q2, Q3, Q4, P-trend
Rows: Each allergen-sensitization pair
```

#### Step 6.3: Figure 2 - Dose-Response Visualization
```
Forest plot showing OR (95% CI) by quartile for each allergen
Include trend line connecting point estimates
```

#### Step 6.4: Polysensitization Analysis
```python
# Cumulative exposure score
df['cumulative_exposure'] = (
    (df['log_der_p1'] - df['log_der_p1'].mean()) / df['log_der_p1'].std() +
    (df['log_cat'] - df['log_cat'].mean()) / df['log_cat'].std() +
    (df['log_dog'] - df['log_dog'].mean()) / df['log_dog'].std() +
    (df['log_cockroach'] - df['log_cockroach'].mean()) / df['log_cockroach'].std() +
    (df['log_mouse'] - df['log_mouse'].mean()) / df['log_mouse'].std() +
    (df['log_mold'] - df['log_mold'].mean()) / df['log_mold'].std()
)

# Model
model_poly = survey_logistic(
    polysensitized ~ cumulative_exposure + covariates,
    ...
)
```

#### Step 6.5: Table 6 - Polysensitization Results
```
Predictors of polysensitization (>= 3 allergens)
- Cumulative exposure score
- Individual allergen exposures (separate rows)
```

#### Step 6.6: Endotoxin Effect Modification
```python
# Main effects + interaction
model_interaction = survey_logistic(
    outcome ~ log_allergen + log_endotoxin + log_allergen:log_endotoxin + covariates,
    ...
)

# Extract interaction p-value
# If p < 0.10, proceed to stratified analysis:
low_endotoxin = df[df['log_endotoxin'] < df['log_endotoxin'].median()]
high_endotoxin = df[df['log_endotoxin'] >= df['log_endotoxin'].median()]

# Fit separate models in each stratum
```

#### Step 6.7: Table 7 - Endotoxin Modification Results
```
Columns: Low Endotoxin OR (95% CI), High Endotoxin OR (95% CI), Interaction P
Rows: Each allergen-sensitization pair
```

#### Step 6.8: Demographic Disparity Analysis
```python
# Stratified models by race/ethnicity
for race in race_categories:
    subset = df[df['race_ethnicity'] == race]
    model = survey_logistic(outcome ~ exposure + covariates, ...)

# Stratified by poverty status
for poverty_group in ['low', 'high']:
    subset = df[(df['poverty_ratio'] < 1.0) if poverty_group == 'low' 
                else (df['poverty_ratio'] >= 1.0)]
    model = survey_logistic(outcome ~ exposure + covariates, ...)

# Formal interaction tests
model_interaction = survey_logistic(
    outcome ~ exposure * C(race_ethnicity) + covariates,
    ...
)
```

#### Step 6.9: Table 8 - Demographic Disparities
```
Stratified ORs (95% CI) by race/ethnicity and poverty status
Interaction p-values for heterogeneity
```

---

### Phase 7: Sensitivity Analyses

#### Step 7.1: Alternative LOD Handling
```python
# Rerun primary analyses with:
# a) LOD/2 substitution
# b) Exclusion of below-LOD values

for lod_method in ['sqrt2', 'half', 'exclude']:
    # Apply LOD handling
    # Refit models
    # Store results for comparison
```

#### Step 7.2: Alternative Outlier Thresholds
```python
# Rerun with |z| > 3 threshold
# Rerun with no outlier exclusion

for outlier_threshold in [3, 4, None]:
    # Apply outlier rule
    # Refit models
    # Compare sample sizes and estimates
```

#### Step 7.3: Alternative Sensitization Thresholds
```python
# Redefine sensitization at different IgE thresholds
for threshold in [0.10, 0.35, 0.70]:
    # Create new outcome variables
    # Refit primary models
    # Compare sensitivity vs specificity trade-offs
```

#### Step 7.4: Table S1 - Sensitivity Analysis Summary
```
Comparison of primary results under different analytic decisions
Columns: Primary Analysis, Alt LOD, Alt Outlier, Alt Threshold
```

---

### Phase 8: Model Diagnostics

#### Step 8.1: Multicollinearity Assessment
```python
from statsmodels.stats.outliers_influence import variance_inflation_factor

# Calculate VIF for each predictor
vif_data = pd.DataFrame()
vif_data['Variable'] = predictor_columns
vif_data['VIF'] = [variance_inflation_factor(X.values, i) 
                   for i in range(len(predictor_columns))]

# Flag VIF > 5
```

#### Step 8.2: Model Fit Assessment
```python
# Hosmer-Lemeshow test (survey-adjusted)
# AUC calculation with survey weights
from sklearn.metrics import roc_auc_score

# Weighted AUC
auc = roc_auc_score(y_true, y_pred, sample_weight=weights)
```

#### Step 8.3: Influence Diagnostics
```python
# Cook's Distance for influential observations
# Leverage values
# Document any high-influence observations
```

---

### Phase 9: Multiple Testing Correction

#### Step 9.1: Apply Benjamini-Hochberg Correction
```python
from statsmodels.stats.multitest import multipletests

# Collect all primary p-values
primary_pvalues = [...]  # 7 primary tests

# Apply FDR correction
rejected, qvalues, _, _ = multipletests(primary_pvalues, 
                                         alpha=0.05, 
                                         method='fdr_bh')

# Report both raw p and adjusted q
```

---

### Phase 10: Results Compilation

#### Step 10.1: Tables Summary
| Table | Description | Location |
|-------|-------------|----------|
| Table 1 | Sample Characteristics | Main text |
| Table 2 | Allergen Exposure Distributions | Main text |
| Table 3 | Sensitization Prevalence | Main text |
| Table 4 | Primary Regression Results | Main text |
| Table 5 | Dose-Response (Quartiles) | Main text |
| Table 6 | Polysensitization Predictors | Main text |
| Table 7 | Endotoxin Effect Modification | Main text |
| Table 8 | Demographic Disparities | Main text |
| Table S1 | Sensitivity Analyses | Supplement |
| Table S2 | Multicollinearity (VIF) | Supplement |
| Table S3 | Missing Data Patterns | Supplement |

#### Step 10.2: Figures Summary
| Figure | Description | Location |
|--------|-------------|----------|
| Figure 1 | STROBE Flow Diagram | Main text |
| Figure 2 | Allergen Exposure Distributions | Main text |
| Figure 3 | Dose-Response Forest Plot | Main text |
| Figure 4 | Stratified Results by Demographics | Main text |
| Figure S1 | Correlation Matrix of Exposures | Supplement |
| Figure S2 | Model Diagnostics | Supplement |

---

## 3. Software and Environment

### 3.1 Python Environment
```
Python >= 3.8

Required packages:
- pandas >= 1.3.0
- numpy >= 1.20.0
- scipy >= 1.7.0
- statsmodels >= 0.13.0
- matplotlib >= 3.4.0
- seaborn >= 0.11.0
```

### 3.2 Analysis Scripts
```
04-analysis/
├── 01_data_preparation.py      # Load, merge, clean data
├── 02_descriptive_stats.py     # Tables 1-3
├── 03_primary_analysis.py      # Table 4, primary regression
├── 04_dose_response.py         # Table 5, quartile analysis
├── 05_polysensitization.py     # Table 6
├── 06_effect_modification.py   # Table 7, endotoxin interaction
├── 07_disparities.py           # Table 8, stratified analyses
├── 08_sensitivity.py           # Table S1
├── 09_diagnostics.py           # VIF, model fit
├── 10_figures.py               # All figures
└── utils/
    ├── survey_functions.py     # Survey-weighted analysis helpers
    └── table_formatters.py     # Output formatting
```

### 3.3 Output Directory Structure
```
05-results/
├── tables/
│   ├── table1_characteristics.csv
│   ├── table2_exposures.csv
│   ├── table3_prevalence.csv
│   ├── table4_primary.csv
│   ├── table5_doseresponse.csv
│   ├── table6_polysensitization.csv
│   ├── table7_endotoxin.csv
│   ├── table8_disparities.csv
│   ├── tableS1_sensitivity.csv
│   └── tableS2_vif.csv
├── figures/
│   ├── figure1_strobe.png
│   ├── figure2_distributions.png
│   ├── figure3_forest.png
│   ├── figure4_stratified.png
│   └── figureS1_correlation.png
└── models/
    ├── primary_models.pkl
    └── sensitivity_models.pkl
```

---

## 4. Quality Control Checklist

### 4.1 Data Quality
- [ ] Verified merge on SEQN produces expected sample size
- [ ] Documented % below LOD for each exposure variable
- [ ] Confirmed all continuous variables screened for |z| > 4 outliers
- [ ] Verified categorical levels >= 5% or documented handling
- [ ] Missing data < 20% for all key variables (or justified)

### 4.2 Analysis Quality
- [ ] Survey design elements correctly specified (PSU, strata, weights)
- [ ] VIF < 5 for all predictors in primary models
- [ ] Model convergence achieved for all logistic regressions
- [ ] FDR correction applied to primary hypothesis tests
- [ ] Sensitivity analyses show robust results

### 4.3 Reporting Quality
- [ ] STROBE flow diagram complete with all exclusion counts
- [ ] All tables include weighted estimates and 95% CIs
- [ ] Figures have clear labels, legends, and captions
- [ ] Human-readable variable names throughout (no raw NHANES codes)
- [ ] All results interpretable by non-specialist reader

---

## 5. Timeline and Milestones

| Phase | Tasks | Estimated Duration |
|-------|-------|-------------------|
| Phase 1-2 | Data preparation and cleaning | 1-2 hours |
| Phase 3 | STROBE flow diagram | 30 minutes |
| Phase 4 | Descriptive statistics | 1 hour |
| Phase 5 | Primary regression analyses | 1-2 hours |
| Phase 6 | Secondary analyses | 2-3 hours |
| Phase 7 | Sensitivity analyses | 1-2 hours |
| Phase 8-9 | Diagnostics and corrections | 1 hour |
| Phase 10 | Results compilation | 1 hour |

**Total estimated time: 8-13 hours**

---

*Document Version: 1.0*  
*Date: 2026-02-02*
