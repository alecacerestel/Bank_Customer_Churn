"""
Data loading and validation utilities
"""
import pandas as pd
import numpy as np
from typing import Tuple, Dict
import os
import sys

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import *


def load_data(filepath: str = DATA_PATH) -> pd.DataFrame:
    """Load dataset from CSV file"""
    df = pd.read_csv(filepath)
    return df


def check_duplicates(df: pd.DataFrame, id_col: str = ID_COL) -> Dict:
    """Check for duplicate customer IDs"""
    duplicates = df[id_col].duplicated().sum()
    return {
        'total_records': len(df),
        'duplicate_count': duplicates,
        'has_duplicates': duplicates > 0
    }


def validate_data_types(df: pd.DataFrame) -> pd.DataFrame:
    """Validate and report data types"""
    dtypes_report = pd.DataFrame({
        'Column': df.columns,
        'Data_Type': df.dtypes.values,
        'Non_Null_Count': df.count().values,
        'Null_Count': df.isnull().sum().values
    })
    return dtypes_report


def check_nulls(df: pd.DataFrame, critical_cols: list = None) -> pd.DataFrame:
    """Check for null values in critical columns"""
    if critical_cols is None:
        critical_cols = ['Tenure', 'Balance', 'CreditScore', 'Age']
    
    null_report = pd.DataFrame({
        'Column': critical_cols,
        'Null_Count': [df[col].isnull().sum() for col in critical_cols],
        'Null_Percentage': [df[col].isnull().sum() / len(df) * 100 for col in critical_cols]
    })
    return null_report


def validate_numeric_ranges(df: pd.DataFrame) -> Dict:
    """Validate numeric columns are within expected ranges"""
    validations = {
        'Balance': {
            'min': df['Balance'].min(),
            'max': df['Balance'].max(),
            'negative_count': (df['Balance'] < 0).sum()
        },
        'EstimatedSalary': {
            'min': df['EstimatedSalary'].min(),
            'max': df['EstimatedSalary'].max(),
            'negative_count': (df['EstimatedSalary'] < 0).sum()
        },
        'CreditScore': {
            'min': df['CreditScore'].min(),
            'max': df['CreditScore'].max(),
            'out_of_range': ((df['CreditScore'] < 300) | (df['CreditScore'] > 850)).sum()
        }
    }
    return validations


def get_data_summary(df: pd.DataFrame) -> Dict:
    """Generate comprehensive data summary"""
    summary = {
        'shape': df.shape,
        'columns': list(df.columns),
        'memory_usage': f"{df.memory_usage(deep=True).sum() / 1024**2:.2f} MB",
        'numeric_cols': df.select_dtypes(include=[np.number]).columns.tolist(),
        'categorical_cols': df.select_dtypes(include=['object']).columns.tolist()
    }
    return summary
