# Exercise 04: Elbow Method

## Objective
Use the Elbow Method to determine the optimal number of clusters (K) for customer segmentation.

## Description
The Elbow Method is a heuristic used in K-means clustering to find the optimal number of clusters. It plots the Within-Cluster Sum of Squares (WCSS) against the number of clusters and looks for the "elbow" point where the rate of decrease sharply changes.

This exercise prepares for Exercise 05 (actual clustering) by determining how many customer segments to create.

## Prerequisites
1. Module 1 database running with `customers_clean` table
2. Purchase event data for RFM calculation
3. scikit-learn installed for K-means
4. Docker and Docker Compose installed (optional)

## Key Concepts

### RFM Analysis
Customer segmentation framework using three dimensions:
- **Recency (R)**: Days since last purchase
  - Lower = more recent = better
  - Recent customers are more likely to purchase again

- **Frequency (F)**: Number of purchases
  - Higher = more loyal
  - Frequent buyers are more engaged

- **Monetary (M)**: Total spending
  - Higher = more valuable
  - High spenders contribute more revenue

### K-means Clustering
Unsupervised machine learning algorithm that:
1. Groups similar customers together
2. Minimizes within-cluster variance
3. Requires specifying K (number of clusters)

### WCSS (Within-Cluster Sum of Squares)
Measures cluster compactness:
```
WCSS = Σ(distance from point to cluster centroid)²
```
- Lower WCSS = tighter, more cohesive clusters
- Also called "inertia" in scikit-learn

### The Elbow Method
Visual technique to find optimal K:
1. Calculate WCSS for K = 2, 3, 4, ..., 10
2. Plot WCSS vs K
3. Look for "elbow" where curve bends
4. Elbow = point of diminishing returns

```
WCSS
  ^
  |  \
  |   \
  |    \_____ <-- Elbow (optimal K)
  |        \____
  +--------------> K
```

## Setup

### Option 1: Using Docker Compose
```bash
# Start Jupyter notebook environment
docker-compose up -d

# Install Python dependencies
docker exec -it ds_module2_ex04_jupyter pip install -r /home/jovyan/work/requirements.txt

# Access Jupyter Lab at: http://localhost:8892
```

### Option 2: Local Python Environment
```bash
# Install dependencies
pip install -r requirements.txt

# Run the script
python elbow.py
```

## Configuration

Edit database credentials in `elbow.py`:
```python
DB_CONFIG = {
    'host': 'localhost',
    'port': 5432,
    'database': 'piscineds',
    'user': 'lnascime',
    'password': '1234'
}
```

## Usage

```bash
python elbow.py
```

### Expected Output Files:
1. `elbow_plot.png` - Main elbow curve with suggested K
2. `elbow_analysis.png` - Comprehensive analysis with RFM distributions (bonus)

### Console Output:
- Database connection status
- RFM calculation statistics
- Feature scaling information
- WCSS values for each K
- Suggested optimal K
- Reduction percentages

## Understanding the Output

### Elbow Plot Features
- **Blue line with markers**: WCSS values for each K
- **Red dot**: Suggested elbow point (optimal K)
- **Red dashed line**: Highlights the suggested K
- **Annotations**: WCSS values labeled on each point
- **Explanation box**: Quick reference guide

### Typical Results
For e-commerce customer segmentation:
- **K=2**: Too simple (just "good" vs "bad" customers)
- **K=3-5**: Usually optimal (New, Regular, VIP, etc.)
- **K>6**: Often too complex (overfitting, hard to interpret)

Expected elbow point: K = 3, 4, or 5

### WCSS Reduction Analysis
```
K=2 → K=3: -5000.00 (45.00% reduction)  <- Large drop
K=3 → K=4: -2000.00 (30.00% reduction)  <- Moderate drop
K=4 → K=5: -800.00 (15.00% reduction)   <- Smaller drop (elbow)
K=5 → K=6: -300.00 (6.00% reduction)    <- Diminishing returns
```

Look for where percentage reduction drops significantly.

## Feature Scaling

### Why Scaling is Critical
K-means uses Euclidean distance:
```
distance = √[(r₁-r₂)² + (f₁-f₂)² + (m₁-m₂)²]
```

Without scaling:
- Recency: 0-120 days
- Frequency: 1-50 purchases
- Monetary: 0-5000 Altairian Dollars

Monetary values would dominate the distance calculation!

### StandardScaler
Transforms features to mean=0, std=1:
```python
scaled_value = (value - mean) / std
```

After scaling, all features contribute equally.

## Interpreting the Elbow

### Clear Elbow
```
WCSS
  ^
  |\
  | \
  |  \___
  |      \___
  +----------> K
     ↑
    Elbow at K=4
```
Easy to identify optimal K.

### Gradual Curve
```
WCSS
  ^
  |\
  | \
  |  \
  |   \
  |    \
  +----------> K
```
Less clear - use business judgment.

### Multiple Elbows
```
WCSS
  ^
  |\
  | \_
  |   \
  |    \_
  +----------> K
    ↑   ↑
   K=3 K=5
```
Consider both options based on requirements.

## Business Context

The boss wants to segment customers for targeted email campaigns:
- **New customers**: Welcome offers
- **Inactive customers**: Win-back coupons
- **Loyal customers (tiers)**: Status rewards (Gold, Silver, Platinum)

Typical segmentation needs **4-5 groups**.

## Algorithm Parameters

### K-means Settings
```python
KMeans(
    n_clusters=k,        # Number of clusters to test
    random_state=42,     # For reproducibility
    n_init=10,           # Number of initializations
    max_iter=300         # Maximum iterations
)
```

- `random_state=42`: Ensures reproducible results
- `n_init=10`: Runs algorithm 10 times with different initializations
- `max_iter=300`: Allows convergence for complex data

## Files
- `elbow.py` - Main Python script
- `docker-compose.yml` - Docker environment (port 8892)
- `requirements.txt` - Python dependencies (includes scikit-learn)
- `elbow_plot.png` - Main elbow curve visualization
- `elbow_analysis.png` - Comprehensive analysis with distributions
- `README.md` - This file

## Troubleshooting

### No Clear Elbow
- Try different K ranges (e.g., 2-8 instead of 2-10)
- Examine RFM distributions (may need data cleaning)
- Consider alternative metrics (Silhouette score, Davies-Bouldin index)

### WCSS Values Too Large/Small
- This is normal - absolute values don't matter
- Focus on the curve shape and rate of change
- Scaling doesn't affect curve shape

### Suggested K Seems Wrong
- Elbow method is a heuristic, not a rule
- Visual inspection is key
- Business requirements may override
- Can test multiple K values in Exercise 05

## Evaluation Notes

During evaluation, you must be able to:
1. Explain what the elbow method is
2. Interpret the elbow curve
3. Justify your choice of K
4. Explain why you chose that specific number of clusters

Example explanation:
> "I chose K=4 because the elbow curve shows diminishing returns after 4 clusters.
> The WCSS reduction from K=4 to K=5 is only 12%, compared to 35% from K=3 to K=4.
> Additionally, 4 segments align with our business needs: New, Inactive, Loyal, and VIP customers."

## Next Steps

After determining optimal K:
1. Proceed to Exercise 05
2. Use the suggested K for customer segmentation
3. Assign business-meaningful labels to clusters
4. Create targeted marketing strategies

## Concepts Learned
- Elbow Method for optimal K selection
- RFM (Recency, Frequency, Monetary) analysis
- K-means clustering fundamentals
- Within-Cluster Sum of Squares (WCSS/inertia)
- Feature scaling and standardization
- Euclidean distance in clustering
- Diminishing returns concept
- Balancing model complexity vs performance
- Data-driven decision making for business segmentation
