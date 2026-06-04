"""Flask dashboard for Market & Customer Segmentation Analysis."""

import os
from flask import Flask, render_template
import pandas as pd

app = Flask(__name__, template_folder='templates', static_folder='static')

DATA_PATH = os.path.join(os.path.dirname(__file__), 'data', 'segmented_customers.csv')


def load_dashboard_data() -> pd.DataFrame:
    if not os.path.exists(DATA_PATH):
        raise FileNotFoundError('Segmented customer data not found. Run main.py first.')
    return pd.read_csv(DATA_PATH)


def get_summary_metrics(df: pd.DataFrame) -> dict:
    return {
        'total_customers': int(df.shape[0]),
        'average_income': f"₹{int(df['AnnualIncome'].mean()):,}",
        'average_spending': round(df['SpendingScore'].mean(), 1),
        'total_clusters': int(df['Cluster'].nunique())
    }


def get_insights(df: pd.DataFrame) -> dict:
    cluster_profile = df.groupby('Cluster').agg(
        AverageAge=('Age', 'mean'),
        AverageIncome=('AnnualIncome', 'mean'),
        AverageSpendingScore=('SpendingScore', 'mean'),
        Customers=('CustomerID', 'count')
    ).reset_index()
    cluster_profile['AverageIncome'] = cluster_profile['AverageIncome'].round(0).astype(int)
    insights = []
    for _, row in cluster_profile.iterrows():
        score = row['AverageSpendingScore']
        income = row['AverageIncome']
        if income >= 1000000 and score >= 60:
            recommendation = 'Premium customers: Run exclusive offers and VIP loyalty programs.'
        elif income >= 1000000 and score < 60:
            recommendation = 'Affluent but conservative spenders: Nurture with high-touch personalization.'
        elif income < 1000000 and score >= 60:
            recommendation = 'Value-focused buyers: Highlight discounts, repeat-buy rewards, and bundles.'
        else:
            recommendation = 'Conservative low-value customers: Use educational campaigns and entry-level offers.'
        insights.append({
            'cluster': int(row['Cluster']),
            'average_age': round(row['AverageAge'], 1),
            'average_income': f"₹{int(row['AverageIncome']):,}",
            'average_spending_score': round(row['AverageSpendingScore'], 1),
            'customers': int(row['Customers']),
            'recommendation': recommendation
        })
    return insights


@app.route('/')
def home():
    df = load_dashboard_data()
    summary = get_summary_metrics(df)
    return render_template('index.html', summary=summary)


@app.route('/analytics')
def analytics():
    df = load_dashboard_data()
    return render_template('analytics.html', summary=get_summary_metrics(df))


@app.route('/segments')
def segments():
    df = load_dashboard_data()
    table_data = df.to_dict(orient='records')
    return render_template('segments.html', customers=table_data)


@app.route('/insights')
def insights():
    df = load_dashboard_data()
    insights_data = get_insights(df)
    return render_template('insights.html', insights=insights_data)


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
