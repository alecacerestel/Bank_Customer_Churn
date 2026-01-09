"""
Visualization utilities for churn analysis
"""
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Tuple, List, Optional
import os
import sys

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import *


def setup_plot_style():
    """Setup consistent plot styling"""
    try:
        plt.style.use('seaborn-v0_8-darkgrid')
    except:
        plt.style.use('default')
    sns.set_palette(COLOR_PALETTE)


def plot_churn_distribution(df: pd.DataFrame, save_path: Optional[str] = None):
    """Plot churn distribution"""
    setup_plot_style()
    fig, ax = plt.subplots(figsize=(8, 6))
    
    churn_counts = df['Exited'].value_counts()
    colors = [COLOR_PALETTE[0], COLOR_PALETTE[3]]
    
    ax.bar(['Retained', 'Churned'], churn_counts.values, color=colors, alpha=0.8)
    ax.set_ylabel('Number of Customers')
    ax.set_title('Customer Churn Distribution')
    
    for i, v in enumerate(churn_counts.values):
        ax.text(i, v + 100, str(v), ha='center', fontweight='bold')
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=DPI, bbox_inches='tight')
    
    return fig


def plot_age_bracket_churn(df: pd.DataFrame, save_path: Optional[str] = None):
    """Plot churn rate by age bracket"""
    setup_plot_style()
    
    if 'Age_Bracket' not in df.columns:
        from src.preprocessing import create_age_brackets
        df = create_age_brackets(df)
    
    age_stats = df.groupby('Age_Bracket')['Exited'].agg(['mean', 'count'])
    age_stats['churn_rate'] = age_stats['mean'] * 100
    age_stats = age_stats.reindex(['18-30', '31-45', '46-60', '60+'])
    
    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.bar(age_stats.index, age_stats['churn_rate'], color=COLOR_PALETTE[0], alpha=0.8)
    
    ax.set_xlabel('Age Bracket')
    ax.set_ylabel('Churn Rate (%)')
    ax.set_title('Churn Rate by Age Bracket')
    ax.grid(axis='y', alpha=0.3)
    
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}%', ha='center', va='bottom', fontweight='bold')
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=DPI, bbox_inches='tight')
    
    return fig


def plot_balance_segment_churn(df: pd.DataFrame, save_path: Optional[str] = None):
    """Plot churn by balance segments"""
    setup_plot_style()
    
    if 'Balance_Segment' not in df.columns:
        from src.preprocessing import create_balance_segments
        df = create_balance_segments(df)
    
    balance_stats = df.groupby('Balance_Segment')['Exited'].mean() * 100
    balance_stats = balance_stats.reindex(['0', '1k-50k', '50k-100k', '>100k'])
    
    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.bar(balance_stats.index, balance_stats.values, color=COLOR_PALETTE[1], alpha=0.8)
    
    ax.set_xlabel('Balance Segment')
    ax.set_ylabel('Churn Rate (%)')
    ax.set_title('Churn Rate by Balance Segment')
    ax.grid(axis='y', alpha=0.3)
    
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}%', ha='center', va='bottom', fontweight='bold')
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=DPI, bbox_inches='tight')
    
    return fig


def plot_credit_score_distribution(df: pd.DataFrame, save_path: Optional[str] = None):
    """Plot credit score distribution by churn status"""
    setup_plot_style()
    
    if 'Credit_Bucket' not in df.columns:
        from src.preprocessing import create_credit_buckets
        df = create_credit_buckets(df)
    
    fig, ax = plt.subplots(figsize=(12, 6))
    
    credit_data = pd.crosstab(df['Credit_Bucket'], df['Exited'])
    credit_data = credit_data.reindex(['Poor', 'Fair', 'Good', 'Excellent'])
    
    credit_data.plot(kind='bar', ax=ax, color=[COLOR_PALETTE[2], COLOR_PALETTE[3]], alpha=0.8)
    
    ax.set_xlabel('Credit Score Bucket')
    ax.set_ylabel('Number of Customers')
    ax.set_title('Credit Score Distribution by Churn Status')
    ax.legend(['Retained', 'Churned'])
    ax.tick_params(axis='x', rotation=45)
    ax.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=DPI, bbox_inches='tight')
    
    return fig


def plot_tenure_analysis(df: pd.DataFrame, save_path: Optional[str] = None):
    """Plot tenure vs churn rate"""
    setup_plot_style()
    
    tenure_stats = df.groupby('Tenure')['Exited'].mean() * 100
    
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.plot(tenure_stats.index, tenure_stats.values, marker='o', 
            linewidth=2, markersize=8, color=COLOR_PALETTE[4])
    
    ax.set_xlabel('Tenure (Years)')
    ax.set_ylabel('Churn Rate (%)')
    ax.set_title('Churn Rate by Customer Tenure')
    ax.grid(True, alpha=0.3)
    ax.set_xticks(range(0, 11))
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=DPI, bbox_inches='tight')
    
    return fig


def plot_activity_impact(df: pd.DataFrame, save_path: Optional[str] = None):
    """Plot impact of activity on churn"""
    setup_plot_style()
    
    if 'IsActiveMember_Label' not in df.columns:
        from src.preprocessing import standardize_boolean_columns
        df = standardize_boolean_columns(df)
    
    activity_stats = df.groupby('IsActiveMember_Label')['Exited'].mean() * 100
    
    fig, ax = plt.subplots(figsize=(8, 6))
    bars = ax.bar(activity_stats.index, activity_stats.values, color=COLOR_PALETTE[5], alpha=0.8)
    
    ax.set_xlabel('Activity Status')
    ax.set_ylabel('Churn Rate (%)')
    ax.set_title('Churn Rate by Member Activity Status')
    ax.grid(axis='y', alpha=0.3)
    
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}%', ha='center', va='bottom', fontweight='bold')
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=DPI, bbox_inches='tight')
    
    return fig


def plot_geography_comparison(df: pd.DataFrame, save_path: Optional[str] = None):
    """Plot geography comparison"""
    setup_plot_style()
    
    geo_stats = df.groupby('Geography')['Exited'].mean() * 100
    
    fig, ax = plt.subplots(figsize=(10, 6))
    bars = ax.bar(geo_stats.index, geo_stats.values, color=COLOR_PALETTE[:3], alpha=0.8)
    
    ax.set_xlabel('Country')
    ax.set_ylabel('Churn Rate (%)')
    ax.set_title('Churn Rate by Geography')
    ax.grid(axis='y', alpha=0.3)
    
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}%', ha='center', va='bottom', fontweight='bold')
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=DPI, bbox_inches='tight')
    
    return fig


def create_comprehensive_dashboard(df: pd.DataFrame, save_path: Optional[str] = None):
    """Create comprehensive analysis dashboard"""
    setup_plot_style()
    
    from src.preprocessing import create_age_brackets, create_balance_segments, create_credit_buckets
    df = create_age_brackets(df)
    df = create_balance_segments(df)
    df = create_credit_buckets(df)
    
    fig = plt.figure(figsize=(20, 12))
    gs = fig.add_gridspec(3, 3, hspace=0.3, wspace=0.3)
    
    # Plot 1: Age Bracket
    ax1 = fig.add_subplot(gs[0, 0])
    age_stats = df.groupby('Age_Bracket')['Exited'].mean() * 100
    age_stats = age_stats.reindex(['18-30', '31-45', '46-60', '60+'])
    ax1.bar(age_stats.index, age_stats.values, color=COLOR_PALETTE[0], alpha=0.8)
    ax1.set_title('Churn Rate by Age Bracket', fontweight='bold')
    ax1.set_ylabel('Churn Rate (%)')
    ax1.tick_params(axis='x', rotation=45)
    
    # Plot 2: Balance Segment
    ax2 = fig.add_subplot(gs[0, 1])
    balance_stats = df.groupby('Balance_Segment')['Exited'].mean() * 100
    balance_stats = balance_stats.reindex(['0', '1k-50k', '50k-100k', '>100k'])
    ax2.bar(balance_stats.index, balance_stats.values, color=COLOR_PALETTE[1], alpha=0.8)
    ax2.set_title('Churn Rate by Balance', fontweight='bold')
    ax2.set_ylabel('Churn Rate (%)')
    
    # Plot 3: Geography
    ax3 = fig.add_subplot(gs[0, 2])
    geo_stats = df.groupby('Geography')['Exited'].mean() * 100
    ax3.bar(geo_stats.index, geo_stats.values, color=COLOR_PALETTE[:3], alpha=0.8)
    ax3.set_title('Churn Rate by Geography', fontweight='bold')
    ax3.set_ylabel('Churn Rate (%)')
    
    # Plot 4: Credit Score Distribution
    ax4 = fig.add_subplot(gs[1, 0])
    credit_data = pd.crosstab(df['Credit_Bucket'], df['Exited'])
    credit_data = credit_data.reindex(['Poor', 'Fair', 'Good', 'Excellent'])
    credit_data.plot(kind='bar', ax=ax4, color=[COLOR_PALETTE[2], COLOR_PALETTE[3]], alpha=0.8)
    ax4.set_title('Credit Score Distribution', fontweight='bold')
    ax4.set_ylabel('Count')
    ax4.legend(['Retained', 'Churned'])
    ax4.tick_params(axis='x', rotation=45)
    
    # Plot 5: Tenure Analysis
    ax5 = fig.add_subplot(gs[1, 1])
    tenure_stats = df.groupby('Tenure')['Exited'].mean() * 100
    ax5.plot(tenure_stats.index, tenure_stats.values, marker='o', color=COLOR_PALETTE[4])
    ax5.set_title('Churn Rate by Tenure', fontweight='bold')
    ax5.set_ylabel('Churn Rate (%)')
    ax5.set_xlabel('Years')
    ax5.grid(True, alpha=0.3)
    
    # Plot 6: Activity Status
    ax6 = fig.add_subplot(gs[1, 2])
    activity_data = pd.crosstab(df['IsActiveMember'], df['Exited'])
    activity_data.index = ['Inactive', 'Active']
    activity_data.plot(kind='bar', ax=ax6, color=[COLOR_PALETTE[2], COLOR_PALETTE[3]], alpha=0.8)
    ax6.set_title('Activity vs Churn', fontweight='bold')
    ax6.set_ylabel('Count')
    ax6.legend(['Retained', 'Churned'])
    ax6.tick_params(axis='x', rotation=0)
    
    # Plot 7: Product Distribution
    ax7 = fig.add_subplot(gs[2, 0])
    product_stats = df.groupby('NumOfProducts')['Exited'].mean() * 100
    ax7.bar(product_stats.index, product_stats.values, color=COLOR_PALETTE[5], alpha=0.8)
    ax7.set_title('Churn Rate by Number of Products', fontweight='bold')
    ax7.set_ylabel('Churn Rate (%)')
    ax7.set_xlabel('Number of Products')
    
    # Plot 8: Gender Comparison
    ax8 = fig.add_subplot(gs[2, 1])
    gender_stats = df.groupby('Gender')['Exited'].mean() * 100
    ax8.bar(gender_stats.index, gender_stats.values, color=COLOR_PALETTE[:2], alpha=0.8)
    ax8.set_title('Churn Rate by Gender', fontweight='bold')
    ax8.set_ylabel('Churn Rate (%)')
    
    # Plot 9: Age Distribution
    ax9 = fig.add_subplot(gs[2, 2])
    df[df['Exited']==0]['Age'].hist(bins=20, alpha=0.6, label='Retained', ax=ax9, color=COLOR_PALETTE[2])
    df[df['Exited']==1]['Age'].hist(bins=20, alpha=0.6, label='Churned', ax=ax9, color=COLOR_PALETTE[3])
    ax9.set_title('Age Distribution by Churn Status', fontweight='bold')
    ax9.set_ylabel('Frequency')
    ax9.set_xlabel('Age')
    ax9.legend()
    
    fig.suptitle('Bank Customer Churn Analysis Dashboard', fontsize=16, fontweight='bold', y=0.995)
    
    if save_path:
        plt.savefig(save_path, dpi=DPI, bbox_inches='tight')
    
    return fig
