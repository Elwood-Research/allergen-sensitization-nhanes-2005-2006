# Hypotheses: Indoor Allergen Exposure and Allergic Sensitization

## NHANES 2005-2006 Allergy Component Study

---

## Primary Hypothesis

**H1: Higher household dust allergen concentrations are positively associated with allergen-specific IgE sensitization in U.S. individuals aged 1-150 years.**

Specifically, individuals exposed to elevated levels of indoor allergens in household dust (dust mites, pet dander, cockroach, mold) will demonstrate significantly higher odds of serum IgE sensitization (>=0.35 kU/L) to the corresponding allergens, after adjusting for demographic and socioeconomic factors.

---

## Secondary Hypotheses

### H2: Dose-Response Relationship
**Higher concentrations of specific allergens in household dust demonstrate a dose-response relationship with corresponding allergen-specific IgE sensitization.**

- Dust mite allergen concentrations above established thresholds (>=2 microg/g for Der p 1/Der f 1) will be associated with significantly increased odds of dust mite IgE sensitization.
- Cockroach allergen (Bla g 1, Bla g 2) concentrations above 8 U/g will be associated with increased cockroach IgE sensitization.
- Cat (Fel d 1) and dog (Can f 1) allergen levels will show graded associations with pet dander sensitization.

### H3: Polysensitization Burden
**Cumulative indoor allergen exposure is positively associated with polysensitization (sensitization to multiple allergens).**

Individuals with detectable levels of multiple allergen types in household dust (>=3 allergen categories) will have significantly higher rates of polysensitization compared to those with exposure to fewer allergen types.

### H4: Demographic Disparities
**The association between indoor allergen exposure and sensitization varies by race/ethnicity and socioeconomic status.**

- Non-Hispanic Black and Mexican American participants will demonstrate higher indoor allergen exposure levels for pest-related allergens (cockroach, mouse, rat).
- Lower income households (poverty income ratio <1.0) will show stronger exposure-sensitization associations due to housing quality differences.
- These disparities will persist after adjustment for housing characteristics.

### H5: Endotoxin Modifies Sensitization Risk
**Household endotoxin levels modify the relationship between allergen exposure and IgE sensitization.**

High endotoxin environments may exhibit altered (either enhanced or attenuated) associations between allergen concentrations and sensitization, consistent with the hygiene hypothesis or adjuvant effects of innate immune activation.

---

## Testable Predictions

### For Primary Hypothesis (H1):
1. Participants with detectable dust mite allergens in bed dust will have >=1.5x higher odds of dust mite IgE sensitization compared to those with undetectable levels.
2. Cat allergen (Fel d 1) concentrations in the highest tertile will predict cat IgE sensitization with OR >=2.0.
3. Cockroach allergen exposure above the detection threshold will be significantly associated with cockroach IgE positivity.

### For Dose-Response (H2):
1. Logistic regression models will demonstrate statistically significant linear trends (p-trend <0.05) across allergen concentration quartiles for corresponding sensitization outcomes.
2. Sensitization prevalence will increase monotonically across exposure categories (low, medium, high) for at least 4 of 6 allergen-sensitization pairs.

### For Polysensitization (H3):
1. The count of detectable allergen types in household dust will positively correlate with the count of positive allergen-specific IgE tests (Spearman rho >=0.15, p<0.05).
2. Participants in the highest quartile of total allergen burden will have >=2x odds of being polysensitized (>=3 positive IgE tests).

### For Disparities (H4):
1. Geometric mean cockroach allergen concentrations will be >=2x higher in Non-Hispanic Black households compared to Non-Hispanic White households.
2. The exposure-sensitization association will be significantly modified by poverty income ratio (interaction p<0.10).
3. Race/ethnicity will remain a significant predictor of certain allergen exposures after adjustment for income and education.

### For Endotoxin Modification (H5):
1. Stratified analyses by endotoxin tertiles will reveal heterogeneous allergen-sensitization associations (heterogeneity p<0.10).
2. High endotoxin exposure may attenuate the allergen-sensitization relationship for at least one allergen type (protective or Th1-skewing effect).

---

## Null Hypotheses

- **H1-null:** There is no significant association between household dust allergen concentrations and corresponding IgE sensitization after adjustment for covariates.
- **H2-null:** Allergen exposure-sensitization relationships do not demonstrate dose-response patterns.
- **H3-null:** Polysensitization rates are independent of cumulative indoor allergen exposure.
- **H4-null:** Exposure-sensitization associations do not vary by demographic or socioeconomic factors.
- **H5-null:** Endotoxin levels do not modify allergen-sensitization relationships.

---

## Statistical Framework

| Hypothesis | Analytic Approach | Key Outcome | Sample Weight |
|------------|-------------------|-------------|---------------|
| H1 | Multivariable logistic regression | Allergen-specific IgE >=0.35 kU/L | WTAL2YR |
| H2 | Trend tests across exposure quartiles | Sensitization prevalence | WTAL2YR |
| H3 | Poisson/negative binomial regression | Count of positive IgE tests | WTAL2YR |
| H4 | Stratified analyses + interaction terms | ORs by subgroup | WTAL2YR |
| H5 | Multiplicative interaction models | Allergen x endotoxin interaction | WTAL2YR |

---

## Expected Clinical/Public Health Significance

1. **Exposure thresholds:** Identify actionable allergen concentration levels for environmental remediation guidance.
2. **High-risk populations:** Define demographic groups with elevated dual burden of exposure and sensitization.
3. **Housing interventions:** Provide evidence base for targeted allergen reduction strategies in vulnerable communities.
4. **Polysensitization risk:** Characterize the indoor environment's contribution to multiple allergic sensitizations.

---

*Document created: 2026-02-02*
*NHANES Cycle: 2005-2006*
*Status: Ready for methods development*
