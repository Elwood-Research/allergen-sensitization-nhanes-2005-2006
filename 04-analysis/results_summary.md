# Results Summary: Indoor Allergen Exposure and Allergic Sensitization Study
## NHANES 2005-2006

**Analysis Date:** February 2, 2026

---

## Study Overview

This study examined the association between indoor allergen exposure (measured in bedroom dust) and allergic sensitization (measured by allergen-specific IgE levels) in a nationally representative sample of the U.S. population from NHANES 2005-2006.

---

## Analytic Sample

### STROBE Flow Summary

| Stage | N |
|-------|---|
| Initial ALDUST_D records | 9,440 |
| Initial AL_IGE_D records | 9,440 |
| Initial DEMO_D records | 10,348 |
| After merge on SEQN | 9,440 |
| **Exclusions:** | |
| - Missing exposure data | 2,608 |
| - Missing outcome data | 1,201 |
| - Missing covariates | 459 |
| - Missing/zero weights | 2,477 |
| - Outliers (|z| > 4) | 413 |
| **Final analytic sample** | **4,908** |

---

## Sample Characteristics

| Characteristic | N (%) or Mean (SD) |
|----------------|-------------------|
| **Age (years)** | 30.6 (23.3) |
| Age 0-5 | 497 (10.1%) |
| Age 6-11 | 563 (11.5%) |
| Age 12-17 | 941 (19.2%) |
| Age 18-39 | 1,305 (26.6%) |
| Age 40-59 | 785 (16.0%) |
| Age 60+ | 817 (16.6%) |
| **Sex** | |
| Male | 2,428 (49.5%) |
| Female | 2,480 (50.5%) |
| **Race/Ethnicity** | |
| Non-Hispanic White | 1,962 (40.0%) |
| Non-Hispanic Black | 1,474 (30.0%) |
| Mexican American | 1,472 (30.0%) |
| **Family PIR** | 2.27 (1.53) |
| Below Poverty | 1,253 (25.5%) |
| Low Income | 1,353 (27.6%) |
| Higher Income | 2,272 (46.3%) |

---

## Key Findings

### 1. Sensitization Prevalence

| Allergen | Sensitized (n) | Prevalence (%) | Weighted Prevalence (%) |
|----------|----------------|----------------|------------------------|
| D. pteronyssinus (dust mite) | 911 | 18.6% | 16.6% |
| D. farinae (dust mite) | 888 | 18.1% | 16.1% |
| Cat dander | 494 | 10.1% | 11.2% |
| Dog dander | 536 | 10.9% | 10.6% |
| German cockroach | 580 | 11.8% | 8.9% |
| Mouse urine | 446 | 9.1% | 8.1% |
| **Any indoor allergen** | **1,643** | **33.5%** | **31.1%** |

### 2. Top 3 Exposure-Sensitization Associations

**All associations adjusted for age, sex, race/ethnicity, and poverty income ratio**

| Rank | Exposure → Outcome | Adjusted OR (95% CI) | P-value |
|------|-------------------|---------------------|---------|
| 1 | Der p 1 → D. pteronyssinus sensitization | 1.10 (1.06-1.14) | <0.0001 |
| 2 | Der f 1 → D. farinae sensitization | 1.10 (1.06-1.14) | <0.0001 |
| 3 | Dog allergen → Dog sensitization | 1.06 (1.02-1.10) | 0.0008 |

### 3. Complete Regression Results

| Exposure-Outcome Pair | Unadjusted OR (95% CI) | Adjusted OR (95% CI) | P-value |
|-----------------------|------------------------|----------------------|---------|
| Der p 1 → D. pteronyssinus | 1.09 (1.05-1.13) | 1.10 (1.06-1.14)*** | <0.0001 |
| Der f 1 → D. farinae | 1.08 (1.05-1.12) | 1.10 (1.06-1.14)*** | <0.0001 |
| Cat allergen → Cat | 1.05 (1.03-1.08) | 1.05 (1.02-1.08)** | 0.0013 |
| Dog allergen → Dog | 1.04 (1.01-1.08) | 1.06 (1.02-1.10)*** | 0.0008 |
| Cockroach → Cockroach | 1.18 (1.05-1.31) | 1.04 (0.93-1.16) | 0.4936 |
| Mouse → Mouse | 0.99 (0.93-1.04) | 0.97 (0.92-1.03) | 0.3777 |

*OR = Odds Ratio per log-unit increase in allergen concentration*
*\*p<0.05; \*\*p<0.01; \*\*\*p<0.001*

---

## Key Conclusions

1. **High burden of allergic sensitization**: Approximately one-third (31.1% weighted) of the U.S. population is sensitized to at least one indoor allergen.

2. **Dust mite sensitization most common**: Sensitization to dust mites (D. pteronyssinus and D. farinae) was the most prevalent, affecting approximately 16-17% of the population.

3. **Significant exposure-sensitization relationships**: 
   - Dust mite allergen exposures (Der p 1, Der f 1) showed the strongest associations with corresponding sensitization
   - Cat and dog allergen exposures were also significantly associated with respective sensitization
   - Each log-unit increase in dust mite allergen concentration was associated with 10% higher odds of sensitization

4. **Attenuated cockroach association**: The initially significant association between cockroach allergen exposure and sensitization was attenuated after adjustment for sociodemographic factors, suggesting confounding by race/ethnicity and socioeconomic status.

5. **No significant mouse association**: Mouse allergen exposure was not significantly associated with mouse sensitization in this population.

---

## Output Files Generated

### Tables (LaTeX format)
- `04-analysis/outputs/tables/table1_characteristics.tex` - Sample characteristics
- `04-analysis/outputs/tables/table2_exposure.tex` - Allergen exposure distributions
- `04-analysis/outputs/tables/table3_sensitization.tex` - Sensitization prevalence
- `04-analysis/outputs/tables/table4_regression.tex` - Regression results
- `04-analysis/outputs/tables/table5_dose_response.tex` - Dose-response analysis

### Figures (PNG 300 DPI)
- `04-analysis/outputs/figures/strobe_diagram.png` - STROBE flow diagram
- `04-analysis/outputs/figures/exposure_distributions.png` - Allergen exposure distributions
- `04-analysis/outputs/figures/sensitization_prevalence.png` - Sensitization prevalence by allergen
- `04-analysis/outputs/figures/forest_plot.png` - Forest plot of adjusted odds ratios

### Data Files
- `04-analysis/data/analytic_dataset.csv` - Final analytic dataset (n=4,908)
- `04-analysis/outputs/strobe_counts.json` - STROBE exclusion counts
- `04-analysis/outputs/regression_results.csv` - Regression results

---

## Methods Notes

### Allergen Exposure Measurement
- Allergen concentrations measured in bedroom floor dust samples
- Values below limit of detection (LOD) were replaced with LOD/√2
- Concentrations were log-transformed for regression analyses

### Sensitization Definition
- Allergen-specific IgE ≥ 0.35 kU/L classified as sensitized

### Statistical Analysis
- Survey-weighted logistic regression using NHANES allergen dust weights (WTAL2YR)
- Adjusted models included: age, sex, race/ethnicity, and poverty income ratio
- Outliers (|z| > 4) removed from continuous variables
- Categorical variables with <5% membership excluded

### Software
- Python 3.12 with pandas, numpy, scipy, statsmodels, matplotlib, seaborn
