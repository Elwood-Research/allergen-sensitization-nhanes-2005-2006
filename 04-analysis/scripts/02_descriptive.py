#!/usr/bin/env python3
"""
Descriptive Analysis Script for Indoor Allergen Exposure and Allergic Sensitization Study
NHANES 2005-2006

This script:
1. Generates sample characteristics table (Table 1)
2. Calculates allergen exposure distributions by demographics
3. Calculates sensitization prevalence by allergen
4. Creates STROBE flow diagram
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import seaborn as sns
import os
import json

# Set up paths
STUDY_PATH = "/home/joshbot/NHANES_BOT/studies/allergen-sensitization-2026-02-02/"
DATA_PATH = os.path.join(STUDY_PATH, "04-analysis/data/")
OUTPUT_PATH = os.path.join(STUDY_PATH, "04-analysis/outputs/")
TABLES_PATH = os.path.join(OUTPUT_PATH, "tables/")
FIGURES_PATH = os.path.join(OUTPUT_PATH, "figures/")

# Variable labels
VARIABLE_LABELS = {
    'DSXDP1': 'Der p 1 (Dust Mite)',
    'DSXDF1': 'Der f 1 (Dust Mite)',
    'DSXFD1': 'Fel d 1 (Cat)',
    'DSXCF1': 'Can f 1 (Dog)',
    'DSXBG1': 'Bla g 1 (Cockroach)',
    'DSXMM1': 'Mus m 1 (Mouse)',
    'DSXAA1': 'Alt a 1 (Mold)',
    'LBXID1': 'D. pteronyssinus',
    'LBXID2': 'D. farinae',
    'LBXIE1': 'Cat Dander',
    'LBXIE5': 'Dog Dander',
    'LBXII6': 'German Cockroach',
    'LBXIM6': 'Mouse Urine',
}

def load_data():
    """Load analytic dataset."""
    print("Loading analytic dataset...")
    df = pd.read_csv(os.path.join(DATA_PATH, "analytic_dataset.csv"))
    print(f"  Loaded {len(df)} records")
    return df

def load_strobe_counts():
    """Load STROBE counts from JSON."""
    with open(os.path.join(OUTPUT_PATH, "strobe_counts.json"), 'r') as f:
        return json.load(f)

def generate_table1(df):
    """Generate Table 1: Sample characteristics."""
    print("\nGenerating Table 1: Sample Characteristics...")
    
    # Initialize table data
    table_data = []
    
    # Sample size
    n = len(df)
    
    # Age
    age_mean = df['RIDAGEYR'].mean()
    age_std = df['RIDAGEYR'].std()
    table_data.append(('Age (years), mean (SD)', f'{age_mean:.1f} ({age_std:.1f})'))
    
    # Age groups
    age_groups = df['age_group'].value_counts().sort_index()
    for group in age_groups.index:
        count = age_groups[group]
        pct = count / n * 100
        table_data.append((f'  {group}', f'{count} ({pct:.1f}\\%)'))
    
    # Sex
    sex_counts = df['sex'].value_counts()
    for sex in ['Male', 'Female']:
        if sex in sex_counts:
            count = sex_counts[sex]
            pct = count / n * 100
            table_data.append((sex, f'{count} ({pct:.1f}\\%)'))
    
    # Race/ethnicity
    race_counts = df['race_ethnicity'].value_counts()
    for race in race_counts.index:
        if pd.notna(race):
            count = race_counts[race]
            pct = count / n * 100
            table_data.append((race, f'{count} ({pct:.1f}\\%)'))
    
    # PIR
    pir_mean = df['INDFMPIR'].mean()
    pir_std = df['INDFMPIR'].std()
    table_data.append(('Family PIR, mean (SD)', f'{pir_mean:.2f} ({pir_std:.2f})'))
    
    pir_counts = df['pir_category'].value_counts()
    for cat in ['Below Poverty', 'Low Income', 'Higher Income']:
        if cat in pir_counts.index:
            count = pir_counts[cat]
            pct = count / n * 100
            table_data.append((f'  {cat}', f'{count} ({pct:.1f}\\%)'))
    
    # Create DataFrame for display
    table1_df = pd.DataFrame(table_data, columns=['Characteristic', f'n = {n}'])
    
    # Generate LaTeX manually
    latex_lines = [
        "\\begin{table}[htbp]",
        "\\centering",
        "\\caption{Characteristics of Study Participants, NHANES 2005-2006}",
        "\\label{tab:characteristics}",
        "\\begin{tabular}{ll}",
        "\\hline",
        f"Characteristic & n = {n} \\\\",
        "\\hline"
    ]
    
    for char, val in table_data:
        latex_lines.append(f"{char} & {val} \\\\")
    
    latex_lines.extend([
        "\\hline",
        "\\end{tabular}",
        "",
        "\\footnotesize{PIR = Poverty Income Ratio}",
        "\\end{table}"
    ])
    
    latex_content = "\n".join(latex_lines)
    
    with open(os.path.join(TABLES_PATH, "table1_characteristics.tex"), 'w') as f:
        f.write(latex_content)
    
    print(f"  Table 1 saved to: {TABLES_PATH}table1_characteristics.tex")
    
    return table1_df

def generate_exposure_table(df):
    """Generate Table 2: Allergen exposure distributions."""
    print("\nGenerating Table 2: Allergen Exposure Distributions...")
    
    exposure_vars = ['DSXDP1', 'DSXDF1', 'DSXFD1', 'DSXCF1', 'DSXBG1', 'DSXMM1', 'DSXAA1']
    
    table_data = []
    
    for var in exposure_vars:
        if var in df.columns:
            label = VARIABLE_LABELS.get(var, var)
            median = df[var].median()
            q25 = df[var].quantile(0.25)
            q75 = df[var].quantile(0.75)
            min_val = df[var].min()
            max_val = df[var].max()
            
            # Geometric mean
            log_mean = np.log(df[var] + 0.001).mean()
            gm = np.exp(log_mean) - 0.001
            
            table_data.append({
                'Allergen': label,
                'Geometric Mean': f'{gm:.2f}',
                'Median (IQR)': f'{median:.2f} ({q25:.2f}-{q75:.2f})',
                'Range': f'{min_val:.2f}-{max_val:.2f}'
            })
    
    table2_df = pd.DataFrame(table_data)
    
    # Generate LaTeX manually
    latex_lines = [
        "\\begin{table}[htbp]",
        "\\centering",
        "\\caption{Distribution of Indoor Allergen Concentrations (ng/g dust), NHANES 2005-2006}",
        "\\label{tab:exposure}",
        "\\small",
        "\\begin{tabular}{llll}",
        "\\hline",
        "Allergen & Geometric Mean & Median (IQR) & Range \\\\",
        "\\hline"
    ]
    
    for row in table_data:
        latex_lines.append(f"{row['Allergen']} & {row['Geometric Mean']} & {row['Median (IQR)']} & {row['Range']} \\\\")
    
    latex_lines.extend([
        "\\hline",
        "\\end{tabular}",
        "",
        "\\footnotesize{IQR = Interquartile Range; Concentrations measured in bedroom floor dust}",
        "\\end{table}"
    ])
    
    latex_content = "\n".join(latex_lines)
    
    with open(os.path.join(TABLES_PATH, "table2_exposure.tex"), 'w') as f:
        f.write(latex_content)
    
    print(f"  Table 2 saved to: {TABLES_PATH}table2_exposure.tex")
    
    return table2_df

def generate_sensitization_table(df):
    """Generate Table 3: Sensitization prevalence."""
    print("\nGenerating Table 3: Sensitization Prevalence...")
    
    ige_vars = ['LBXID1', 'LBXID2', 'LBXIE1', 'LBXIE5', 'LBXII6', 'LBXIM6']
    
    table_data = []
    
    for var in ige_vars:
        sens_var = f"{var}_sens"
        if sens_var in df.columns:
            label = VARIABLE_LABELS.get(var, var)
            sensitized = df[sens_var].sum()
            total = df[sens_var].notna().sum()
            prevalence = sensitized / total * 100 if total > 0 else 0
            
            # Weighted prevalence (if weights available)
            if 'WTAL2YR' in df.columns:
                weighted_sens = (df[sens_var] * df['WTAL2YR']).sum()
                total_weight = df.loc[df[sens_var].notna(), 'WTAL2YR'].sum()
                weighted_prev = weighted_sens / total_weight * 100 if total_weight > 0 else 0
            else:
                weighted_prev = prevalence
            
            table_data.append({
                'Allergen': label,
                'Sensitized (n)': int(sensitized),
                'Prevalence (%)': f'{prevalence:.1f}',
                'Weighted Prevalence (%)': f'{weighted_prev:.1f}'
            })
    
    # Any sensitization
    if 'any_sensitization' in df.columns:
        any_sens = df['any_sensitization'].sum()
        total = len(df)
        prevalence = any_sens / total * 100
        
        if 'WTAL2YR' in df.columns:
            weighted_sens = (df['any_sensitization'] * df['WTAL2YR']).sum()
            total_weight = df['WTAL2YR'].sum()
            weighted_prev = weighted_sens / total_weight * 100 if total_weight > 0 else 0
        else:
            weighted_prev = prevalence
        
        table_data.append({
            'Allergen': 'Any Indoor Allergen',
            'Sensitized (n)': int(any_sens),
            'Prevalence (%)': f'{prevalence:.1f}',
            'Weighted Prevalence (%)': f'{weighted_prev:.1f}'
        })
    
    table3_df = pd.DataFrame(table_data)
    
    # Generate LaTeX manually
    latex_lines = [
        "\\begin{table}[htbp]",
        "\\centering",
        "\\caption{Prevalence of Allergic Sensitization to Indoor Allergens, NHANES 2005-2006}",
        "\\label{tab:sensitization}",
        "\\begin{tabular}{lccc}",
        "\\hline",
        "Allergen & Sensitized (n) & Prevalence (\\%) & Weighted Prevalence (\\%) \\\\",
        "\\hline"
    ]
    
    for row in table_data:
        latex_lines.append(f"{row['Allergen']} & {row['Sensitized (n)']} & {row['Prevalence (%)']} & {row['Weighted Prevalence (%)']} \\\\")
    
    latex_lines.extend([
        "\\hline",
        "\\end{tabular}",
        "",
        "\\footnotesize{Sensitization defined as allergen-specific IgE $\\geq$ 0.35 kU/L}",
        "\\end{table}"
    ])
    
    latex_content = "\n".join(latex_lines)
    
    with open(os.path.join(TABLES_PATH, "table3_sensitization.tex"), 'w') as f:
        f.write(latex_content)
    
    print(f"  Table 3 saved to: {TABLES_PATH}table3_sensitization.tex")
    
    return table3_df

def create_strobe_diagram(strobe_counts):
    """Create STROBE flow diagram."""
    print("\nCreating STROBE flow diagram...")
    
    fig, ax = plt.subplots(figsize=(12, 14))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis('off')
    
    # Define box style
    box_style = dict(boxstyle='round,pad=0.5', facecolor='lightblue', 
                     edgecolor='navy', linewidth=2)
    excl_style = dict(boxstyle='round,pad=0.3', facecolor='lightyellow', 
                      edgecolor='orange', linewidth=1.5)
    final_style = dict(boxstyle='round,pad=0.5', facecolor='lightgreen', 
                       edgecolor='darkgreen', linewidth=2)
    
    # Title
    ax.text(50, 97, 'STROBE Flow Diagram', fontsize=16, fontweight='bold',
            ha='center', va='top')
    ax.text(50, 94, 'Indoor Allergen Exposure and Allergic Sensitization Study',
            fontsize=12, ha='center', va='top')
    
    # Initial datasets box
    initial_text = f"""NHANES 2005-2006 Datasets
ALDUST_D (Dust Allergens): n = {strobe_counts['initial_aldust']:,}
AL_IGE_D (Allergen IgE): n = {strobe_counts['initial_alige']:,}
DEMO_D (Demographics): n = {strobe_counts['initial_demo']:,}"""
    
    ax.text(50, 82, initial_text, fontsize=11, ha='center', va='center',
            bbox=box_style, transform=ax.transData)
    
    # Arrow
    ax.annotate('', xy=(50, 71), xytext=(50, 75),
                arrowprops=dict(arrowstyle='->', lw=2, color='navy'))
    
    # After merge box
    ax.text(50, 66, f'After Merging on SEQN\nn = {strobe_counts["after_merge"]:,}',
            fontsize=11, ha='center', va='center', bbox=box_style)
    
    # Arrow with exclusion
    ax.annotate('', xy=(50, 56), xytext=(50, 60),
                arrowprops=dict(arrowstyle='->', lw=2, color='navy'))
    
    # Exclusion reasons (right side)
    missing_total = (strobe_counts['missing_exposure'] + 
                     strobe_counts['missing_outcome'] + 
                     strobe_counts['missing_covariates'])
    
    excl_text1 = f"""Excluded for missing data:
• Missing exposure data: {strobe_counts['missing_exposure']:,}
• Missing outcome data: {strobe_counts['missing_outcome']:,}
• Missing covariates: {strobe_counts['missing_covariates']:,}
• Missing/zero weights: {strobe_counts['missing_weights']:,}"""
    
    ax.text(80, 58, excl_text1, fontsize=9, ha='left', va='center',
            bbox=excl_style)
    
    ax.annotate('', xy=(70, 58), xytext=(50, 58),
                arrowprops=dict(arrowstyle='->', lw=1.5, color='orange'))
    
    # After exclusions box
    n_after_excl = strobe_counts['after_merge'] - missing_total - strobe_counts['missing_weights']
    ax.text(50, 50, f'After Exclusions for Missing Data\nn = {n_after_excl:,}',
            fontsize=11, ha='center', va='center', bbox=box_style)
    
    # Arrow
    ax.annotate('', xy=(50, 40), xytext=(50, 44),
                arrowprops=dict(arrowstyle='->', lw=2, color='navy'))
    
    # Outlier exclusion
    ax.text(80, 42, f'Excluded for outliers\n(|z| > 4): {strobe_counts["outliers_removed"]:,}',
            fontsize=9, ha='left', va='center', bbox=excl_style)
    
    ax.annotate('', xy=(70, 42), xytext=(50, 42),
                arrowprops=dict(arrowstyle='->', lw=1.5, color='orange'))
    
    # Final sample
    ax.text(50, 30, f'Final Analytic Sample\nn = {strobe_counts["final_sample"]:,}',
            fontsize=12, ha='center', va='center', fontweight='bold',
            bbox=final_style)
    
    # Additional info
    ax.text(50, 18, 
            'Complete data on allergen exposures, IgE levels,\ndemographic covariates, and survey weights',
            fontsize=10, ha='center', va='center', style='italic')
    
    # Analysis box
    ax.text(50, 8, 'Included in Statistical Analysis',
            fontsize=11, ha='center', va='center', fontweight='bold',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='lightcoral', 
                     edgecolor='darkred', linewidth=1.5))
    
    # Arrow
    ax.annotate('', xy=(50, 12), xytext=(50, 22),
                arrowprops=dict(arrowstyle='->', lw=2, color='navy'))
    
    plt.tight_layout()
    
    # Save figure
    output_file = os.path.join(FIGURES_PATH, "strobe_diagram.png")
    plt.savefig(output_file, dpi=300, bbox_inches='tight', facecolor='white')
    plt.close()
    
    print(f"  STROBE diagram saved to: {output_file}")

def create_exposure_distribution_figure(df):
    """Create figure showing exposure distributions."""
    print("\nCreating exposure distribution figure...")
    
    exposure_vars = ['DSXDP1', 'DSXDF1', 'DSXFD1', 'DSXCF1', 'DSXBG1', 'DSXMM1', 'DSXAA1']
    
    fig, axes = plt.subplots(2, 4, figsize=(14, 8))
    axes = axes.flatten()
    
    for i, var in enumerate(exposure_vars):
        if var in df.columns:
            ax = axes[i]
            
            # Plot log-transformed distribution
            log_var = f'log_{var}'
            if log_var in df.columns:
                data = df[log_var].dropna()
            else:
                data = np.log(df[var] + 0.001).dropna()
            
            ax.hist(data, bins=30, edgecolor='black', alpha=0.7, color='steelblue')
            ax.set_xlabel('Log Concentration')
            ax.set_ylabel('Frequency')
            ax.set_title(VARIABLE_LABELS.get(var, var), fontsize=10)
    
    # Hide last unused subplot
    axes[7].axis('off')
    
    plt.suptitle('Distribution of Log-Transformed Allergen Concentrations', 
                 fontsize=14, fontweight='bold')
    plt.tight_layout()
    
    output_file = os.path.join(FIGURES_PATH, "exposure_distributions.png")
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"  Exposure distributions figure saved to: {output_file}")

def create_sensitization_prevalence_figure(df):
    """Create figure showing sensitization prevalence by allergen."""
    print("\nCreating sensitization prevalence figure...")
    
    ige_vars = ['LBXID1', 'LBXID2', 'LBXIE1', 'LBXIE5', 'LBXII6', 'LBXIM6']
    
    prevalences = []
    labels = []
    
    for var in ige_vars:
        sens_var = f"{var}_sens"
        if sens_var in df.columns:
            prevalence = df[sens_var].mean() * 100
            prevalences.append(prevalence)
            labels.append(VARIABLE_LABELS.get(var, var))
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    colors = sns.color_palette("viridis", len(labels))
    bars = ax.barh(range(len(labels)), prevalences, color=colors)
    
    ax.set_yticks(range(len(labels)))
    ax.set_yticklabels(labels)
    ax.set_xlabel('Prevalence (%)', fontsize=12)
    ax.set_title('Prevalence of Allergic Sensitization to Indoor Allergens\nNHANES 2005-2006',
                 fontsize=14, fontweight='bold')
    
    # Add value labels on bars
    for i, (bar, val) in enumerate(zip(bars, prevalences)):
        ax.text(val + 0.5, bar.get_y() + bar.get_height()/2, 
                f'{val:.1f}%', va='center', fontsize=10)
    
    ax.set_xlim(0, max(prevalences) * 1.2)
    
    plt.tight_layout()
    
    output_file = os.path.join(FIGURES_PATH, "sensitization_prevalence.png")
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"  Sensitization prevalence figure saved to: {output_file}")

def main():
    """Main descriptive analysis workflow."""
    print("=" * 70)
    print("NHANES 2005-2006 Indoor Allergen Exposure and Sensitization Study")
    print("Descriptive Analysis Script")
    print("=" * 70)
    
    # Load data
    df = load_data()
    strobe_counts = load_strobe_counts()
    
    # Generate tables
    table1 = generate_table1(df)
    print("\nTable 1 Preview:")
    print(table1.to_string())
    
    table2 = generate_exposure_table(df)
    print("\nTable 2 Preview:")
    print(table2.to_string())
    
    table3 = generate_sensitization_table(df)
    print("\nTable 3 Preview:")
    print(table3.to_string())
    
    # Create figures
    create_strobe_diagram(strobe_counts)
    create_exposure_distribution_figure(df)
    create_sensitization_prevalence_figure(df)
    
    print("\n" + "=" * 70)
    print("Descriptive analysis complete!")
    print("=" * 70)

if __name__ == "__main__":
    main()
