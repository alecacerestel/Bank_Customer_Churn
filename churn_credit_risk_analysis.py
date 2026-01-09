import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. DATA PREPROCESSING

# 1.1 Data Import & Integrity Check
df = pd.read_csv('Data/Churn_Modelling.csv')

print("Dataset shape:", df.shape)
print("\nDuplicate CustomerIds:", df['CustomerId'].duplicated().sum())
print("\nData types:")
print(df.dtypes)

# 1.2 Categorical Standardization
df['IsActiveMember_Label'] = df['IsActiveMember'].map({1: 'Active', 0: 'Inactive'})
df['HasCrCard_Label'] = df['HasCrCard'].map({1: 'Yes', 0: 'No'})
df['Exited_Label'] = df['Exited'].map({1: 'Churned', 0: 'Retained'})

# 1.3 Null Handling
print("\nNull values per column:")
print(df.isnull().sum())

# 2. DESCRIPTIVE STATISTICS

# 2.1 Overall Churn Rate
churn_rate = df['Exited'].mean() * 100
print(f"\nOverall Churn Rate: {churn_rate:.2f}%")

# 2.2 Demographics Profiling
demographics = df.groupby(['Geography', 'Gender']).agg({
    'CreditScore': 'mean',
    'EstimatedSalary': 'mean',
    'CustomerId': 'count'
}).round(2)
demographics.columns = ['Avg_CreditScore', 'Avg_Salary', 'Customer_Count']
print("\nDemographics Profile:")
print(demographics)

# 2.3 Product Utilization
product_dist = df['NumOfProducts'].value_counts().sort_index()
print("\nProduct Distribution:")
print(product_dist)

# 3. DATA VISUALIZATION

# 3.1 Age Bracket Analysis
def age_bracket(age):
    if age <= 30:
        return '18-30'
    elif age <= 45:
        return '31-45'
    elif age <= 60:
        return '46-60'
    else:
        return '60+'

df['Age_Bracket'] = df['Age'].apply(age_bracket)
age_churn = df.groupby('Age_Bracket')['Exited'].agg(['mean', 'count'])
age_churn['churn_rate'] = age_churn['mean'] * 100
age_churn = age_churn.reindex(['18-30', '31-45', '46-60', '60+'])
print("\nChurn Rate by Age Bracket:")
print(age_churn)

# 3.2 Balance vs Churn
def balance_segment(balance):
    if balance == 0:
        return '0'
    elif balance <= 50000:
        return '1k-50k'
    elif balance <= 100000:
        return '50k-100k'
    else:
        return '>100k'

df['Balance_Segment'] = df['Balance'].apply(balance_segment)
balance_churn = df.groupby('Balance_Segment')['Exited'].agg(['sum', 'count', 'mean'])
balance_churn['churn_rate'] = balance_churn['mean'] * 100
balance_churn = balance_churn.reindex(['0', '1k-50k', '50k-100k', '>100k'])
print("\nChurn by Balance Segment:")
print(balance_churn)

# 3.3 Credit Score Distribution
def credit_bucket(score):
    if score < 580:
        return 'Poor'
    elif score < 670:
        return 'Fair'
    elif score < 740:
        return 'Good'
    else:
        return 'Excellent'

df['Credit_Bucket'] = df['CreditScore'].apply(credit_bucket)
credit_analysis = df.groupby(['Credit_Bucket', 'Exited_Label']).size().unstack(fill_value=0)
credit_analysis = credit_analysis.reindex(['Poor', 'Fair', 'Good', 'Excellent'])
print("\nCredit Score Distribution (Active vs Churned):")
print(credit_analysis)

# 4. INSIGHTS AND REPORTING

# 4.1 High Value Risk
avg_balance = df['Balance'].mean()
high_balance = df[df['Balance'] > avg_balance]
low_balance = df[df['Balance'] <= avg_balance]

high_balance_churn = high_balance['Exited'].mean() * 100
low_balance_churn = low_balance['Exited'].mean() * 100

print(f"\nHigh Balance (>{avg_balance:.2f}) Churn Rate: {high_balance_churn:.2f}%")
print(f"Low Balance (<={avg_balance:.2f}) Churn Rate: {low_balance_churn:.2f}%")

# 4.2 Loyalty Factor
tenure_analysis = df.groupby('Tenure')['Exited'].agg(['mean', 'count'])
tenure_analysis['churn_rate'] = tenure_analysis['mean'] * 100
print("\nChurn Rate by Tenure (Years):")
print(tenure_analysis)

# 4.3 Impact of Activity
activity_churn = df.groupby('IsActiveMember_Label')['Exited'].agg(['mean', 'count'])
activity_churn['churn_rate'] = activity_churn['mean'] * 100
print("\nChurn Rate by Activity Status:")
print(activity_churn)

# VISUALIZATION PLOTS
fig, axes = plt.subplots(2, 3, figsize=(18, 12))

# Plot 1: Age Bracket Churn
axes[0, 0].bar(age_churn.index, age_churn['churn_rate'], color='steelblue')
axes[0, 0].set_title('Churn Rate by Age Bracket')
axes[0, 0].set_ylabel('Churn Rate (%)')
axes[0, 0].set_xlabel('Age Group')

# Plot 2: Balance Segment Churn
axes[0, 1].bar(balance_churn.index, balance_churn['churn_rate'], color='coral')
axes[0, 1].set_title('Churn Rate by Balance Segment')
axes[0, 1].set_ylabel('Churn Rate (%)')
axes[0, 1].set_xlabel('Balance Range')

# Plot 3: Credit Score Distribution
credit_analysis.plot(kind='bar', ax=axes[0, 2], color=['green', 'red'])
axes[0, 2].set_title('Credit Score Distribution (Active vs Churned)')
axes[0, 2].set_ylabel('Count')
axes[0, 2].set_xlabel('Credit Bucket')
axes[0, 2].legend(['Retained', 'Churned'])
axes[0, 2].tick_params(axis='x', rotation=45)

# Plot 4: Tenure Analysis
axes[1, 0].plot(tenure_analysis.index, tenure_analysis['churn_rate'], marker='o', color='purple')
axes[1, 0].set_title('Churn Rate by Tenure')
axes[1, 0].set_ylabel('Churn Rate (%)')
axes[1, 0].set_xlabel('Years with Bank')
axes[1, 0].grid(True, alpha=0.3)

# Plot 5: Activity Impact
activity_churn['churn_rate'].plot(kind='bar', ax=axes[1, 1], color='teal')
axes[1, 1].set_title('Churn Rate by Activity Status')
axes[1, 1].set_ylabel('Churn Rate (%)')
axes[1, 1].set_xlabel('Activity Status')
axes[1, 1].tick_params(axis='x', rotation=0)

# Plot 6: Geography Churn
geo_churn = df.groupby('Geography')['Exited'].mean() * 100
geo_churn.plot(kind='bar', ax=axes[1, 2], color='orange')
axes[1, 2].set_title('Churn Rate by Geography')
axes[1, 2].set_ylabel('Churn Rate (%)')
axes[1, 2].set_xlabel('Country')
axes[1, 2].tick_params(axis='x', rotation=0)

plt.tight_layout()
plt.savefig('churn_analysis_dashboard.png', dpi=300, bbox_inches='tight')
plt.show()

print("\nAnalysis complete. Dashboard saved as 'churn_analysis_dashboard.png'")
