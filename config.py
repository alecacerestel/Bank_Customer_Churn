"""
Configuration file for Bank Customer Churn & Credit Risk Analysis
"""
import os

# Get the project root directory
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))

# File paths (absolute paths from project root)
DATA_PATH = os.path.join(PROJECT_ROOT, 'Data', 'Churn_Modelling.csv')
OUTPUT_DIR = os.path.join(PROJECT_ROOT, 'outputs') + os.sep
FIGURES_DIR = os.path.join(PROJECT_ROOT, 'outputs', 'figures') + os.sep
REPORTS_DIR = os.path.join(PROJECT_ROOT, 'outputs', 'reports') + os.sep

# Column names
ID_COL = 'CustomerId'
TARGET_COL = 'Exited'
NUMERIC_COLS = ['CreditScore', 'Age', 'Tenure', 'Balance', 'NumOfProducts', 'EstimatedSalary']
CATEGORICAL_COLS = ['Geography', 'Gender']
BOOLEAN_COLS = ['HasCrCard', 'IsActiveMember', 'Exited']

# Business logic constants
AGE_BRACKETS = {
    '18-30': (0, 30),
    '31-45': (31, 45),
    '46-60': (46, 60),
    '60+': (61, 200)
}

BALANCE_SEGMENTS = {
    '0': (0, 0),
    '1k-50k': (1, 50000),
    '50k-100k': (50001, 100000),
    '>100k': (100001, float('inf'))
}

CREDIT_SCORE_BUCKETS = {
    'Poor': (0, 579),
    'Fair': (580, 669),
    'Good': (670, 739),
    'Excellent': (740, 850)
}

# Label mappings
LABEL_MAPPINGS = {
    'IsActiveMember': {1: 'Active', 0: 'Inactive'},
    'HasCrCard': {1: 'Yes', 0: 'No'},
    'Exited': {1: 'Churned', 0: 'Retained'}
}

# Visualization settings
PLOT_STYLE = 'seaborn-v0_8-darkgrid'
FIG_SIZE = (15, 10)
DPI = 300
COLOR_PALETTE = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd', '#8c564b']
