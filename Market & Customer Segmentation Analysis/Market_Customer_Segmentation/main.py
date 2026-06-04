"""Pipeline runner for the Market & Customer Segmentation project."""

import os
from src.data_preprocessing import preprocess_data
from src.eda import run_eda
from src.clustering import build_segments
from src.pca_analysis import run_pca
from src.profiling import profile_clusters, generate_insights


def main() -> None:
    project_root = os.path.dirname(__file__)
    data_path = os.path.join(project_root, 'data', 'customers.csv')
    visualization_path = os.path.join(project_root, 'visualizations')

    print('Loading and preprocessing data...')
    df = preprocess_data(data_path)

    print('Running exploratory data analysis...')
    run_eda(df, visualization_path)

    print('Building customer segments...')
    segmented = build_segments(df, visualization_path)

    print('Running PCA analysis...')
    run_pca(segmented, ['Age', 'AnnualIncome', 'SpendingScore'], os.path.join(visualization_path, 'pca_scatter.png'))

    print('Generating cluster profile and insights...')
    profile = profile_clusters(segmented)
    insights = generate_insights(profile)

    print('\nProject pipeline completed successfully.')
    print(f'Total customers: {segmented.shape[0]}')
    print(f'Cluster profile:\n{profile.to_string(index=False)}')
    print('\nBusiness insights:')
    for insight in insights:
        print(f"Cluster {insight['Cluster']}: {insight['Insight']}")


if __name__ == '__main__':
    main()
