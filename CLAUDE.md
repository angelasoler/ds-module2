# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is **Training Piscine Data Science - Module 2: Data Visualization**, a pedagogical project focused on learning data visualization techniques and customer segmentation through clustering algorithms.

### Learning Objectives

The project teaches fundamental data analysis and visualization concepts through progressive exercises:
1. **Pie charts** - Understanding event type distribution (user behavior)
2. **Line/bar charts** - Time series analysis of purchases and customer spending
3. **Box plots** - Statistical distribution analysis of prices and basket values
4. **Bar charts** - Frequency distribution analysis
5. **Elbow method** - Finding optimal number of clusters for customer segmentation
6. **Clustering** - K-means customer segmentation for targeted marketing campaigns

**Critical concept**: This module builds on the cleaned data from Module 1. The data warehouse from Module 1 must be properly set up and contain the deduplicated `customers_clean` or final `customer_items` table with February 2023 data.

## Data Source & Prerequisites

### Required: Module 1 Data Warehouse
All exercises connect to the PostgreSQL database created in Module 1 containing:
- **Source table**: `customer_items` or `customers_clean` (from Module 1 ex02/ex03)
- **Date range**: October 2022 - February 2023 (February data must be included)
- **Key columns**: `event_time`, `event_type`, `product_id`, `price`, `user_id`, `user_session`

**Important warning from subject**: "All the graphs are done without the February data, you have to redo them all with the new data"

### Currency Note
All prices are in **Altairian Dollars** (fictional currency for the project)

## Exercise Structure

### Exercise 00: American apple Pie
**Directory**: `ex00/`
**Files**: `pie.*` (any extension allowed)
**Goal**: Create a pie chart showing event type distribution
**Concept**: Understanding what users do on the site (view, cart, purchase, remove_from_cart)

**Expected visualization**:
- Pie chart with percentages for each event type
- Reference example shows: view (~46.7%), cart (~27.9%), remove_from_cart (~19.2%), purchase (~6.2%)
- Must connect to Module 1 Data Warehouse

**Tools**: Any language/tool (Python with matplotlib/seaborn, R, Jupyter Notebook, Power BI, etc.)

### Exercise 01: Initial data exploration
**Directory**: `ex01/`
**Files**: `chart.*`
**Goal**: Create 3 time-series charts from Oct 2022 to Feb 2023
**Data filter**: Only "purchase" events from `event_type` column

**Expected visualizations**:
1. **Line chart**: Number of customers per day (shows daily purchase count trends)
2. **Bar chart**: Total sales by month in Altairian Dollars (monthly revenue aggregation)
3. **Area chart**: Average spend per customer in Altairian Dollars over time

**Concept**: Time-series analysis to identify trends, seasonality, and anomalies in purchase behavior

**Technical notes**:
- Filter: `WHERE event_type = 'purchase'`
- Time range: `2022-10-01` to `2023-02-28`
- X-axis: Date/time
- Y-axis: Count or dollar amounts

### Exercise 02: My beautiful mustache
**Directory**: `ex02/`
**Files**: `mustache.*`
**Goal**: Statistical analysis and box plots of purchase prices

**Expected outputs**:
1. **Descriptive statistics** printout showing:
   - count, mean, std, min, max
   - 25%, 50% (median), 75% quartiles
   - Reference values: mean=5.58, median=3.33, max=327.78, min=-79.37

2. **Box plot 1**: Distribution of individual item prices
   - Shows outliers, quartiles, median
   - Reveals price range and outliers

3. **Box plot 2**: Distribution of average basket price per user
   - Aggregates purchases by user, calculates average
   - Shows typical customer spending patterns

**Concept**: Descriptive statistics and box plots for understanding data distribution, outliers, and central tendency

**Technical notes**:
- Use purchase events only
- Group by user_id for basket analysis
- Box plots should clearly show median, quartiles, whiskers, outliers

### Exercise 03: Highest Building
**Directory**: `ex03/`
**Files**: `Building.*`
**Goal**: Create bar charts analyzing customer frequency and spending

**Expected visualizations**:
1. **Bar chart 1**: Number of customers by purchase frequency
   - X-axis: Frequency (number of purchases: 0-5, 5-10, 10-20, 20-30, 30+)
   - Y-axis: Number of customers
   - Shows most customers make few purchases

2. **Bar chart 2**: Number of customers by total spending
   - X-axis: Monetary value bins (0-50, 50-100, 100-150, 150-200, 200+)
   - Y-axis: Number of customers
   - Shows spending distribution

**Concept**: Frequency distribution and customer value segmentation (preparation for RFM analysis)

**Technical notes**:
- Aggregate purchases per user
- Create bins for frequency and monetary value
- Use bar charts (not histograms) with clear bin labels

### Exercise 04: Elbow
**Directory**: `ex04/`
**Files**: `elbow.*`
**Goal**: Use Elbow Method to determine optimal number of clusters

**Expected visualization**:
- Line chart showing inertia/within-cluster sum of squares (WCSS) vs number of clusters
- X-axis: Number of clusters (2-10)
- Y-axis: WCSS/Inertia
- "Elbow point" visible where curve bends (typically around 3-5 clusters)

**Concept**: Elbow method is a heuristic for finding optimal K in K-means clustering by plotting WCSS and finding the "elbow" where adding more clusters doesn't significantly reduce WCSS

**Technical notes**:
- Features for clustering: Recency, Frequency, Monetary value (RFM analysis)
- Calculate WCSS for k=2 to k=10
- Must be able to explain chosen number of clusters during evaluation

**Business context**: The boss wants to segment customers for targeted email campaigns

### Exercise 05: Clustering
**Directory**: `ex05/`
**Files**: `Clustering.*`
**Goal**: Implement K-means clustering to segment customers

**Required deliverables**:
1. **At least 4 customer groups** with business labels:
   - New customers (low frequency, recent)
   - Inactive customers (old recency, low frequency)
   - Loyalty status tiers: Gold, Silver, Platinum (high frequency/monetary)

2. **Minimum 2 visualizations** showing cluster results:
   - Scatter plot with cluster colors (2D projection of RFM)
   - Bar chart showing cluster sizes
   - Additional: scatter plots of different feature combinations

**Expected visualizations (from subject)**:
1. Horizontal bar chart: Customer count per segment
2. Scatter plot: Median Recency vs Median Frequency with cluster centroids
3. 2D scatter plot: Clusters colored by segment with centroids marked

**Concept**: Customer segmentation using clustering for targeted marketing (welcome offers, retention coupons, VIP status)

**Technical notes**:
- Use clustering algorithm (K-means recommended)
- Features: RFM (Recency, Frequency, Monetary)
  - **Recency**: Days/months since last purchase
  - **Frequency**: Number of purchases
  - **Monetary**: Total/average spending
- Scale/normalize features before clustering
- Assign business-meaningful labels to clusters
- Visualize cluster centroids

**Business context**: Enable targeted email campaigns:
- New customers → Welcome offers
- Inactive → Win-back coupons
- Loyal (Gold/Silver/Platinum) → Status rewards

## Common Development Commands

### Database Connection
All exercises require connecting to Module 1 database:

```python
# Python example (using psycopg2 or sqlalchemy)
import psycopg2
conn = psycopg2.connect(
    host="localhost",
    port=5432,
    database="ds_module1",
    user="dataeng",
    password="dataeng"
)

# SQLAlchemy example
from sqlalchemy import create_engine
engine = create_engine('postgresql://dataeng:dataeng@localhost:5432/ds_module1')
```

```r
# R example (using RPostgreSQL or DBI)
library(RPostgreSQL)
drv <- dbDriver("PostgreSQL")
con <- dbConnect(drv, dbname="ds_module1", host="localhost",
                 port=5432, user="dataeng", password="dataeng")
```

### Typical Data Query for Exercises

```sql
-- Exercise 00: Event distribution
SELECT event_type, COUNT(*) as count
FROM customers_clean
GROUP BY event_type;

-- Exercise 01: Purchase data over time
SELECT event_time, price, user_id
FROM customers_clean
WHERE event_type = 'purchase'
  AND event_time >= '2022-10-01'
  AND event_time < '2023-03-01';

-- Exercise 02: Purchase statistics
SELECT price
FROM customers_clean
WHERE event_type = 'purchase';

-- Exercise 03-05: RFM features
SELECT
    user_id,
    EXTRACT(EPOCH FROM (MAX(event_time) - MIN(event_time))) / 86400 as recency_days,
    COUNT(*) as frequency,
    SUM(price) as monetary
FROM customers_clean
WHERE event_type = 'purchase'
GROUP BY user_id;
```

### Common Python Libraries

```bash
# Install visualization libraries
pip install matplotlib seaborn plotly pandas numpy scikit-learn psycopg2-binary sqlalchemy

# For Jupyter notebooks
pip install jupyter notebook
```

### Docker Setup (if needed)

If Module 1 database isn't running:
```bash
# Navigate to Module 1
cd ../ds-module1/ex00

# Start PostgreSQL + pgAdmin
./start.sh

# Verify database is accessible
docker exec -it ds_module1_postgres psql -U dataeng -d ds_module1 -c "SELECT COUNT(*) FROM customers_clean;"
```

## Key Technical Considerations

### Data Preparation for Clustering (ex04-05)

**RFM Calculation**:
```python
import pandas as pd
from datetime import datetime

# Assuming df contains purchase events
reference_date = df['event_time'].max()

rfm = df.groupby('user_id').agg({
    'event_time': lambda x: (reference_date - x.max()).days,  # Recency
    'user_session': 'count',                                   # Frequency
    'price': 'sum'                                             # Monetary
}).rename(columns={
    'event_time': 'recency',
    'user_session': 'frequency',
    'price': 'monetary'
})
```

**Feature Scaling** (required for K-means):
```python
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
rfm_scaled = scaler.fit_transform(rfm)
```

**K-means Implementation**:
```python
from sklearn.cluster import KMeans

# Elbow method
inertias = []
K_range = range(2, 11)
for k in K_range:
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans.fit(rfm_scaled)
    inertias.append(kmeans.inertia_)

# Final clustering (choose k from elbow)
kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
rfm['cluster'] = kmeans.fit_predict(rfm_scaled)
```

### Visualization Best Practices

**Matplotlib/Seaborn patterns**:
```python
import matplotlib.pyplot as plt
import seaborn as sns

# Set style
sns.set_style("whitegrid")
plt.figure(figsize=(10, 6))

# Pie chart (ex00)
plt.pie(counts, labels=labels, autopct='%1.1f%%')
plt.title("Event Type Distribution")
plt.savefig('pie_chart.png')

# Time series (ex01)
plt.plot(dates, values)
plt.xlabel("Date")
plt.ylabel("Number of Customers")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('timeseries.png')

# Box plot (ex02)
plt.boxplot(prices)
plt.ylabel("Price")
plt.savefig('boxplot.png')

# Scatter with clusters (ex05)
scatter = plt.scatter(rfm['recency'], rfm['frequency'],
                      c=rfm['cluster'], cmap='viridis')
plt.xlabel("Recency (months)")
plt.ylabel("Frequency")
plt.colorbar(scatter)
plt.savefig('clusters.png')
```

### Cluster Labeling Strategy

After K-means, analyze cluster characteristics to assign labels:
```python
# Analyze cluster profiles
cluster_summary = rfm.groupby('cluster').agg({
    'recency': 'median',
    'frequency': 'median',
    'monetary': 'median'
}).round(2)

# Example labeling logic
def label_cluster(row):
    if row['recency'] < 1 and row['frequency'] < 5:
        return 'New customers'
    elif row['recency'] > 2:
        return 'Inactive'
    elif row['frequency'] > 15 and row['monetary'] > 100:
        return 'Platinum'
    elif row['frequency'] > 10:
        return 'Gold'
    else:
        return 'Silver'
```

## File Naming Conventions

Exercises accept any file extension (`.*`), allowing flexibility:
- Python: `pie.py`, `chart.py`, `mustache.py`, `Building.py`, `elbow.py`, `Clustering.py`
- Jupyter: `pie.ipynb`, `chart.ipynb`, etc.
- R: `pie.R`, `chart.R`, etc.
- Images: Include generated visualizations (`.png`, `.jpg`, `.pdf`)

Each exercise directory should contain:
1. Main script/notebook that generates visualizations
2. Generated visualization files
3. (Optional) README.md explaining approach

## Evaluation Notes

- Work is evaluated on the evaluator's computer
- Must be able to connect to Module 1 database
- All visualizations must be reproducible
- For ex04: Must explain choice of cluster number
- For ex05: Must explain cluster labels and business reasoning
- Scripts should be runnable without modification (except database credentials)

## Project Architecture

```
ds-module2/
├── ex00/                    # Pie chart - event distribution
│   ├── pie.*               # Script to generate pie chart
│   └── (generated charts)
│
├── ex01/                    # Time series - purchases over time
│   ├── chart.*             # Script for 3 charts
│   └── (generated charts)
│
├── ex02/                    # Box plots - price distributions
│   ├── mustache.*          # Statistical analysis + box plots
│   └── (generated charts)
│
├── ex03/                    # Bar charts - frequency/spending
│   ├── Building.*          # Customer segmentation prep
│   └── (generated charts)
│
├── ex04/                    # Elbow method - optimal clusters
│   ├── elbow.*             # Elbow curve generation
│   └── (generated charts)
│
├── ex05/                    # Clustering - customer segmentation
│   ├── Clustering.*        # K-means implementation
│   └── (generated charts)
│
├── CLAUDE.md               # This file
└── en.subject.pdf          # Project instructions
```

## Data Flow Summary

```
Module 1 Database (PostgreSQL)
    ↓
customer_items / customers_clean table
    ↓
Ex00: Pie chart (event_type distribution)
    ↓
Ex01: Time series (purchase trends Oct-Feb)
    ↓
Ex02: Box plots (price statistics)
    ↓
Ex03: Bar charts (frequency/monetary bins)
    ↓
Ex04: Elbow method (determine K)
    ↓
Ex05: K-means clustering (RFM segmentation)
    ↓
Business insights: Targeted marketing campaigns
```

## Common Pitfalls to Avoid

1. **Missing February data**: Subject emphasizes ALL graphs must include February 2023 data
2. **Wrong event types**: ex01-ex05 focus on "purchase" events, not all events
3. **Not scaling features**: K-means requires standardized features (different scales break distance metrics)
4. **Forgetting database connection**: All exercises require Module 1 database access
5. **Unclear cluster labels**: Clusters must have business-meaningful names (not just "Cluster 0, 1, 2...")
6. **Poor visualizations**: Charts must be readable with proper labels, titles, and legends

## Warning from Project Documentation

⚠️ **"Be careful with this piscine. Even if you manage to validate a module, you may be stuck later if you haven't cleaned up or stored your data properly."**

This applies to Module 2 as well:
- Visualizations must accurately reflect the data
- Customer segmentation must be based on sound statistical reasoning
- RFM calculations must be correct for downstream marketing use
- Poor clustering choices will lead to ineffective marketing campaigns
