# How to Run the Analysis

## Quick Start (Recommended)

1. Open `quick_start.ipynb` from the **project root directory**
2. Run all cells sequentially
3. All visualizations and statistics will be generated

## Running Individual Notebooks

If you want to run the detailed notebooks in the `notebooks/` folder:

### Option 1: Run from Project Root (Easiest)
```bash
# Start Jupyter from project root
cd "Bank Customer Churn & Credit Risk Analysis"
jupyter notebook
```

Then navigate to `notebooks/` and open any notebook.

### Option 2: Run from Notebooks Directory
If you start Jupyter from the notebooks directory, the first cell will automatically adjust paths.

## Troubleshooting

### Import Errors
If you get import errors, make sure you're running from the project root:

```python
import os
print("Current directory:", os.getcwd())
# Should show: .../Bank Customer Churn & Credit Risk Analysis
```

### Module Not Found
Run this test script first:
```bash
python test_setup.py
```

It will verify all imports work correctly.

### Data Not Found
Ensure `Churn_Modelling.csv` is in the `Data/` folder:
```
Bank Customer Churn & Credit Risk Analysis/
└── Data/
    └── Churn_Modelling.csv  ← Must exist here
```

## Notebook Execution Order

1. `01_data_preprocessing.ipynb` - Data cleaning
2. `02_descriptive_statistics.ipynb` - Statistics  
3. `03_data_visualization.ipynb` - Charts
4. `04_insights_reporting.ipynb` - Business insights

Or run `00_main_analysis.ipynb` for the complete pipeline.

## Output Locations

- Visualizations: `outputs/figures/`
- Reports: `outputs/reports/`

These folders are created automatically when you run the analysis.
