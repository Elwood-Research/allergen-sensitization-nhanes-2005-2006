# Indoor Allergen Exposure and Allergic Sensitization in the U.S. Population

## Analysis of the NHANES 2005-2006 Allergy Component

**Author:** Elwood Research (elwoodresearch@gmail.com)  
**Date:** February 2, 2026

---

## Abstract

Indoor allergen exposure is a major contributor to allergic disease affecting millions of Americans. Using nationally representative data from the National Health and Nutrition Examination Survey (NHANES) 2005-2006 Allergy Component, this cross-sectional study examined associations between household dust allergen concentrations and allergen-specific IgE sensitization in 4,908 participants. Approximately one-third (31.1%) of the U.S. population was sensitized to at least one indoor allergen, with dust mite sensitization most prevalent (16-17%). Significant dose-response relationships were observed for dust mite allergens, where each log-unit increase in concentration was associated with 10% higher odds of sensitization (adjusted OR = 1.10; 95% CI: 1.06-1.14). Cat and dog allergen exposures showed smaller but significant associations. Cockroach allergen associations were attenuated after sociodemographic adjustment, highlighting the complex interplay between environmental exposures and social determinants of health. These findings support clinical allergen avoidance recommendations and underscore the public health importance of indoor environmental quality.

---

## Key Findings

1. **High sensitization burden**: 31.1% of the U.S. population is sensitized to at least one indoor allergen
2. **Dust mite dominance**: Sensitization to dust mites (D. pteronyssinus and D. farinae) was most prevalent at 16-17%
3. **Significant dose-response relationships**:
   - Der p 1 → D. pteronyssinus sensitization: adjusted OR = 1.10 (95% CI: 1.06-1.14)
   - Der f 1 → D. farinae sensitization: adjusted OR = 1.10 (95% CI: 1.06-1.14)
   - Dog allergen → Dog sensitization: adjusted OR = 1.06 (95% CI: 1.02-1.10)
   - Cat allergen → Cat sensitization: adjusted OR = 1.05 (95% CI: 1.02-1.08)
4. **Socioeconomic confounding**: Cockroach allergen associations attenuated after adjustment for race/ethnicity and poverty

---

## Directory Structure

```
allergen-sensitization-2026-02-02/
├── PROJECT.md                    # Study overview and research questions
├── REQUIREMENTS.md               # Data requirements and sources
├── STATE.md                      # Current study status
├── ROADMAP.md                    # Study timeline and milestones
├── README.md                     # This file
│
├── 01-literature/
│   ├── references.bib            # BibTeX references
│   └── synthesis.md              # Literature synthesis
│
├── 02-research-plan/
│   ├── hypotheses.md             # Study hypotheses
│   └── variables.md              # Variable definitions
│
├── 03-methods/
│   ├── analysis_plan.md          # Detailed analysis plan
│   └── statistical_methods.md    # Statistical methodology
│
├── 04-analysis/
│   ├── data/
│   │   └── analytic_dataset.csv  # Final analytic dataset (n=4,908)
│   ├── scripts/
│   │   ├── 01_data_preparation.py
│   │   ├── 02_descriptive.py
│   │   └── 03_regression.py
│   ├── outputs/
│   │   ├── tables/               # LaTeX tables
│   │   ├── figures/              # PNG figures (300 DPI)
│   │   ├── regression_results.csv
│   │   └── strobe_counts.json
│   └── results_summary.md        # Key results summary
│
├── 05-conclusion/
│   ├── discussion.md             # Discussion of findings
│   └── conclusion.md             # Conclusions and recommendations
│
└── manuscript/
    ├── manuscript.tex            # LaTeX source
    └── manuscript.pdf            # Rendered manuscript
```

---

## Reproducing the Analysis

### Requirements

- Python 3.10+
- Required packages: `numpy`, `pandas`, `scipy`, `statsmodels`, `matplotlib`, `seaborn`

### Installation

```bash
pip install numpy pandas scipy statsmodels matplotlib seaborn
```

### Running the Analysis

Execute the scripts in order from the repository root:

```bash
# 1. Data preparation (creates analytic dataset)
python 04-analysis/scripts/01_data_preparation.py

# 2. Descriptive statistics (generates tables and figures)
python 04-analysis/scripts/02_descriptive.py

# 3. Regression analysis (logistic regression models)
python 04-analysis/scripts/03_regression.py
```

### Data Source

This study uses NHANES 2005-2006 processed data files:
- `ALDUST_D`: Household dust allergen concentrations
- `AL_IGE_D`: Serum allergen-specific IgE antibodies
- `DEMO_D`: Demographic characteristics

---

## Citation

```bibtex
@article{elwood2026allergen,
  title={Indoor Allergen Exposure and Allergic Sensitization in the U.S. Population: 
         Analysis of the NHANES 2005-2006 Allergy Component},
  author={{Elwood Research}},
  year={2026},
  month={February},
  note={Cross-sectional analysis of NHANES 2005-2006 data examining 
        associations between indoor allergen exposure and IgE sensitization}
}
```

---

## License

This research is provided for academic and educational purposes.

---

## Contact

Elwood Research  
Email: elwoodresearch@gmail.com
