# Exercise 05: Clustering

## Objective
Implement K-means clustering to segment customers into at least 4 groups with business-meaningful labels for targeted marketing campaigns.

## Description
This is the final exercise that brings together everything learned in the module. It performs customer segmentation using K-means clustering on RFM features and assigns actionable business labels to enable targeted email marketing campaigns.

### Business Context
The boss wants to segment customers to run targeted email campaigns:
- **New customers** → Welcome offers and onboarding
- **Inactive customers** → Win-back coupons and re-engagement
- **Loyal customers (tiers)** → Status rewards (Gold, Silver, Platinum)

## Prerequisites
1. Module 1 database running with `customers_clean` table
2. Completed Exercise 04 to determine optimal K
3. scikit-learn for K-means clustering
4. Understanding of RFM analysis
5. Docker and Docker Compose installed (optional)

## Required Deliverables

### Minimum Requirements (from subject):
1. **At least 4 customer groups** with business labels
2. **Minimum 2 visualizations** showing cluster results

### This Implementation Provides:
1. **4+ customer segments** with labels:
   - New Customers
   - Inactive Customers
   - Bronze/Silver/Gold/Platinum Customers (based on data)

2. **4 visualizations**:
   - Bar chart: Customer count per segment
   - 2D scatter: Recency vs Frequency with clusters
   - 3D scatter: Full RFM space visualization
   - Comprehensive dashboard: Multi-panel analysis

3. **Bonus outputs**:
   - Customer segment assignments CSV
   - Marketing recommendations per segment
   - Revenue contribution analysis

## Setup

### Option 1: Using Docker Compose
```bash
# Start Jupyter notebook environment
docker-compose up -d

# Install Python dependencies
docker exec -it ds_module2_ex05_jupyter pip install -r /home/jovyan/work/requirements.txt

# Access Jupyter Lab at: http://localhost:8893
```

### Option 2: Local Python Environment
```bash
# Install dependencies
pip install -r requirements.txt

# Run the script
python Clustering.py
```

## Configuration

### Database Credentials
Edit in `Clustering.py`:
```python
DB_CONFIG = {
    'host': 'localhost',
    'port': 5432,
    'database': 'piscineds',
    'user': 'lnascime',
    'password': '1234'
}
```

### Number of Clusters
Update based on Exercise 04 results:
```python
N_CLUSTERS = 4  # Change to optimal K from Exercise 04
```

## Usage

```bash
python Clustering.py
```

### Expected Output Files:
1. `cluster_size.png` - Bar chart of customer counts per segment
2. `scatter_recency_frequency.png` - 2D scatter plot with clusters
3. `scatter_3d_rfm.png` - 3D visualization of RFM space
4. `clustering_dashboard.png` - Comprehensive 7-panel dashboard
5. `customer_segments.csv` - Customer segment assignments (bonus)

### Console Output:
- Database connection status
- RFM calculation statistics
- Clustering results and WCSS
- Cluster statistics and profiles
- Segment distribution and revenue analysis
- Targeted marketing recommendations

## Understanding the Segments

### Segment Labeling Logic

The script automatically labels clusters based on RFM characteristics:

**New Customers**
- Low recency (<30 days) + Low frequency (≤5 purchases)
- Recently acquired, need onboarding
- Strategy: Welcome campaigns, first purchase incentives

**Inactive Customers**
- High recency (>60 days)
- Haven't purchased recently, need re-engagement
- Strategy: Win-back coupons, "we miss you" emails

**Bronze Customers**
- Low frequency and spending
- Casual shoppers, need activation
- Strategy: Small incentives, product recommendations

**Silver Customers**
- Moderate frequency (5-10 purchases)
- Regular customers with growth potential
- Strategy: Upselling, loyalty program

**Gold Customers**
- High frequency (10-20) + Good spending (>50 AD)
- Loyal and valuable customers
- Strategy: VIP treatment, early access to sales

**Platinum Customers**
- Very high frequency (>20) + High spending (>100 AD)
- Top-tier VIP customers
- Strategy: Exclusive perks, personal account manager

## RFM Framework

### Recency (R)
- **Definition**: Days since last purchase
- **Lower is better**: Recent customers more likely to buy again
- **Calculation**: `(reference_date - max_purchase_date).days`

### Frequency (F)
- **Definition**: Number of purchases
- **Higher is better**: More purchases = more engaged
- **Calculation**: `COUNT(*) per user_id`

### Monetary (M)
- **Definition**: Total spending in Altairian Dollars
- **Higher is better**: More spending = more valuable
- **Calculation**: `SUM(price) per user_id`

## Clustering Process

### 1. Feature Preparation
```python
# Extract RFM features per customer
rfm = df.groupby('user_id').agg({
    'event_time': lambda x: (ref_date - x.max()).days,  # Recency
    'user_id': 'count',                                  # Frequency
    'price': 'sum'                                       # Monetary
})
```

### 2. Feature Scaling
```python
# Standardize features (critical for K-means)
scaler = StandardScaler()
features_scaled = scaler.fit_transform(rfm[['recency', 'frequency', 'monetary']])
```

### 3. K-means Clustering
```python
# Perform clustering
kmeans = KMeans(n_clusters=4, random_state=42, n_init=10, max_iter=300)
rfm['cluster'] = kmeans.fit_predict(features_scaled)
```

### 4. Label Assignment
```python
# Assign business-meaningful labels based on cluster profiles
# Decision tree considers median R, F, M values
```

## Visualizations Explained

### 1. Bar Chart: Customer Count
- Horizontal bars showing segment sizes
- Percentages indicate distribution
- Helps understand segment prevalence

### 2. Scatter Plot: Recency vs Frequency
- 2D projection of RFM space
- Color-coded by segment
- Red X marks show segment medians (centroids)
- Reveals cluster separation

### 3. 3D Scatter: RFM Space
- Full 3-dimensional view
- All RFM features visible
- Interactive rotation (if using Jupyter)
- Red X marks show centroids in 3D

### 4. Comprehensive Dashboard
7-panel analysis:
- Pie chart: Segment distribution
- Box plots: R, F, M distributions per segment
- Scatter plots: Feature relationships
- Bar chart: Revenue contribution per segment

## Marketing Campaign Examples

### Email Campaign Structure

**New Customers Campaign**
```
Subject: Welcome to [Store]! Here's 15% off your next purchase
Content: Product tutorials, trending items, app download
CTA: Shop Now with Welcome Discount
```

**Inactive Customers Campaign**
```
Subject: We miss you! Come back for 20% off
Content: New products since last visit, personalized picks
CTA: Claim Your Exclusive Comeback Offer
```

**Gold/Platinum Customers Campaign**
```
Subject: Exclusive VIP Early Access - New Collection
Content: VIP perks, priority support, loyalty rewards
CTA: Shop VIP Collection Now
```

## Key Metrics

### Segment Performance Metrics
The script calculates:
- Customer count and percentage per segment
- Revenue contribution per segment
- Median RFM values per segment

### Example Output:
```
Platinum Customers:
  Customers: 500 (5.0%)
  Revenue: 150,000 AD (35.0%)

Gold Customers:
  Customers: 1,200 (12.0%)
  Revenue: 120,000 AD (28.0%)
```

This reveals that 17% of customers generate 63% of revenue (Pareto principle).

## Files
- `Clustering.py` - Main Python script (capital C per subject)
- `docker-compose.yml` - Docker environment (port 8893)
- `requirements.txt` - Python dependencies
- `cluster_size.png` - Bar chart visualization
- `scatter_recency_frequency.png` - 2D scatter plot
- `scatter_3d_rfm.png` - 3D visualization
- `clustering_dashboard.png` - Comprehensive dashboard
- `customer_segments.csv` - Segment assignments (generated)
- `README.md` - This file

## Evaluation Preparation

You must be able to explain:

### 1. Why you chose this number of clusters
Example: "I chose K=4 based on the elbow method from Exercise 04, which showed diminishing returns after 4 clusters. Additionally, 4 segments align with our business needs for targeted campaigns."

### 2. What each cluster represents
Example: "Cluster 0 is 'New Customers' - they have low recency (median 15 days) and low frequency (median 2 purchases). These are recent acquisitions who need onboarding campaigns."

### 3. Marketing strategy for each segment
Example: "For Inactive Customers, we'll send re-engagement emails with 20% win-back coupons to encourage return visits."

### 4. How clustering helps the business
Example: "Instead of sending generic emails to everyone, we can now send targeted campaigns. New customers get welcome offers, VIPs get exclusive access, and inactive customers get win-back coupons - increasing conversion rates and ROI."

## Troubleshooting

### Clusters Don't Make Business Sense
- Review RFM distributions (use Exercise 02 box plots)
- Try different K values (3, 4, 5)
- Check for data quality issues (outliers, missing values)
- Adjust labeling logic in `assign_cluster_labels()`

### Unbalanced Segments
- One segment has 90% of customers
- This is often normal (most customers are casual)
- Focus on identifying valuable small segments (Gold, Platinum)

### Overlapping Clusters
- Increase K for more granular segments
- Check feature scaling was applied
- Consider alternative clustering algorithms (DBSCAN, Hierarchical)

## Advanced Customization

### Adjusting Segment Thresholds
Edit the labeling logic in `assign_cluster_labels()`:
```python
if recency < 30 and frequency <= 5:  # Adjust thresholds
    label = 'New Customers'
elif frequency > 20 and monetary > 100:  # Adjust thresholds
    label = 'Platinum Customers'
```

### Adding More Segments
Increase `N_CLUSTERS`:
```python
N_CLUSTERS = 5  # Or 6, based on needs
```

### Alternative Labeling Schemes
You can use different naming conventions:
- Tier-based: Bronze, Silver, Gold, Platinum
- Lifecycle: New, Growing, Mature, Declining
- Value-based: Low, Medium, High, VIP
- Custom: Champions, Loyal, Promising, At-Risk, Lost

## Business Impact

### Expected Results
- **Increased conversion**: Targeted campaigns perform 2-3x better
- **Higher ROI**: Reduced waste on irrelevant offers
- **Better retention**: Proactive win-back of inactive customers
- **Customer satisfaction**: Relevant communications

### ROI Calculation Example
```
Generic campaign: 1% conversion
Targeted campaign: 3% conversion
Improvement: 200%

If each conversion = $50 profit
10,000 emails × 3% × $50 = $15,000
vs
10,000 emails × 1% × $50 = $5,000
Gain: $10,000 per campaign
```

## Concepts Learned
- K-means clustering implementation
- RFM (Recency, Frequency, Monetary) analysis
- Customer segmentation strategies
- Feature scaling and standardization
- Cluster interpretation and labeling
- Business value extraction from ML models
- Targeted marketing campaign design
- Data-driven decision making
- Visualization of multidimensional data
- Translating technical results to business strategy

## Next Steps (Beyond Module 2)

1. **Automate**: Schedule monthly re-segmentation
2. **Refine**: Track campaign performance and adjust labels
3. **Expand**: Add more features (product categories, device type)
4. **Predict**: Build models to predict segment transitions
5. **Personalize**: Create individual customer profiles
6. **A/B Test**: Compare targeted vs generic campaigns
7. **Scale**: Apply to larger datasets with distributed computing
