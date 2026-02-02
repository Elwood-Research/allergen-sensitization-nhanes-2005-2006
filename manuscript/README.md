# Manuscript: Indoor Allergen Exposure and Allergic Sensitization

## Study Overview

This manuscript reports the findings from a cross-sectional analysis of the NHANES 2005-2006 Allergy Component, examining associations between indoor allergen concentrations in bedroom dust and allergen-specific IgE sensitization in the U.S. population.

## Key Results

- **Final Sample Size:** n = 4,908 participants
- **Overall Sensitization Prevalence:** 31.1% (weighted) sensitized to at least one indoor allergen
- **Most Prevalent Sensitization:** Dust mites (16-17%), followed by cat (11.2%) and dog (10.6%)

### Significant Associations (Adjusted Models)

| Exposure | Outcome | Adjusted OR (95% CI) | P-value |
|----------|---------|---------------------|---------|
| Der p 1 (Dust Mite) | D. pteronyssinus Sensitization | 1.10 (1.06-1.14) | <0.0001 |
| Der f 1 (Dust Mite) | D. farinae Sensitization | 1.10 (1.06-1.14) | <0.0001 |
| Dog Allergen | Dog Sensitization | 1.06 (1.02-1.10) | 0.0008 |
| Cat Allergen | Cat Sensitization | 1.05 (1.02-1.08) | 0.0013 |

### Non-Significant Associations

- **Cockroach Allergen:** OR = 1.04 (0.93-1.16), p = 0.49 (attenuated after adjustment)
- **Mouse Allergen:** OR = 0.97 (0.92-1.03), p = 0.38

## Files

- `manuscript.tex` - LaTeX source file
- `manuscript.pdf` - Compiled PDF manuscript (21 pages)
- `tex_packages.txt` - List of required LaTeX packages

## Compilation

The manuscript was compiled using TinyTeX with the following commands:

```bash
export PATH="$HOME/.TinyTeX/bin/x86_64-linux:$PATH"
cd manuscript/
pdflatex manuscript.tex
bibtex manuscript
pdflatex manuscript.tex
pdflatex manuscript.tex
```

Or use latexmk:

```bash
latexmk -pdf manuscript.tex
```

## External Dependencies

The manuscript references:
- Bibliography: `../01-literature/references.bib`
- Tables: `../04-analysis/outputs/tables/table*.tex`
- Figures: `../04-analysis/outputs/figures/*.png`

## Citation

Elwood Research. (2026). Indoor Allergen Exposure and Allergic Sensitization in the U.S. Population: Analysis of the NHANES 2005-2006 Allergy Component.

## Contact

Elwood Research  
Email: elwoodresearch@gmail.com
