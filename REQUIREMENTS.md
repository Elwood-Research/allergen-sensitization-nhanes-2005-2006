# Requirements Specification

## Data Requirements

### Primary Datasets (with documentation)

| Dataset | Variables Needed | Purpose |
|---------|-----------------|---------|
| ALDUST_D | DSXBG1, DSXBG2, DSXCF1, DSXFD1, DSXDP1, DSXDF1, DSXMM1, DSXRN1, DSXAA1, DSXAF1, DSXEND, WTAL2YR | Dust allergen concentrations and weights |
| AL_IGE_D | LBXIGE, LBXID1, LBXID2, LBXIE1, LBXIE5, LBXII6, LBXIM6, plus comment codes | Total and specific IgE antibodies |
| AGQ_D | AGQ010, AGQ030, AGQ040, AGQ060, AGQ070, AGQ090, AGQ150 | Self-reported allergic conditions |
| DEMO_D | SEQN, RIAGENDR, RIDAGEYR, RIDRETH1, DMDEDUC2, INDFMPIR | Demographics and SES |

### Merging Strategy
- Merge all datasets on SEQN (Respondent Sequence Number)
- Use WTAL2YR (dust allergen subsample weight) for analysis
- Restrict to participants with complete data on key exposures and outcomes

## Variable Specifications

### Exposure Variables (ALDUST_D)

| Variable | Label | Units | Notes |
|----------|-------|-------|-------|
| DSXBG1 | Cockroach Bla g 1 | U/mL | German cockroach |
| DSXBG2 | Cockroach Bla g 2 | ng/mL | German cockroach |
| DSXCF1 | Dog Can f 1 | ng/mL | Dog dander |
| DSXFD1 | Cat Fel d 1 | ng/mL | Cat dander |
| DSXDP1 | Dust mite Der p 1 | ng/mL | D. pteronyssinus |
| DSXDF1 | Dust mite Der f 1 | ng/mL | D. farinae |
| DSXMM1 | Mouse Mus m 1 | ng/mL | Mouse urine |
| DSXRN1 | Rat Rat n 1 | ng/mL | Rat allergen |
| DSXAA1 | Alternaria Alt a 1 | ng/mL | Mold |
| DSXAF1 | Aspergillus | ng/mL | Mold |
| DSXEND | Endotoxin | EU/mL | Bacterial lipopolysaccharide |

### Outcome Variables (AL_IGE_D)

| Variable | Label | Units | Sensitization Threshold |
|----------|-------|-------|------------------------|
| LBXIGE | Total serum IgE | kU/L | Elevated if ≥100 kU/L |
| LBXID1 | D. pteronyssinus IgE | kU/L | ≥0.35 kU/L = sensitized |
| LBXID2 | D. farinae IgE | kU/L | ≥0.35 kU/L = sensitized |
| LBXIE1 | Cat IgE | kU/L | ≥0.35 kU/L = sensitized |
| LBXIE5 | Dog IgE | kU/L | ≥0.35 kU/L = sensitized |
| LBXII6 | Cockroach IgE | kU/L | ≥0.35 kU/L = sensitized |
| LBXIM6 | Alternaria IgE | kU/L | ≥0.35 kU/L = sensitized |

### Covariates (DEMO_D, AGQ_D)

| Variable | Label | Coding |
|----------|-------|--------|
| RIDAGEYR | Age in years | Continuous |
| RIAGENDR | Sex | 1=Male, 2=Female |
| RIDRETH1 | Race/ethnicity | 1=Mex-Am, 2=Other Hisp, 3=NH White, 4=NH Black, 5=Other |
| DMDEDUC2 | Education (20+) | 1-5 scale |
| INDFMPIR | Family income/poverty ratio | Continuous |
| AGQ010 | Hay fever diagnosis | 1=Yes, 2=No |
| AGQ040 | Allergy diagnosis | 1=Yes, 2=No |

## Exclusion Criteria

1. Missing allergen dust data (AADEXSTS ≠ 1 or 2)
2. Missing serum IgE data
3. Age <1 year
4. Outliers: |z| > 4 for continuous variables

## Sample Size Expectations

- ALDUST_D: ~6,963 participants with complete/partial data
- AL_IGE_D: ~8,336 participants with IgE data
- Expected analytic sample: ~5,000-6,000 after exclusions

## Software Requirements

- Python 3.x with: pandas, numpy, scipy, statsmodels, matplotlib, seaborn
- LaTeX for manuscript compilation (pdflatex or latexmk)

## Output Requirements

1. STROBE flow diagram (PNG, 300 DPI)
2. Descriptive tables (LaTeX format)
3. Forest plots of exposure-sensitization associations
4. Dose-response curves
5. Stratified analyses by demographics
6. Manuscript PDF (APA formatted)
