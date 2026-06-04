"""PCA visualization for customer segments."""

import os
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA
import pandas as pd


def run_pca(df: pd.DataFrame, feature_columns, save_path: str) -> pd.DataFrame:
    """Reduce feature dimensions to 2D with PCA and create a scatter plot."""
    pca = PCA(n_components=2, random_state=42)
    pca_result = pca.fit_transform(df[feature_columns])
    plot_df = pd.DataFrame(pca_result, columns=['PCA1', 'PCA2'])
    plot_df['Cluster'] = df['Cluster'].astype(str)

    fig, ax = plt.subplots(figsize=(9, 6), facecolor='#121212')
    ax.set_facecolor('#121212')
    scatter = ax.scatter(
        plot_df['PCA1'],
        plot_df['PCA2'],
        c=plot_df['Cluster'].astype(int),
        cmap='tab10',
        s=70,
        alpha=0.9,
        edgecolors='w'
    )
    legend = ax.legend(*scatter.legend_elements(), title='Cluster', facecolor='#1e1e1e', edgecolor='white')
    ax.add_artist(legend)
    ax.set_title('2D PCA Scatter Plot of Customer Segments', color='white')
    ax.set_xlabel('PCA Component 1', color='white')
    ax.set_ylabel('PCA Component 2', color='white')
    ax.tick_params(colors='white')
    fig.tight_layout()
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    fig.savefig(save_path, dpi=180, facecolor='black', bbox_inches='tight')
    plt.close(fig)

    return plot_df
