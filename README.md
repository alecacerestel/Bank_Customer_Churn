# Bank Customer Churn & Credit Risk Analysis

Complete data engineering project analyzing customer demographics, credit scores, and financial behaviors to identify key factors contributing to customer attrition and credit risk profiling.

## Project Structure

```
Bank Customer Churn & Credit Risk Analysis/
├── Data/                           # Raw data files
│   └── Churn_Modelling.csv
├── notebooks/                      # Jupyter notebooks for analysis
│   ├── 00_main_analysis.ipynb     # Main orchestrator
│   ├── 01_data_preprocessing.ipynb
│   ├── 02_descriptive_statistics.ipynb
│   ├── 03_data_visualization.ipynb
│   └── 04_insights_reporting.ipynb
├── src/                           # Reusable Python modules
│   ├── __init__.py
│   ├── data_loader.py            # Data loading and validation
│   ├── preprocessing.py          # Data transformation
│   ├── statistical_analysis.py   # Statistical computations
│   └── visualizations.py         # Plotting functions
├── outputs/                       # Generated outputs
│   ├── figures/                  # Visualizations (PNG)
│   └── reports/                  # Statistical reports (CSV, JSON)
├── config.py                      # Configuration settings
└── README.md                      # This file
```

## Features

### 1. Data Preprocessing
- Data integrity checks (duplicates, data types)
- Categorical standardization (boolean to readable labels)
- Null value handling
- Numeric range validation

### 2. Descriptive Statistics
- Overall churn rate calculation
- Demographics profiling by geography and gender
- Product utilization analysis
- Comprehensive statistical summaries

### 3. Data Visualization
- Age bracket segmentation analysis
- Balance vs churn comparison
- Credit score distribution
- Tenure loyalty analysis
- Activity impact visualization
- Comprehensive dashboard

### 4. Insights & Reporting
- High-value customer risk assessment
- Loyalty factor correlation
- Member activity impact quantification
- Business recommendations
- Executive summary generation

## Key Analysis Areas

### Segmentation Logic
- **Age Brackets**: 18-30, 31-45, 46-60, 60+
- **Balance Segments**: 0, 1k-50k, 50k-100k, >100k
- **Credit Buckets**: Poor (<580), Fair (580-669), Good (670-739), Excellent (740+)

### Business Metrics
- Churn rate by customer segment
- Retention patterns by tenure
- Product portfolio performance
- Geographic market analysis
- Credit risk profiling

## Getting Started

### Prerequisites
```bash
pandas
numpy
matplotlib
seaborn
```

### Running the Analysis

#### Option 1: Full Pipeline
Run the main orchestrator notebook:
```
notebooks/00_main_analysis.ipynb
```

#### Option 2: Individual Components
Execute notebooks sequentially:
1. `01_data_preprocessing.ipynb` - Data cleaning and preparation
2. `02_descriptive_statistics.ipynb` - Statistical analysis
3. `03_data_visualization.ipynb` - Generate visualizations
4. `04_insights_reporting.ipynb` - Business insights

### Using Modules Directly

```python
from src import data_loader, preprocessing, statistical_analysis, visualizations
from config import *

# Load data
df = data_loader.load_data()

# Preprocess
df = preprocessing.standardize_boolean_columns(df)
df = preprocessing.create_age_brackets(df)

# Analyze
churn_rate = statistical_analysis.calculate_churn_rate(df)
demographics = statistical_analysis.demographics_profile(df)

# Visualize
visualizations.create_comprehensive_dashboard(df, 'dashboard.png')
```

## Key Findings

The analysis identifies:
- Critical churn drivers across demographics
- High-risk customer segments
- Impact of customer engagement on retention
- Product utilization patterns
- Geographic market differences

## Outputs

### Reports (CSV/JSON)
- Demographics profile
- Product utilization statistics
- Age bracket analysis
- Geography analysis
- Business recommendations
- Executive summary

### Visualizations (PNG)
- Churn distribution
- Age bracket churn rates
- Balance segment analysis
- Credit score distribution
- Tenure loyalty trends
- Activity impact comparison
- Comprehensive dashboard

## Scalability & Extension

The modular architecture allows:
- Easy addition of new analysis modules
- Custom segmentation logic
- Additional data sources integration
- Machine learning model integration
- Automated reporting pipelines

## Configuration

Edit `config.py` to customize:
- File paths
- Segmentation thresholds
- Visualization settings
- Color schemes
- Output formats

## Technical Highlights

- **Modular Design**: Reusable components in `src/`
- **Configuration Management**: Centralized settings
- **Clean Code**: Type hints, docstrings, PEP 8 compliant
- **Reproducibility**: Consistent random seeds and parameters
- **Scalability**: Efficient pandas operations
- **Maintainability**: Clear separation of concerns