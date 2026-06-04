# Market & Customer Segmentation Analysis

This project analyzes customer purchasing behavior and segments customers into meaningful groups for targeted marketing campaigns. It includes data preprocessing, exploratory data analysis, K-Means clustering, PCA visualization, cluster profiling, and a Flask dashboard.

## Project Structure

- `data/`
  - `customers.csv` - Raw customer dataset using Indian names and INR values.
  - `segmented_customers.csv` - Output dataset with cluster labels.
- `src/`
  - `data_preprocessing.py` - Data loading, cleaning, and formatting.
  - `eda.py` - Exploratory data analysis and chart generation.
  - `clustering.py` - K-Means segmentation pipeline.
  - `pca_analysis.py` - PCA dimensionality reduction and visualization.
  - `profiling.py` - Cluster profiling and business insight generation.
- `templates/` - Flask HTML templates.
- `static/css/` - Custom dashboard styling.
- `visualizations/` - Saved charts.
- `app.py` - Flask dashboard application.
- `main.py` - Execution pipeline for preprocessing, EDA, clustering, and profiling.
- `requirements.txt` - Python dependencies.

## Installation

1. Create a virtual environment:

```bash
python -m venv venv
```

2. Activate the environment:

```bash
venv\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Project

1. Execute the pipeline to generate visualizations and segments:

```bash
python main.py
```

2. Launch the Flask dashboard:

```bash
python app.py
```

3. Open your browser at `http://127.0.0.1:5000`

## Dashboard Pages

- `Home` - Summary metrics and high-level results.
- `Analytics` - Visualizations for age, gender, income, spending, and correlations.
- `Segments` - Customer table with cluster assignments.
- `Insights` - Cluster profiling and marketing recommendations.

## Business Insights

- High Income High Spending: Ideal for premium loyalty campaigns.
- High Income Low Spending: Best for personalization and luxury promotions.
- Low Income High Spending: Recommend value bundles and repeat purchase incentives.
- Low Income Low Spending: Use awareness campaigns, discounts, and entry-level offers.

## Notes

- The dataset uses realistic Indian customer names and annual income in INR.
- Charts are saved in `visualizations/` in PNG format.
- The Flask dashboard uses a dark Bootstrap theme for a modern, responsive experience.
