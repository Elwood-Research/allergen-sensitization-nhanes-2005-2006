#!/usr/bin/env python3
"""
Data Preparation Script for Indoor Allergen Exposure and Allergic Sensitization Study
NHANES 2005-2006

This script:
1. Loads all required datasets (ALDUST_D, AL_IGE_D, AGQ_D, DEMO_D)
2. Merges datasets on SEQN
3. Handles values below LOD (fill with LOD/sqrt(2))
4. Log-transforms allergen concentrations
5. Creates binary sensitization variables (IgE >= 0.35 kU/L)
6. Applies outlier removal (|z| > 4)
7. Documents exclusions for STROBE diagram
8. Saves analytic dataset
"""

import pandas as pd
import numpy as np
import json
import os
from math import sqrt

# Set up paths
DATA_PATH = "/home/joshbot/NHANES_BOT/Processed Data/Data/"
STUDY_PATH = "/home/joshbot/NHANES_BOT/studies/allergen-sensitization-2026-02-02/"
OUTPUT_PATH = os.path.join(STUDY_PATH, "04-analysis/outputs/")

# Create output directories if needed
os.makedirs(os.path.join(OUTPUT_PATH, "tables"), exist_ok=True)
os.makedirs(os.path.join(OUTPUT_PATH, "figures"), exist_ok=True)
os.makedirs(os.path.join(STUDY_PATH, "04-analysis/data"), exist_ok=True)

# Variable labels for human-readable output
VARIABLE_LABELS = {
    # Exposure variables (allergen concentrations in dust)
    'DSXDP1': 'Der p 1 (Dust Mite)',
    'DSXDF1': 'Der f 1 (Dust Mite)',
    'DSXFD1': 'Fel d 1 (Cat)',
    'DSXCF1': 'Can f 1 (Dog)',
    'DSXBG1': 'Bla g 1 (German Cockroach)',
    'DSXMM1': 'Mus m 1 (Mouse)',
    'DSXAA1': 'Alt a 1 (Alternaria Mold)',
    
    # Outcome variables (IgE levels)
    'LBXID1': 'IgE to D. pteronyssinus',
    'LBXID2': 'IgE to D. farinae',
    'LBXIE1': 'IgE to Cat Dander',
    'LBXIE5': 'IgE to Dog Dander',
    'LBXII6': 'IgE to German Cockroach',
    'LBXIM6': 'IgE to Mouse Urine',
    
    # Demographic variables
    'RIDAGEYR': 'Age (years)',
    'RIAGENDR': 'Sex',
    'RIDRETH1': 'Race/Ethnicity',
    'INDFMPIR': 'Family PIR',
    
    # Weights
    'WTAL2YR': 'Sample Weight'
}

# LOD indicator variables
LOD_INDICATORS = {
    'DSXDP1': 'DSDDP1LC',
    'DSXDF1': 'DSDDF1LC',
    'DSXFD1': 'DSDFD1LC',
    'DSXCF1': 'DSDCF1LC',
    'DSXBG1': 'DSDBG1LC',
    'DSXMM1': 'DSDMM1LC',
    'DSXAA1': 'DSDAA1LC'
}

# LOD value variables
LOD_VALUES = {
    'DSXDP1': 'DSXDP1LD',
    'DSXDF1': 'DSXDF1LD',
    'DSXFD1': 'DSXFD1LD',
    'DSXCF1': 'DSXCF1LD',
    'DSXBG1': 'DSXBG1LD',
    'DSXMM1': 'DSXMM1LD',
    'DSXAA1': 'DSXAA1LD'
}

# Default LOD values from NHANES documentation (when not available)
DEFAULT_LODS = {
    'DSXDP1': 0.6,
    'DSXDF1': 0.6,
    'DSXFD1': 0.2,
    'DSXCF1': 0.5,
    'DSXBG1': 0.02,
    'DSXMM1': 0.1,
    'DSXAA1': 0.2
}

# Initialize STROBE tracking dictionary
strobe_counts = {
    'initial_aldust': 0,
    'initial_alige': 0,
    'initial_demo': 0,
    'after_merge': 0,
    'missing_exposure': 0,
    'missing_outcome': 0,
    'missing_covariates': 0,
    'missing_weights': 0,
    'outliers_removed': 0,
    'final_sample': 0
}

def load_datasets():
    """Load all required datasets."""
    print("Loading datasets...")
    
    # Load ALDUST_D (allergen dust exposure)
    aldust = pd.read_csv(os.path.join(DATA_PATH, "ALDUST_D.csv"))
    strobe_counts['initial_aldust'] = len(aldust)
    print(f"  ALDUST_D: {len(aldust)} records")
    
    # Load AL_IGE_D (allergen-specific IgE)
    alige = pd.read_csv(os.path.join(DATA_PATH, "AL_IGE_D.csv"))
    strobe_counts['initial_alige'] = len(alige)
    print(f"  AL_IGE_D: {len(alige)} records")
    
    # Load DEMO_D (demographics)
    demo = pd.read_csv(os.path.join(DATA_PATH, "DEMO_D.csv"))
    strobe_counts['initial_demo'] = len(demo)
    print(f"  DEMO_D: {len(demo)} records")
    
    return aldust, alige, demo

def merge_datasets(aldust, alige, demo):
    """Merge datasets on SEQN."""
    print("\nMerging datasets on SEQN...")
    
    # Merge allergen dust with IgE data
    merged = pd.merge(aldust, alige, on='SEQN', how='inner')
    print(f"  After merging ALDUST + AL_IGE: {len(merged)} records")
    
    # Merge with demographics
    merged = pd.merge(merged, demo, on='SEQN', how='inner')
    print(f"  After merging with DEMO: {len(merged)} records")
    
    strobe_counts['after_merge'] = len(merged)
    
    return merged

def handle_lod_values(df):
    """Handle values below LOD by replacing with LOD/sqrt(2)."""
    print("\nHandling values below LOD...")
    
    exposure_vars = ['DSXDP1', 'DSXDF1', 'DSXFD1', 'DSXCF1', 'DSXBG1', 'DSXMM1', 'DSXAA1']
    
    for var in exposure_vars:
        if var in df.columns:
            lod_indicator = LOD_INDICATORS.get(var)
            lod_value_col = LOD_VALUES.get(var)
            
            # Count values below LOD
            if lod_indicator in df.columns:
                below_lod = (df[lod_indicator] == 1).sum()
                print(f"  {VARIABLE_LABELS.get(var, var)}: {below_lod} values below LOD")
                
                # Replace values below LOD with LOD/sqrt(2)
                mask = df[lod_indicator] == 1
                if lod_value_col in df.columns:
                    # Use reported LOD value where available
                    lod_values = df.loc[mask, lod_value_col].copy()
                    lod_values = lod_values.replace('', np.nan).astype(float)
                    lod_values = lod_values.fillna(DEFAULT_LODS.get(var, 0.1))
                else:
                    lod_values = DEFAULT_LODS.get(var, 0.1)
                
                df.loc[mask, var] = lod_values / sqrt(2)
    
    return df

def create_binary_sensitization(df):
    """Create binary sensitization variables (IgE >= 0.35 kU/L)."""
    print("\nCreating binary sensitization variables (IgE >= 0.35 kU/L threshold)...")
    
    ige_vars = ['LBXID1', 'LBXID2', 'LBXIE1', 'LBXIE5', 'LBXII6', 'LBXIM6']
    
    for var in ige_vars:
        if var in df.columns:
            # Convert to numeric
            df[var] = pd.to_numeric(df[var], errors='coerce')
            
            # Create binary sensitization variable
            sens_var = f"{var}_sens"
            df[sens_var] = (df[var] >= 0.35).astype(int)
            
            # Count sensitized
            sensitized = df[sens_var].sum()
            total = df[sens_var].notna().sum()
            pct = (sensitized / total * 100) if total > 0 else 0
            print(f"  {VARIABLE_LABELS.get(var, var)}: {sensitized}/{total} sensitized ({pct:.1f}%)")
    
    # Create any sensitization variable
    sens_cols = [f"{v}_sens" for v in ige_vars if f"{v}_sens" in df.columns]
    df['any_sensitization'] = df[sens_cols].max(axis=1)
    
    return df

def log_transform_exposures(df):
    """Log-transform allergen concentrations."""
    print("\nLog-transforming allergen concentrations...")
    
    exposure_vars = ['DSXDP1', 'DSXDF1', 'DSXFD1', 'DSXCF1', 'DSXBG1', 'DSXMM1', 'DSXAA1']
    
    for var in exposure_vars:
        if var in df.columns:
            # Convert to numeric
            df[var] = pd.to_numeric(df[var], errors='coerce')
            
            # Add small constant before log transform
            log_var = f"log_{var}"
            df[log_var] = np.log(df[var] + 0.001)
            print(f"  Created {log_var}")
    
    return df

def create_exposure_quartiles(df):
    """Create quartile variables for dose-response analysis."""
    print("\nCreating exposure quartiles...")
    
    exposure_vars = ['DSXDP1', 'DSXDF1', 'DSXFD1', 'DSXCF1', 'DSXBG1', 'DSXMM1', 'DSXAA1']
    
    for var in exposure_vars:
        if var in df.columns:
            q_var = f"{var}_quartile"
            try:
                # Try 4 quartiles first
                df[q_var] = pd.qcut(df[var], q=4, labels=[1, 2, 3, 4], duplicates='drop')
                print(f"  Created {q_var} (4 groups)")
            except ValueError:
                try:
                    # Try 3 groups
                    df[q_var] = pd.qcut(df[var], q=3, labels=[1, 2, 3], duplicates='drop')
                    print(f"  Created {q_var} (3 groups)")
                except ValueError:
                    try:
                        # Try 2 groups (median split)
                        df[q_var] = pd.qcut(df[var], q=2, labels=[1, 2], duplicates='drop')
                        print(f"  Created {q_var} (2 groups)")
                    except ValueError:
                        # Use percentile-based approach for highly skewed data
                        median = df[var].median()
                        df[q_var] = (df[var] > median).astype(int) + 1
                        print(f"  Created {q_var} (2 groups via median split)")
    
    return df

def remove_outliers(df):
    """Remove observations with |z| > 4 for continuous variables."""
    print("\nRemoving outliers (|z| > 4)...")
    
    initial_n = len(df)
    
    # Define continuous variables to check
    continuous_vars = ['RIDAGEYR', 'INDFMPIR', 'DSXDP1', 'DSXDF1', 'DSXFD1', 'DSXCF1', 
                       'DSXBG1', 'DSXMM1', 'DSXAA1', 'LBXID1', 'LBXID2', 'LBXIE1', 
                       'LBXIE5', 'LBXII6', 'LBXIM6']
    
    outlier_mask = pd.Series([False] * len(df))
    outlier_details = {}
    
    for var in continuous_vars:
        if var in df.columns:
            # Convert to numeric
            df[var] = pd.to_numeric(df[var], errors='coerce')
            
            # Calculate z-scores
            mean = df[var].mean()
            std = df[var].std()
            
            if std > 0:
                z_scores = (df[var] - mean) / std
                var_outliers = np.abs(z_scores) > 4
                outlier_count = var_outliers.sum()
                
                if outlier_count > 0:
                    outlier_details[VARIABLE_LABELS.get(var, var)] = outlier_count
                    outlier_mask = outlier_mask | var_outliers
    
    # Remove outliers
    df_clean = df[~outlier_mask].copy()
    removed = initial_n - len(df_clean)
    strobe_counts['outliers_removed'] = removed
    
    print(f"  Removed {removed} observations with outliers")
    for var, count in outlier_details.items():
        print(f"    - {var}: {count} outliers")
    
    return df_clean

def apply_exclusion_criteria(df):
    """Apply exclusion criteria and track counts for STROBE."""
    print("\nApplying exclusion criteria...")
    
    initial_n = len(df)
    
    # Define required variables
    exposure_vars = ['DSXDP1', 'DSXDF1', 'DSXFD1', 'DSXCF1', 'DSXBG1', 'DSXMM1', 'DSXAA1']
    outcome_vars = ['LBXID1', 'LBXID2', 'LBXIE1', 'LBXIE5', 'LBXII6', 'LBXIM6']
    covariate_vars = ['RIDAGEYR', 'RIAGENDR', 'RIDRETH1', 'INDFMPIR']
    weight_var = 'WTAL2YR'
    
    # Track exclusions
    exposure_missing = df[exposure_vars].isnull().any(axis=1).sum()
    strobe_counts['missing_exposure'] = exposure_missing
    
    outcome_missing = df[outcome_vars].isnull().any(axis=1).sum()
    strobe_counts['missing_outcome'] = outcome_missing
    
    covariate_missing = df[covariate_vars].isnull().any(axis=1).sum()
    strobe_counts['missing_covariates'] = covariate_missing
    
    weight_missing = df[weight_var].isnull().sum() if weight_var in df.columns else 0
    weight_zero = (df[weight_var] == 0).sum() if weight_var in df.columns else 0
    strobe_counts['missing_weights'] = weight_missing + weight_zero
    
    print(f"  Missing exposure data: {exposure_missing}")
    print(f"  Missing outcome data: {outcome_missing}")
    print(f"  Missing covariate data: {covariate_missing}")
    print(f"  Missing/zero weights: {weight_missing + weight_zero}")
    
    # Apply exclusions
    all_required = exposure_vars + outcome_vars + covariate_vars
    
    for var in all_required:
        if var in df.columns:
            df[var] = pd.to_numeric(df[var], errors='coerce')
    
    df_complete = df.dropna(subset=all_required)
    
    # Remove zero weights
    if weight_var in df_complete.columns:
        df_complete = df_complete[df_complete[weight_var] > 0]
    
    print(f"  Complete cases: {len(df_complete)}")
    
    return df_complete

def create_categorical_variables(df):
    """Create categorical variables for analysis."""
    print("\nCreating categorical variables...")
    
    # Sex
    df['sex'] = df['RIAGENDR'].map({1: 'Male', 2: 'Female'})
    
    # Age groups
    df['age_group'] = pd.cut(df['RIDAGEYR'], 
                              bins=[0, 5, 11, 17, 39, 59, 100],
                              labels=['0-5', '6-11', '12-17', '18-39', '40-59', '60+'])
    
    # Race/ethnicity
    df['race_ethnicity'] = df['RIDRETH1'].map({
        1: 'Mexican American',
        2: 'Other Hispanic',
        3: 'Non-Hispanic White',
        4: 'Non-Hispanic Black',
        5: 'Other/Multi-Racial'
    })
    
    # PIR categories
    df['pir_category'] = pd.cut(df['INDFMPIR'],
                                bins=[0, 1, 2, 5],
                                labels=['Below Poverty', 'Low Income', 'Higher Income'])
    
    print("  Created: sex, age_group, race_ethnicity, pir_category")
    
    return df

def exclude_small_categories(df):
    """Exclude categorical levels with <5% membership."""
    print("\nChecking categorical variable levels (excluding <5%)...")
    
    categorical_vars = ['sex', 'age_group', 'race_ethnicity', 'pir_category']
    
    for var in categorical_vars:
        if var in df.columns:
            counts = df[var].value_counts(normalize=True)
            small_categories = counts[counts < 0.05].index.tolist()
            
            if small_categories:
                print(f"  {var}: excluding categories {small_categories}")
                df = df[~df[var].isin(small_categories)]
    
    return df

def save_strobe_counts():
    """Save STROBE counts to JSON file."""
    output_file = os.path.join(OUTPUT_PATH, "strobe_counts.json")
    # Convert numpy int64 to Python int for JSON serialization
    strobe_counts_serializable = {k: int(v) for k, v in strobe_counts.items()}
    with open(output_file, 'w') as f:
        json.dump(strobe_counts_serializable, f, indent=2)
    print(f"\nSTROBE counts saved to: {output_file}")

def main():
    """Main data preparation workflow."""
    print("=" * 70)
    print("NHANES 2005-2006 Indoor Allergen Exposure and Sensitization Study")
    print("Data Preparation Script")
    print("=" * 70)
    
    # Load datasets
    aldust, alige, demo = load_datasets()
    
    # Merge datasets
    df = merge_datasets(aldust, alige, demo)
    
    # Handle LOD values
    df = handle_lod_values(df)
    
    # Apply exclusion criteria
    df = apply_exclusion_criteria(df)
    
    # Remove outliers
    df = remove_outliers(df)
    
    # Create categorical variables
    df = create_categorical_variables(df)
    
    # Exclude small categories
    df = exclude_small_categories(df)
    
    # Create binary sensitization variables
    df = create_binary_sensitization(df)
    
    # Log-transform exposures
    df = log_transform_exposures(df)
    
    # Create quartiles
    df = create_exposure_quartiles(df)
    
    # Final sample size
    strobe_counts['final_sample'] = len(df)
    
    # Save analytic dataset
    output_file = os.path.join(STUDY_PATH, "04-analysis/data/analytic_dataset.csv")
    df.to_csv(output_file, index=False)
    print(f"\nAnalytic dataset saved: {output_file}")
    print(f"Final sample size: {len(df)}")
    
    # Save STROBE counts
    save_strobe_counts()
    
    # Print STROBE summary
    print("\n" + "=" * 70)
    print("STROBE FLOW SUMMARY")
    print("=" * 70)
    print(f"Initial ALDUST_D records: {strobe_counts['initial_aldust']}")
    print(f"Initial AL_IGE_D records: {strobe_counts['initial_alige']}")
    print(f"Initial DEMO_D records: {strobe_counts['initial_demo']}")
    print(f"After merge: {strobe_counts['after_merge']}")
    print(f"Excluded - missing exposure: {strobe_counts['missing_exposure']}")
    print(f"Excluded - missing outcomes: {strobe_counts['missing_outcome']}")
    print(f"Excluded - missing covariates: {strobe_counts['missing_covariates']}")
    print(f"Excluded - missing/zero weights: {strobe_counts['missing_weights']}")
    print(f"Excluded - outliers: {strobe_counts['outliers_removed']}")
    print(f"Final analytic sample: {strobe_counts['final_sample']}")
    
    return df

if __name__ == "__main__":
    df = main()
