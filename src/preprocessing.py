"""
Data preprocessing and transformation utilities
"""
import pandas as pd
import numpy as np
from typing import Dict
import os
import sys

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import *


def standardize_boolean_columns(df: pd.DataFrame, 
                                mappings: Dict = LABEL_MAPPINGS) -> pd.DataFrame:
    """Convert boolean columns to readable labels"""
    df_copy = df.copy()
    
    for col, mapping in mappings.items():
        if col in df_copy.columns:
            df_copy[f'{col}_Label'] = df_copy[col].map(mapping)
    
    return df_copy


def create_age_brackets(df: pd.DataFrame, 
                       brackets: Dict = AGE_BRACKETS) -> pd.DataFrame:
    """Create age bracket categories"""
    df_copy = df.copy()
    
    def assign_bracket(age):
        for bracket_name, (min_age, max_age) in brackets.items():
            if min_age <= age <= max_age:
                return bracket_name
        return 'Unknown'
    
    df_copy['Age_Bracket'] = df_copy['Age'].apply(assign_bracket)
    return df_copy


def create_balance_segments(df: pd.DataFrame, 
                           segments: Dict = BALANCE_SEGMENTS) -> pd.DataFrame:
    """Create balance range segments"""
    df_copy = df.copy()
    
    def assign_segment(balance):
        if balance == 0:
            return '0'
        for segment_name, (min_bal, max_bal) in segments.items():
            if segment_name != '0' and min_bal <= balance <= max_bal:
                return segment_name
        return '>100k'
    
    df_copy['Balance_Segment'] = df_copy['Balance'].apply(assign_segment)
    return df_copy


def create_credit_buckets(df: pd.DataFrame, 
                         buckets: Dict = CREDIT_SCORE_BUCKETS) -> pd.DataFrame:
    """Create credit score buckets"""
    df_copy = df.copy()
    
    def assign_bucket(score):
        for bucket_name, (min_score, max_score) in buckets.items():
            if min_score <= score <= max_score:
                return bucket_name
        return 'Unknown'
    
    df_copy['Credit_Bucket'] = df_copy['CreditScore'].apply(assign_bucket)
    return df_copy


def handle_missing_values(df: pd.DataFrame, strategy: str = 'mean') -> pd.DataFrame:
    """Handle missing values with specified strategy"""
    df_copy = df.copy()
    
    numeric_cols = df_copy.select_dtypes(include=[np.number]).columns
    
    for col in numeric_cols:
        if df_copy[col].isnull().sum() > 0:
            if strategy == 'mean':
                df_copy[col].fillna(df_copy[col].mean(), inplace=True)
            elif strategy == 'median':
                df_copy[col].fillna(df_copy[col].median(), inplace=True)
            elif strategy == 'zero':
                df_copy[col].fillna(0, inplace=True)
    
    return df_copy


def create_derived_features(df: pd.DataFrame) -> pd.DataFrame:
    """Create derived features for analysis"""
    df_copy = df.copy()
    
    # Balance per product
    df_copy['Balance_Per_Product'] = df_copy['Balance'] / df_copy['NumOfProducts'].replace(0, 1)
    
    # Age groups
    df_copy['Age_Group'] = pd.cut(df_copy['Age'], 
                                   bins=[0, 30, 40, 50, 60, 100], 
                                   labels=['Young', 'Adult', 'Middle', 'Senior', 'Elder'])
    
    # Salary bracket
    df_copy['Salary_Bracket'] = pd.qcut(df_copy['EstimatedSalary'], 
                                        q=4, 
                                        labels=['Low', 'Medium', 'High', 'Very_High'])
    
    # Customer value score (simple)
    df_copy['Customer_Value_Score'] = (
        (df_copy['Balance'] / df_copy['Balance'].max() * 0.4) +
        (df_copy['NumOfProducts'] / df_copy['NumOfProducts'].max() * 0.3) +
        (df_copy['IsActiveMember'] * 0.3)
    )
    
    return df_copy


def save_processed_data(df: pd.DataFrame, filename: str) -> None:
    """Save processed dataframe to CSV"""
    filepath = f"{OUTPUT_DIR}{filename}"
    df.to_csv(filepath, index=False)
    print(f"Data saved to {filepath}")
