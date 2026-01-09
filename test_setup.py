"""
Quick test to verify project setup
"""
import os
import sys

print("Testing project setup...")
print(f"Current directory: {os.getcwd()}")
print(f"Python path: {sys.path[:3]}")

try:
    from config import *
    print("✓ Config imported successfully")
    print(f"✓ DATA_PATH: {DATA_PATH}")
    print(f"✓ OUTPUT_DIR: {OUTPUT_DIR}")
    
    from src import data_loader
    print("✓ data_loader imported successfully")
    
    from src import preprocessing
    print("✓ preprocessing imported successfully")
    
    from src import statistical_analysis
    print("✓ statistical_analysis imported successfully")
    
    from src import visualizations
    print("✓ visualizations imported successfully")
    
    # Test data loading
    print("\nTesting data loading...")
    if os.path.exists(DATA_PATH):
        df = data_loader.load_data()
        print(f"✓ Data loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    else:
        print(f"⚠ Data file not found at: {DATA_PATH}")
        print("Please ensure Churn_Modelling.csv is in the Data/ folder")
    
    print("\n✓ All imports successful!")
    
except Exception as e:
    print(f"\n✗ Error: {e}")
    import traceback
    traceback.print_exc()
