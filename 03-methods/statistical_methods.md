# Statistical Methods

## Indoor Allergen Exposure and Allergic Sensitization: NHANES 2005-2006

---

## 1. Study Design and Population

### 1.1 Study Design
This is a cross-sectional analysis of the National Health and Nutrition Examination Survey (NHANES) 2005-2006 Allergy Component. NHANES employs a complex, multistage probability sampling design to produce nationally representative estimates of the civilian, non-institutionalized U.S. population.

### 1.2 Target Population
Participants aged 1 year and older who completed:
- Household dust allergen sample collection
- Allergen-specific IgE testing

### 1.3 Sampling Design Elements
The NHANES 2005-2006 survey design includes:
- **Primary Sampling Units (PSUs):** Counties or groups of counties (SDMVPSU)
- **Strata:** Combinations of geography and proportion of minority populations (SDMVSTRA)
- **Sample Weights:** Allergy component 2-year weights (WTAL2YR)

### 1.4 STROBE Flow Diagram
A STROBE-compliant flow diagram will be constructed detailing:
- Total NHANES 2005-2006 participants
- Participants with dust allergen measurements
- Participants with IgE testing
- Exclusions due to missing covariate data
- Exclusions due to outlier screening
- Final analytic sample size

---

## 2. Variable Definitions

### 2.1 Exposure Variables (Log-Transformed)
All dust allergen concentrations are natural log-transformed due to right-skewed distributions. Values below the limit of detection (LOD) are replaced with LOD/sqrt(2) prior to transformation.

| Variable | Description | Units |
|----------|-------------|-------|
| DSXDP1 | Dust mite (Dermatophagoides pteronyssinus, Der p 1) | U/g dust |
| DSXDF1 | Dust mite (Dermatophagoides farinae, Der f 1) | U/g dust |
| DSXFD1 | Cat allergen (Fel d 1) | U/g dust |
| DSXCF1 | Dog allergen (Can f 1) | U/g dust |
| DSXBG1 | Cockroach allergen (Bla g 1) | U/g dust |
| DSXMM1 | Mouse allergen (Mus m 1) | ng/g dust |
| DSXAA1 | Alternaria alternata (mold) | U/g dust |

**LOD Handling:** For values below the LOD, substitution with LOD/sqrt(2) provides an unbiased estimate of central tendency for log-normal distributions.

### 2.2 Outcome Variables (Binary)

#### Primary Outcomes
Allergen-specific sensitization defined as serum IgE >= 0.35 kU/L:
- Dust mite sensitization (Der p 1 or Der f 1 IgE)
- Cat sensitization (Fel d 1 IgE)
- Dog sensitization (Can f 1 IgE)
- Cockroach sensitization (Bla g 1 IgE)
- Mouse sensitization (Mus m 1 IgE)
- Alternaria sensitization (Alt a 1 IgE)

#### Secondary Outcome
- **Polysensitization:** Sensitization to >= 3 allergen classes (binary: yes/no)

### 2.3 Covariates

| Variable | Type | Coding |
|----------|------|--------|
| Age | Continuous | Years |
| Sex | Binary | Male/Female |
| Race/Ethnicity | Categorical (5-level) | Mexican American, Other Hispanic, Non-Hispanic White, Non-Hispanic Black, Other |
| Education | Ordinal | Less than high school, High school/GED, Some college, College graduate or above |
| Poverty Income Ratio (PIR) | Continuous | Ratio of family income to poverty threshold |
| Endotoxin | Continuous (log-transformed) | EU/mg dust (effect modifier) |

### 2.4 Sample Weights
**WTAL2YR** (Allergy component 2-year sample weight) will be used for all analyses to account for differential selection probabilities, nonresponse, and post-stratification adjustments.

---

## 3. Data Preprocessing

### 3.1 Outlier Screening
All continuous variables will be screened for extreme outliers using a strict z-score criterion:

**Rule:** Remove observations where |z| > 4 for any continuous variable.

This applies to:
- All log-transformed allergen exposure variables
- Age (if continuous)
- Poverty Income Ratio
- Log-transformed endotoxin levels

Outlier removal is performed prior to model fitting. The number and percentage of observations removed will be documented in the STROBE flow diagram.

### 3.2 Categorical Variable Exclusions
For categorical covariates, levels with < 5% of total observations will be:
1. Collapsed into an adjacent meaningful category, OR
2. Excluded from analysis with documentation

This primarily affects race/ethnicity categories if cell sizes are insufficient.

### 3.3 Missing Data Assessment
- Document patterns of missingness for all variables
- Assess whether missing data is likely MCAR, MAR, or MNAR
- Primary analysis: complete case analysis
- Sensitivity analysis: multiple imputation if missingness > 10%

---

## 4. Survey-Weighted Analysis Approach

### 4.1 Design Specification
All analyses will incorporate the NHANES complex survey design using:

```
- Strata: SDMVSTRA
- PSU: SDMVPSU  
- Weights: WTAL2YR
```

### 4.2 Variance Estimation
Taylor series linearization will be used for variance estimation, which is the recommended approach for NHANES data. This accounts for:
- Clustering within PSUs
- Stratification effects
- Unequal selection probabilities

### 4.3 Finite Population Correction
Standard NHANES practice: no finite population correction is applied given the large target population relative to sample size.

---

## 5. Statistical Models

### 5.1 Descriptive Statistics
- **Continuous variables:** Weighted means, standard errors, and percentiles (25th, 50th, 75th)
- **Categorical variables:** Weighted proportions with 95% confidence intervals
- Stratification by sensitization status

### 5.2 Primary Analysis: Survey-Weighted Logistic Regression

**Model Form:**
```
logit(P(Sensitization = 1)) = beta_0 + beta_1*ln(Allergen) + beta_2*Age + 
                              beta_3*Sex + beta_4*Race + beta_5*Education + 
                              beta_6*PIR
```

#### Model Building Strategy:
1. **Unadjusted Model:** Each allergen exposure predicting matched sensitization outcome
2. **Demographics-Adjusted Model:** Adding age, sex, race/ethnicity
3. **Fully Adjusted Model:** Adding education and PIR

Results reported as:
- Odds Ratios (OR) with 95% confidence intervals
- Per log-unit increase in allergen concentration
- Per interquartile range (IQR) increase

### 5.3 Secondary Analyses

#### 5.3.1 Dose-Response Analysis (Quartile Models)
Allergen concentrations categorized into exposure quartiles:
- Q1 (reference): < 25th percentile
- Q2: 25th to < 50th percentile
- Q3: 50th to < 75th percentile
- Q4: >= 75th percentile

**Linear Trend Test:** Ordinal quartile variable (1-4) tested for linear trend.

#### 5.3.2 Polysensitization Analysis
Outcome: Sensitization to >= 3 allergens

Predictors:
- Cumulative allergen exposure score (sum of standardized log-allergen levels)
- Individual allergen exposures (separate models)

#### 5.3.3 Effect Modification by Endotoxin
Multiplicative interaction terms:
```
logit(P(Y=1)) = ... + beta*ln(Allergen) + gamma*ln(Endotoxin) + 
                delta*ln(Allergen)*ln(Endotoxin)
```

Stratified analysis if interaction p < 0.10:
- Low endotoxin (< median)
- High endotoxin (>= median)

#### 5.3.4 Demographic Disparity Analysis
Stratified models by:
- Race/ethnicity
- Household income (< 1.0 PIR vs >= 1.0 PIR)

Interaction terms tested for heterogeneity across demographic groups.

---

## 6. Multiple Testing Correction

### 6.1 Primary Hypotheses
Given 7 primary exposure-outcome pairs, the Benjamini-Hochberg False Discovery Rate (FDR) procedure will be applied:
- Control FDR at q = 0.05
- Report both raw p-values and FDR-adjusted q-values

### 6.2 Secondary Analyses
- Exploratory analyses will report nominal p-values
- Significant findings (p < 0.05) will be interpreted cautiously
- Consistency of effect direction and magnitude prioritized over individual p-values

---

## 7. Sensitivity Analyses

### 7.1 Alternative LOD Substitution
- LOD/2 substitution (instead of LOD/sqrt(2))
- Complete exclusion of below-LOD values

### 7.2 Alternative Outlier Thresholds
- |z| > 3 threshold (more restrictive)
- No outlier exclusion (all observations retained)

### 7.3 Alternative Sensitization Thresholds
- IgE >= 0.10 kU/L (more sensitive)
- IgE >= 0.70 kU/L (more specific)

### 7.4 Subgroup Analyses
- Age groups: Children (1-17), Adults (18+)
- Pet ownership status (if available)
- Geographic region (if sample size permits)

### 7.5 Influence Diagnostics
- Cook's Distance for influential observations
- Leave-one-out analysis for PSUs with high leverage

### 7.6 Collinearity Assessment
- Variance Inflation Factors (VIF) for all models
- VIF > 5 triggers investigation; VIF > 10 requires remediation

---

## 8. Model Diagnostics

### 8.1 Logistic Regression Diagnostics
- Hosmer-Lemeshow goodness-of-fit test (survey-adjusted)
- Area Under the Receiver Operating Characteristic Curve (AUC)
- Predicted vs. observed probabilities by decile

### 8.2 Multicollinearity
Correlation matrix of allergen exposures; highly correlated allergens (r > 0.70) analyzed in separate models.

### 8.3 Specification Tests
- Linearity of log-allergen exposure (restricted cubic splines)
- Omitted variable tests

---

## 9. Effect Size Presentation

### 9.1 Odds Ratios
- Per log-unit increase
- Per IQR increase: OR^(IQR of log-allergen)
- Per doubling of allergen concentration: OR^(ln(2))

### 9.2 Population Attributable Fractions (Exploratory)
For significant associations, calculate weighted population attributable fractions:
```
PAF = P_e * (OR - 1) / (1 + P_e * (OR - 1))
```
where P_e is the prevalence of high exposure.

---

## 10. Reporting Standards

### 10.1 Compliance
- STROBE checklist for cross-sectional studies
- CDC/NCHS guidelines for reporting NHANES weighted analyses

### 10.2 Results Presentation
- All estimates are survey-weighted unless explicitly stated
- 95% confidence intervals for all effect estimates
- Sample sizes (unweighted n) and weighted percentages
- P-values reported to three decimal places (p < 0.001 for smaller values)

### 10.3 Tables and Figures
See Analysis Plan for detailed specifications.

---

## 11. Software Specifications

### 11.1 Primary Software
- **Python 3.x** with the following packages:
  - `pandas`: Data manipulation
  - `numpy`: Numerical operations
  - `scipy`: Statistical tests
  - `statsmodels`: Survey-weighted regression (svylogit via `GLM` with `cov_params_default='robust'`)
  - `matplotlib` and `seaborn`: Visualization

### 11.2 Survey Analysis Implementation
Python implementation using linearized variance estimation:
```python
from statsmodels.genmod.generalized_linear_model import GLM
from statsmodels.genmod import families
# Robust standard errors accounting for clustering
```

### 11.3 Reproducibility
- Random seed set for any stochastic procedures
- All code version-controlled
- Analysis log with timestamps

---

## 12. Ethical Considerations

### 12.1 Human Subjects
NHANES is approved by the NCHS Research Ethics Review Board. This secondary analysis of de-identified public-use data does not require additional IRB approval.

### 12.2 Data Access
All data obtained from public-use files available at https://wwwn.cdc.gov/nchs/nhanes/

---

*Document Version: 1.0*  
*Date: 2026-02-02*
