"""
Statistical analysis utilities
"""
import pandas as pd
import numpy as np
from typing import Dict, Tuple
import os
import sys

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import *


def calculate_churn_rate(df: pd.DataFrame, target_col: str = TARGET_COL) -> float:
    """Calculate overall churn rate"""
    return df[target_col].mean() * 100


def demographics_profile(df: pd.DataFrame) -> pd.DataFrame:
    """Generate demographics profiling by geography and gender"""
    profile = df.groupby(['Geography', 'Gender']).agg({
        'CreditScore': 'mean',
        'EstimatedSalary': 'mean',
        'CustomerId': 'count',
        'Exited': 'mean'
    }).round(2)
    
    profile.columns = ['Avg_CreditScore', 'Avg_Salary', 'Customer_Count', 'Churn_Rate']
    profile['Churn_Rate'] = profile['Churn_Rate'] * 100
    
    return profile


def product_utilization_analysis(df: pd.DataFrame) -> pd.DataFrame:
    """Analyze product distribution and churn"""
    product_stats = df.groupby('NumOfProducts').agg({
        'CustomerId': 'count',
        'Exited': ['sum', 'mean']
    })
    
    product_stats.columns = ['Customer_Count', 'Churned_Count', 'Churn_Rate']
    product_stats['Churn_Rate'] = product_stats['Churn_Rate'] * 100
    product_stats['Retention_Rate'] = 100 - product_stats['Churn_Rate']
    
    return product_stats


def age_bracket_analysis(df: pd.DataFrame) -> pd.DataFrame:
    """Analyze churn by age brackets"""
    if 'Age_Bracket' not in df.columns:
        from src.preprocessing import create_age_brackets
        df = create_age_brackets(df)
    
    age_stats = df.groupby('Age_Bracket').agg({
        'CustomerId': 'count',
        'Exited': ['sum', 'mean']
    })
    
    age_stats.columns = ['Customer_Count', 'Churned_Count', 'Churn_Rate']
    age_stats['Churn_Rate'] = age_stats['Churn_Rate'] * 100
    
    bracket_order = ['18-30', '31-45', '46-60', '60+']
    age_stats = age_stats.reindex(bracket_order)
    
    return age_stats


def balance_segment_analysis(df: pd.DataFrame) -> pd.DataFrame:
    """Analyze churn by balance segments"""
    if 'Balance_Segment' not in df.columns:
        from src.preprocessing import create_balance_segments
        df = create_balance_segments(df)
    
    balance_stats = df.groupby('Balance_Segment').agg({
        'CustomerId': 'count',
        'Exited': ['sum', 'mean'],
        'Balance': 'mean'
    })
    
    balance_stats.columns = ['Customer_Count', 'Churned_Count', 'Churn_Rate', 'Avg_Balance']
    balance_stats['Churn_Rate'] = balance_stats['Churn_Rate'] * 100
    
    segment_order = ['0', '1k-50k', '50k-100k', '>100k']
    balance_stats = balance_stats.reindex(segment_order)
    
    return balance_stats


def credit_score_analysis(df: pd.DataFrame) -> pd.DataFrame:
    """Analyze credit score distribution by churn status"""
    if 'Credit_Bucket' not in df.columns:
        from src.preprocessing import create_credit_buckets
        df = create_credit_buckets(df)
    
    credit_crosstab = pd.crosstab(
        df['Credit_Bucket'], 
        df['Exited'],
        margins=True
    )
    
    bucket_order = ['Poor', 'Fair', 'Good', 'Excellent', 'All']
    credit_crosstab = credit_crosstab.reindex(bucket_order)
    credit_crosstab.columns = ['Retained', 'Churned', 'Total']
    
    return credit_crosstab


def high_value_customer_analysis(df: pd.DataFrame) -> Dict:
    """Analyze churn for high vs low value customers"""
    avg_balance = df['Balance'].mean()
    
    high_balance = df[df['Balance'] > avg_balance]
    low_balance = df[df['Balance'] <= avg_balance]
    
    analysis = {
        'avg_balance_threshold': avg_balance,
        'high_balance': {
            'count': len(high_balance),
            'churn_rate': high_balance['Exited'].mean() * 100,
            'avg_balance': high_balance['Balance'].mean()
        },
        'low_balance': {
            'count': len(low_balance),
            'churn_rate': low_balance['Exited'].mean() * 100,
            'avg_balance': low_balance['Balance'].mean()
        }
    }
    
    return analysis


def tenure_loyalty_analysis(df: pd.DataFrame) -> pd.DataFrame:
    """Analyze loyalty factor by tenure"""
    tenure_stats = df.groupby('Tenure').agg({
        'CustomerId': 'count',
        'Exited': ['sum', 'mean']
    })
    
    tenure_stats.columns = ['Customer_Count', 'Churned_Count', 'Churn_Rate']
    tenure_stats['Churn_Rate'] = tenure_stats['Churn_Rate'] * 100
    tenure_stats['Retention_Rate'] = 100 - tenure_stats['Churn_Rate']
    
    return tenure_stats


def activity_impact_analysis(df: pd.DataFrame) -> pd.DataFrame:
    """Analyze impact of member activity on churn"""
    if 'IsActiveMember_Label' not in df.columns:
        from src.preprocessing import standardize_boolean_columns
        df = standardize_boolean_columns(df)
    
    activity_stats = df.groupby('IsActiveMember_Label').agg({
        'CustomerId': 'count',
        'Exited': ['sum', 'mean']
    })
    
    activity_stats.columns = ['Customer_Count', 'Churned_Count', 'Churn_Rate']
    activity_stats['Churn_Rate'] = activity_stats['Churn_Rate'] * 100
    activity_stats['Retention_Rate'] = 100 - activity_stats['Churn_Rate']
    
    return activity_stats


def geography_analysis(df: pd.DataFrame) -> pd.DataFrame:
    """Analyze churn by geography"""
    geo_stats = df.groupby('Geography').agg({
        'CustomerId': 'count',
        'Exited': ['sum', 'mean'],
        'Balance': 'mean',
        'CreditScore': 'mean'
    })
    
    geo_stats.columns = ['Customer_Count', 'Churned_Count', 'Churn_Rate', 'Avg_Balance', 'Avg_Credit']
    geo_stats['Churn_Rate'] = geo_stats['Churn_Rate'] * 100
    
    return geo_stats


def generate_summary_report(df: pd.DataFrame) -> Dict:
    """Generate comprehensive summary report"""
    report = {
        'total_customers': len(df),
        'overall_churn_rate': calculate_churn_rate(df),
        'avg_credit_score': df['CreditScore'].mean(),
        'avg_balance': df['Balance'].mean(),
        'avg_age': df['Age'].mean(),
        'avg_tenure': df['Tenure'].mean(),
        'active_members_pct': df['IsActiveMember'].mean() * 100,
        'has_credit_card_pct': df['HasCrCard'].mean() * 100
    }
    
    return report
