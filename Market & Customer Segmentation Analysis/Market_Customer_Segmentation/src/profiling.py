"""Cluster profiling and business insight generation."""

import pandas as pd


def profile_clusters(df: pd.DataFrame, cluster_col: str = 'Cluster') -> pd.DataFrame:
    """Generate average metrics and counts per cluster."""
    profile = df.groupby(cluster_col).agg(
        AverageAge=('Age', 'mean'),
        AverageIncome=('AnnualIncome', 'mean'),
        AverageSpendingScore=('SpendingScore', 'mean'),
        Customers=('CustomerID', 'count')
    ).reset_index()
    profile['AverageIncome'] = profile['AverageIncome'].round(0).astype(int)
    profile['AverageAge'] = profile['AverageAge'].round(1)
    profile['AverageSpendingScore'] = profile['AverageSpendingScore'].round(1)
    return profile


def generate_insights(profile_df: pd.DataFrame) -> pd.DataFrame:
    """Create business recommendations for each cluster."""
    insight_rows = []
    for _, row in profile_df.iterrows():
        income = row['AverageIncome']
        score = row['AverageSpendingScore']
        label = row['Cluster']
        if income >= 1000000 and score >= 60:
            recommendation = 'High Income High Spending: Target with premium loyalty offers.'
        elif income >= 1000000 and score < 60:
            recommendation = 'High Income Low Spending: Use personalized luxury promotions.'
        elif income < 1000000 and score >= 60:
            recommendation = 'Low Income High Spending: Encourage repeat purchases with value bundles.'
        else:
            recommendation = 'Low Income Low Spending: Focus on awareness campaigns and discounts.'
        insight_rows.append({
            'Cluster': label,
            'Insight': recommendation
        })
    return pd.DataFrame(insight_rows)
