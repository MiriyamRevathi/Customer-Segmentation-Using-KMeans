"""Exploratory Data Analysis visualizations for customer segmentation."""

import os
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd


sns.set(style='darkgrid', palette='muted')


def _save_figure(fig, save_path: str) -> None:
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    fig.tight_layout()
    fig.savefig(save_path, dpi=180, facecolor='black', bbox_inches='tight')
    plt.close(fig)


def plot_age_distribution(df: pd.DataFrame, save_path: str) -> None:
    fig, ax = plt.subplots(figsize=(8, 5), facecolor='#121212')
    ax.set_facecolor('#121212')
    sns.histplot(df['Age'], kde=True, color='#1f77b4', ax=ax)
    ax.set_title('Age Distribution', color='white')
    ax.set_xlabel('Age', color='white')
    ax.set_ylabel('Count', color='white')
    ax.tick_params(colors='white')
    _save_figure(fig, save_path)


def plot_gender_distribution(df: pd.DataFrame, save_path: str) -> None:
    fig, ax = plt.subplots(figsize=(6, 5), facecolor='#121212')
    ax.set_facecolor('#121212')
    gender_counts = df['Gender'].value_counts()
    sns.barplot(x=gender_counts.index, y=gender_counts.values, palette='pastel', ax=ax)
    ax.set_title('Gender Distribution', color='white')
    ax.set_xlabel('Gender', color='white')
    ax.set_ylabel('Count', color='white')
    ax.tick_params(colors='white')
    _save_figure(fig, save_path)


def plot_income_distribution(df: pd.DataFrame, save_path: str) -> None:
    fig, ax = plt.subplots(figsize=(8, 5), facecolor='#121212')
    ax.set_facecolor('#121212')
    sns.histplot(df['AnnualIncome'], kde=True, color='#2ca02c', ax=ax)
    ax.set_title('Annual Income Distribution', color='white')
    ax.set_xlabel('Annual Income (₹)', color='white')
    ax.set_ylabel('Count', color='white')
    ax.tick_params(colors='white')
    _save_figure(fig, save_path)


def plot_spending_distribution(df: pd.DataFrame, save_path: str) -> None:
    fig, ax = plt.subplots(figsize=(8, 5), facecolor='#121212')
    ax.set_facecolor('#121212')
    sns.histplot(df['SpendingScore'], kde=True, color='#d62728', ax=ax)
    ax.set_title('Spending Score Distribution', color='white')
    ax.set_xlabel('Spending Score', color='white')
    ax.set_ylabel('Count', color='white')
    ax.tick_params(colors='white')
    _save_figure(fig, save_path)


def plot_income_vs_spending(df: pd.DataFrame, save_path: str) -> None:
    fig, ax = plt.subplots(figsize=(8, 6), facecolor='#121212')
    ax.set_facecolor('#121212')
    sns.scatterplot(x='AnnualIncome', y='SpendingScore', hue='Gender', data=df, palette='Set2', s=80, ax=ax)
    ax.set_title('Income vs Spending Score', color='white')
    ax.set_xlabel('Annual Income (₹)', color='white')
    ax.set_ylabel('Spending Score', color='white')
    ax.tick_params(colors='white')
    ax.legend(facecolor='#1e1e1e', edgecolor='white', labelcolor='white')
    _save_figure(fig, save_path)


def plot_correlation_heatmap(df: pd.DataFrame, save_path: str) -> None:
    fig, ax = plt.subplots(figsize=(8, 6), facecolor='#121212')
    ax.set_facecolor('#121212')
    corr = df[['Age', 'AnnualIncome', 'SpendingScore']].corr()
    sns.heatmap(corr, annot=True, cmap='viridis', linewidths=0.8, ax=ax)
    ax.set_title('Correlation Heatmap', color='white')
    _save_figure(fig, save_path)


def run_eda(df: pd.DataFrame, output_dir: str) -> None:
    os.makedirs(output_dir, exist_ok=True)
    plot_age_distribution(df, os.path.join(output_dir, 'age_distribution.png'))
    plot_gender_distribution(df, os.path.join(output_dir, 'gender_distribution.png'))
    plot_income_distribution(df, os.path.join(output_dir, 'income_distribution.png'))
    plot_spending_distribution(df, os.path.join(output_dir, 'spending_distribution.png'))
    plot_income_vs_spending(df, os.path.join(output_dir, 'income_vs_spending.png'))
    plot_correlation_heatmap(df, os.path.join(output_dir, 'correlation_heatmap.png'))
