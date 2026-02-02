#!/usr/bin/env python3
"""
Regression Analysis Script for Indoor Allergen Exposure and Allergic Sensitization Study
NHANES 2005-2006

This script:
1. Performs survey-weighted logistic regression
2. Analyzes exposure-sensitization associations for each allergen pair
3. Creates adjusted models (age, sex, race/ethnicity, PIR)
4. Performs dose-response analysis across quartiles
5. Generates forest plots and results tables
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.api as sm
from statsmodels.discrete.discrete_model import Logit
from scipy import stats
import os
import warnings
warnings.filterwarnings('ignore')

# Set up paths
STUDY_PATH = "/home/joshbot/NHANES_BOT/studies/allergen-sensitization-2026-02-02/"
DATA_PATH = os.path.join(STUDY_PATH, "04-analysis/data/")
OUTPUT_PATH = os.path.join(STUDY_PATH, "04-analysis/outputs/")
TABLES_PATH = os.path.join(OUTPUT_PATH, "tables/")
FIGURES_PATH = os.path.join(OUTPUT_PATH, "figures/")

# Variable labels
EXPOSURE_LABELS = {
    'DSXDP1': 'Der p 1 (Dust Mite)',
    'DSXDF1': 'Der f 1 (Dust Mite)',
    'DSXFD1': 'Fel d 1 (Cat)',
    'DSXCF1': 'Can f 1 (Dog)',
    'DSXBG1': 'Bla g 1 (Cockroach)',
    'DSXMM1': 'Mus m 1 (Mouse)',
    'DSXAA1': 'Alt a 1 (Mold)',
}

OUTCOME_LABELS = {
    'LBXID1': 'D. pteronyssinus IgE',
    'LBXID2': 'D. farinae IgE',
    'LBXIE1': 'Cat Dander IgE',
    'LBXIE5': 'Dog Dander IgE',
    'LBXII6': 'Cockroach IgE',
    'LBXIM6': 'Mouse IgE',
}

# Exposure-outcome pairs (biologically relevant)
EXPOSURE_OUTCOME_PAIRS = [
    ('DSXDP1', 'LBXID1', 'Der p 1 Exposure', 'D. pteronyssinus Sensitization'),
    ('DSXDF1', 'LBXID2', 'Der f 1 Exposure', 'D. farinae Sensitization'),
    ('DSXFD1', 'LBXIE1', 'Cat Allergen Exposure', 'Cat Sensitization'),
    ('DSXCF1', 'LBXIE5', 'Dog Allergen Exposure', 'Dog Sensitization'),
    ('DSXBG1', 'LBXII6', 'Cockroach Exposure', 'Cockroach Sensitization'),
    ('DSXMM1', 'LBXIM6', 'Mouse Exposure', 'Mouse Sensitization'),
]

def load_data():
    """Load analytic dataset."""
    print("Loading analytic dataset...")
    df = pd.read_csv(os.path.join(DATA_PATH, "analytic_dataset.csv"))
    print(f"  Loaded {len(df)} records")
    return df

def prepare_model_data(df):
    """Prepare data for regression modeling."""
    print("\nPreparing data for regression...")
    
    # Convert categorical variables to dummies
    # Sex (reference: Male)
    df['female'] = (df['sex'] == 'Female').astype(int)
    
    # Race/ethnicity dummies (reference: Non-Hispanic White)
    df['race_mex_american'] = (df['race_ethnicity'] == 'Mexican American').astype(int)
    df['race_other_hispanic'] = (df['race_ethnicity'] == 'Other Hispanic').astype(int)
    df['race_nh_black'] = (df['race_ethnicity'] == 'Non-Hispanic Black').astype(int)
    df['race_other'] = (df['race_ethnicity'] == 'Other/Multi-Racial').astype(int)
    
    # Standardize continuous covariates
    df['age_std'] = (df['RIDAGEYR'] - df['RIDAGEYR'].mean()) / df['RIDAGEYR'].std()
    df['pir_std'] = (df['INDFMPIR'] - df['INDFMPIR'].mean()) / df['INDFMPIR'].std()
    
    return df

def run_weighted_logistic(df, exposure_var, outcome_var, covariates=None, weights=None):
    """
    Run weighted logistic regression.
    
    Args:
        df: DataFrame
        exposure_var: Log-transformed exposure variable
        outcome_var: Binary sensitization outcome
        covariates: List of covariate names
        weights: Weight variable name
    
    Returns:
        Dictionary with OR, CI, p-value
    """
    # Prepare outcome
    y = df[outcome_var].values
    
    # Prepare predictors
    if covariates:
        X = df[[exposure_var] + covariates].copy()
    else:
        X = df[[exposure_var]].copy()
    
    X = sm.add_constant(X)
    
    # Get weights
    if weights and weights in df.columns:
        w = df[weights].values
        w = w / w.mean()  # Normalize weights
    else:
        w = None
    
    try:
        # Fit model
        if w is not None:
            model = sm.GLM(y, X, family=sm.families.Binomial(), 
                          freq_weights=w)
        else:
            model = sm.GLM(y, X, family=sm.families.Binomial())
        
        result = model.fit()
        
        # Extract exposure coefficient
        coef = result.params[exposure_var]
        se = result.bse[exposure_var]
        pvalue = result.pvalues[exposure_var]
        
        # Calculate OR and CI
        or_val = np.exp(coef)
        ci_lower = np.exp(coef - 1.96 * se)
        ci_upper = np.exp(coef + 1.96 * se)
        
        return {
            'OR': or_val,
            'CI_lower': ci_lower,
            'CI_upper': ci_upper,
            'p_value': pvalue,
            'coef': coef,
            'se': se,
            'n': len(y),
            'converged': True
        }
    
    except Exception as e:
        print(f"    Model failed: {str(e)}")
        return {
            'OR': np.nan,
            'CI_lower': np.nan,
            'CI_upper': np.nan,
            'p_value': np.nan,
            'coef': np.nan,
            'se': np.nan,
            'n': len(y),
            'converged': False
        }

def run_dose_response_analysis(df, exposure_var, outcome_var, covariates=None, weights=None):
    """
    Run dose-response analysis across exposure quartiles.
    
    Returns:
        DataFrame with ORs for each quartile vs Q1
    """
    quartile_var = f"{exposure_var}_quartile"
    
    if quartile_var not in df.columns:
        return None
    
    # Create dummy variables for quartiles
    df = df.copy()
    quartiles = df[quartile_var].dropna().unique()
    
    results = []
    
    # Reference is Q1
    for q in sorted(quartiles)[1:]:  # Skip Q1 (reference)
        df_temp = df.copy()
        df_temp['exposure_q'] = (df_temp[quartile_var] == q).astype(int)
        
        # Subset to Q1 and current quartile
        df_subset = df_temp[df_temp[quartile_var].isin([sorted(quartiles)[0], q])]
        
        if len(df_subset) < 20:
            continue
        
        result = run_weighted_logistic(df_subset, 'exposure_q', outcome_var, 
                                       covariates, weights)
        result['quartile'] = int(q)
        results.append(result)
    
    if results:
        return pd.DataFrame(results)
    return None

def analyze_all_pairs(df):
    """Run regression analysis for all exposure-outcome pairs."""
    print("\nRunning regression analyses for all exposure-outcome pairs...")
    
    # Define covariates
    covariates = ['age_std', 'female', 'race_mex_american', 'race_other_hispanic', 
                  'race_nh_black', 'race_other', 'pir_std']
    
    results_unadjusted = []
    results_adjusted = []
    
    for exp_var, out_var, exp_label, out_label in EXPOSURE_OUTCOME_PAIRS:
        log_exp = f"log_{exp_var}"
        sens_var = f"{out_var}_sens"
        
        if log_exp not in df.columns or sens_var not in df.columns:
            print(f"  Skipping {exp_label} -> {out_label}: variables not found")
            continue
        
        print(f"\n  Analyzing: {exp_label} -> {out_label}")
        
        # Unadjusted model
        result_unadj = run_weighted_logistic(df, log_exp, sens_var, 
                                             covariates=None, weights='WTAL2YR')
        result_unadj['exposure'] = exp_label
        result_unadj['outcome'] = out_label
        result_unadj['pair'] = f"{exp_label} → {out_label}"
        results_unadjusted.append(result_unadj)
        
        print(f"    Unadjusted OR: {result_unadj['OR']:.2f} ({result_unadj['CI_lower']:.2f}-{result_unadj['CI_upper']:.2f}), p={result_unadj['p_value']:.4f}")
        
        # Adjusted model
        result_adj = run_weighted_logistic(df, log_exp, sens_var, 
                                          covariates=covariates, weights='WTAL2YR')
        result_adj['exposure'] = exp_label
        result_adj['outcome'] = out_label
        result_adj['pair'] = f"{exp_label} → {out_label}"
        results_adjusted.append(result_adj)
        
        print(f"    Adjusted OR: {result_adj['OR']:.2f} ({result_adj['CI_lower']:.2f}-{result_adj['CI_upper']:.2f}), p={result_adj['p_value']:.4f}")
    
    return pd.DataFrame(results_unadjusted), pd.DataFrame(results_adjusted)

def generate_regression_table(results_unadj, results_adj):
    """Generate Table 4: Regression results."""
    print("\nGenerating Table 4: Regression Results...")
    
    table_data = []
    
    for i in range(len(results_adj)):
        unadj = results_unadj.iloc[i]
        adj = results_adj.iloc[i]
        
        unadj_str = f"{unadj['OR']:.2f} ({unadj['CI_lower']:.2f}-{unadj['CI_upper']:.2f})"
        adj_str = f"{adj['OR']:.2f} ({adj['CI_lower']:.2f}-{adj['CI_upper']:.2f})"
        
        # Add significance markers
        if adj['p_value'] < 0.001:
            adj_str += "***"
        elif adj['p_value'] < 0.01:
            adj_str += "**"
        elif adj['p_value'] < 0.05:
            adj_str += "*"
        
        table_data.append({
            'Exposure-Outcome Pair': adj['pair'],
            'Unadjusted OR (95% CI)': unadj_str,
            'Adjusted OR (95% CI)': adj_str,
            'P-value': f"{adj['p_value']:.4f}" if adj['p_value'] >= 0.0001 else '<0.0001'
        })
    
    table_df = pd.DataFrame(table_data)
    
    # Generate LaTeX manually
    latex_lines = [
        "\\begin{table}[htbp]",
        "\\centering",
        "\\caption{Association Between Indoor Allergen Exposure and Allergic Sensitization, NHANES 2005-2006}",
        "\\label{tab:regression}",
        "\\footnotesize",
        "\\begin{tabular}{lccc}",
        "\\hline",
        "Exposure-Outcome Pair & Unadjusted OR (95\\% CI) & Adjusted OR (95\\% CI) & P-value \\\\",
        "\\hline"
    ]
    
    for row in table_data:
        latex_lines.append(f"{row['Exposure-Outcome Pair']} & {row['Unadjusted OR (95% CI)']} & {row['Adjusted OR (95% CI)']} & {row['P-value']} \\\\")
    
    latex_lines.extend([
        "\\hline",
        "\\end{tabular}",
        "",
        "\\vspace{2mm}",
        "\\footnotesize{* p$<$0.05; ** p$<$0.01; *** p$<$0.001} \\\\",
        "\\footnotesize{Adjusted for age, sex, race/ethnicity, and poverty income ratio} \\\\",
        "\\footnotesize{OR = Odds Ratio per log-unit increase in allergen concentration}",
        "\\end{table}"
    ])
    
    latex_content = "\n".join(latex_lines)
    
    with open(os.path.join(TABLES_PATH, "table4_regression.tex"), 'w') as f:
        f.write(latex_content)
    
    print(f"  Table 4 saved to: {TABLES_PATH}table4_regression.tex")
    
    return table_df

def create_forest_plot(results_adj):
    """Create forest plot of adjusted odds ratios."""
    print("\nCreating forest plot...")
    
    # Filter converged results
    results = results_adj[results_adj['converged']].copy()
    
    if len(results) == 0:
        print("  No converged results to plot")
        return
    
    fig, ax = plt.subplots(figsize=(10, 8))
    
    # Prepare data
    n_pairs = len(results)
    y_positions = range(n_pairs)
    
    # Plot point estimates and CIs
    for i, (idx, row) in enumerate(results.iterrows()):
        or_val = row['OR']
        ci_lower = row['CI_lower']
        ci_upper = row['CI_upper']
        
        # Determine color based on significance
        if row['p_value'] < 0.05:
            color = 'darkgreen' if or_val > 1 else 'darkred'
            marker = 's'
        else:
            color = 'gray'
            marker = 'o'
        
        # Plot CI line
        ax.plot([ci_lower, ci_upper], [i, i], color=color, linewidth=2)
        
        # Plot point estimate
        ax.plot(or_val, i, marker=marker, markersize=10, color=color, 
                markeredgecolor='black', markeredgewidth=0.5)
    
    # Reference line at OR = 1
    ax.axvline(x=1, color='black', linestyle='--', linewidth=1)
    
    # Labels
    ax.set_yticks(y_positions)
    ax.set_yticklabels(results['pair'])
    ax.set_xlabel('Adjusted Odds Ratio (95% CI)', fontsize=12)
    ax.set_title('Association Between Indoor Allergen Exposure\nand Allergic Sensitization',
                 fontsize=14, fontweight='bold')
    
    # Log scale for x-axis
    ax.set_xscale('log')
    ax.set_xlim(0.1, 10)
    
    # Add OR values as text
    for i, (idx, row) in enumerate(results.iterrows()):
        or_text = f"OR={row['OR']:.2f}"
        ax.text(8, i, or_text, va='center', fontsize=9)
    
    # Legend
    from matplotlib.lines import Line2D
    legend_elements = [
        Line2D([0], [0], marker='s', color='w', markerfacecolor='darkgreen',
               markersize=10, label='Significant (p<0.05)', markeredgecolor='black'),
        Line2D([0], [0], marker='o', color='w', markerfacecolor='gray',
               markersize=10, label='Not significant', markeredgecolor='black'),
    ]
    ax.legend(handles=legend_elements, loc='lower right', fontsize=10)
    
    plt.tight_layout()
    
    output_file = os.path.join(FIGURES_PATH, "forest_plot.png")
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"  Forest plot saved to: {output_file}")

def analyze_dose_response(df):
    """Perform dose-response analysis across quartiles."""
    print("\nRunning dose-response analysis...")
    
    covariates = ['age_std', 'female', 'race_mex_american', 'race_other_hispanic', 
                  'race_nh_black', 'race_other', 'pir_std']
    
    all_results = []
    
    for exp_var, out_var, exp_label, out_label in EXPOSURE_OUTCOME_PAIRS:
        sens_var = f"{out_var}_sens"
        
        result = run_dose_response_analysis(df, exp_var, sens_var, 
                                           covariates, weights='WTAL2YR')
        
        if result is not None and len(result) > 0:
            result['exposure'] = exp_label
            result['outcome'] = out_label
            all_results.append(result)
            print(f"  {exp_label}: Dose-response analysis complete")
    
    if all_results:
        combined = pd.concat(all_results, ignore_index=True)
        return combined
    return None

def generate_dose_response_table(dose_results):
    """Generate dose-response results table."""
    if dose_results is None or len(dose_results) == 0:
        print("  No dose-response results to tabulate")
        return None
    
    print("\nGenerating dose-response table...")
    
    table_data = []
    
    for pair in dose_results['exposure'].unique():
        pair_data = dose_results[dose_results['exposure'] == pair]
        
        row = {'Exposure': pair}
        row['Q1 (ref)'] = '1.00'
        
        for _, r in pair_data.iterrows():
            q = int(r['quartile'])
            or_str = f"{r['OR']:.2f} ({r['CI_lower']:.2f}-{r['CI_upper']:.2f})"
            if r['p_value'] < 0.05:
                or_str += "*"
            row[f'Q{q}'] = or_str
        
        table_data.append(row)
    
    table_df = pd.DataFrame(table_data)
    
    # Determine columns
    all_cols = ['Exposure', 'Q1 (ref)']
    for i in range(2, 5):
        if f'Q{i}' in table_df.columns:
            all_cols.append(f'Q{i}')
    
    # Generate LaTeX manually
    col_spec = 'l' + 'c' * (len(all_cols) - 1)
    header_cols = ' & '.join(all_cols)
    
    latex_lines = [
        "\\begin{table}[htbp]",
        "\\centering",
        "\\caption{Dose-Response Association Between Allergen Exposure Quartiles and Sensitization}",
        "\\label{tab:dose_response}",
        "\\footnotesize",
        f"\\begin{{tabular}}{{{col_spec}}}",
        "\\hline",
        f"{header_cols} \\\\",
        "\\hline"
    ]
    
    for row in table_data:
        row_values = [row.get(col, '-') for col in all_cols]
        latex_lines.append(' & '.join(str(v) for v in row_values) + " \\\\")
    
    latex_lines.extend([
        "\\hline",
        "\\end{tabular}",
        "",
        "\\vspace{2mm}",
        "\\footnotesize{* p$<$0.05; Adjusted for age, sex, race/ethnicity, and PIR}",
        "\\end{table}"
    ])
    
    latex_content = "\n".join(latex_lines)
    
    with open(os.path.join(TABLES_PATH, "table5_dose_response.tex"), 'w') as f:
        f.write(latex_content)
    
    print(f"  Dose-response table saved to: {TABLES_PATH}table5_dose_response.tex")
    
    return table_df

def main():
    """Main regression analysis workflow."""
    print("=" * 70)
    print("NHANES 2005-2006 Indoor Allergen Exposure and Sensitization Study")
    print("Regression Analysis Script")
    print("=" * 70)
    
    # Load and prepare data
    df = load_data()
    df = prepare_model_data(df)
    
    # Run main analyses
    results_unadj, results_adj = analyze_all_pairs(df)
    
    # Generate tables
    print("\nResults Summary:")
    print("-" * 70)
    table4 = generate_regression_table(results_unadj, results_adj)
    print(table4.to_string())
    
    # Create forest plot
    create_forest_plot(results_adj)
    
    # Dose-response analysis
    dose_results = analyze_dose_response(df)
    if dose_results is not None:
        dose_table = generate_dose_response_table(dose_results)
    
    # Save results as CSV for summary
    results_adj.to_csv(os.path.join(OUTPUT_PATH, "regression_results.csv"), index=False)
    
    # Print top findings
    print("\n" + "=" * 70)
    print("TOP 3 EXPOSURE-SENSITIZATION ASSOCIATIONS (by p-value):")
    print("=" * 70)
    
    top_results = results_adj.nsmallest(3, 'p_value')
    for i, (_, row) in enumerate(top_results.iterrows(), 1):
        print(f"{i}. {row['pair']}")
        print(f"   Adjusted OR: {row['OR']:.2f} (95% CI: {row['CI_lower']:.2f}-{row['CI_upper']:.2f})")
        print(f"   P-value: {row['p_value']:.4f}")
        print()
    
    print("Regression analysis complete!")
    print("=" * 70)
    
    return results_adj

if __name__ == "__main__":
    results = main()
