# Customer Segmentation using K-Means

## Project Overview

This project uses K-Means clustering to segment customers based on their annual income and spending score.

The project combines Python machine learning with Power BI visualization to identify different customer segments.

## Technologies Used

- Python
- Pandas
- Scikit-learn
- K-Means Clustering
- Power BI
- CSV

## Project Workflow

1. Load customer data from CSV.
2. Select Annual Income and Spending Score.
3. Standardize the selected features.
4. Apply K-Means clustering.
5. Assign customers to 5 clusters.
6. Export the clustered dataset.
7. Import the clustered data into Power BI.
8. Create interactive visualizations and cluster analysis.

## Files

### Data
- `customer_data.csv` - Original customer dataset.
- `customer_data_clustered.csv` - Dataset with K-Means cluster assignments.

### Python
- `customer_clustering.py` - Python script used for customer clustering.

### Power BI
- `Customer-Segmentation-Project.pbix` - Interactive Power BI dashboard.

## Results

The K-Means model divides customers into 5 customer segments based on annual income and spending score.

The Power BI dashboard provides:

- Customer count by cluster
- Income vs spending analysis
- Cluster distribution
- Customer-level cluster information
- Cluster filtering

## Objective

The objective is to demonstrate how machine learning clustering can be combined with business intelligence tools to understand customer behavior and support customer segmentation.