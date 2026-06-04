"""Customer segmentation using K-Means clustering."""

import os
import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt


FEATURE_COLUMNS = ['Age', 'AnnualIncome', 'SpendingScore']


def select_features(df: pd.DataFrame) -> pd.DataFrame:
    """Select the features used for clustering."""
    return df[FEATURE_COLUMNS].copy()


def scale_features(features: pd.DataFrame) -> np.ndarray:
    """Standardize feature values before clustering."""
    scaler = StandardScaler()
    return scaler.fit_transform(features)


def find_optimal_k(X_scaled: np.ndarray, output_path: str, max_k: int = 10) -> int:
    """Use the elbow method to determine the optimal number of clusters."""
    distortions = []
    K = range(1, max_k + 1)

    for k in K:
        model = KMeans(n_clusters=k, random_state=42, n_init=10)
        model.fit(X_scaled)
        distortions.append(model.inertia_)

    fig, ax = plt.subplots(figsize=(8, 5), facecolor='#121212')
    ax.set_facecolor('#121212')
    ax.plot(K, distortions, 'o-', color='#1f77b4')
    ax.set_title('Elbow Method for Optimal K', color='white')
    ax.set_xlabel('Number of clusters (K)', color='white')
    ax.set_ylabel('Inertia', color='white')
    ax.tick_params(colors='white')
    fig.tight_layout()
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    fig.savefig(output_path, dpi=180, facecolor='black', bbox_inches='tight')
    plt.close(fig)

    deltas = np.diff(distortions)
    elbow = np.argmin(deltas[1:] / deltas[:-1] + 1e-9) + 2
    return elbow


def run_kmeans(X_scaled: np.ndarray, n_clusters: int) -> np.ndarray:
    """Fit K-Means and return cluster labels."""
    model = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
    labels = model.fit_predict(X_scaled)
    return labels


def assign_clusters(df: pd.DataFrame, labels: np.ndarray) -> pd.DataFrame:
    """Attach cluster labels to the customer DataFrame."""
    df_copy = df.copy()
    df_copy['Cluster'] = labels
    return df_copy


def save_segmented_data(df: pd.DataFrame, output_path: str) -> None:
    """Save segmented customer data to CSV."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)


def build_segments(df: pd.DataFrame, output_dir: str) -> pd.DataFrame:
    """Run clustering pipeline and save segmented output."""
    features = select_features(df)
    scaled = scale_features(features)
    optimal_k = find_optimal_k(scaled, os.path.join(output_dir, 'elbow_method.png'), max_k=10)
    labels = run_kmeans(scaled, optimal_k)
    segmented = assign_clusters(df, labels)
    save_segmented_data(segmented, os.path.join(output_dir, '..', 'data', 'segmented_customers.csv'))
    return segmented
