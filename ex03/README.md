# Exercise 03: Highest Building

## Objective
Create bar charts analyzing customer frequency distribution and spending patterns.

## Description
This exercise prepares for customer segmentation (RFM analysis) by analyzing two key dimensions:
1. **Frequency**: How many purchases customers make
2. **Monetary**: How much customers spend

These metrics help identify:
- One-time buyers vs loyal customers
- Budget shoppers vs high-value customers
- Customer segments for targeted marketing

## Prerequisites
1. Module 1 database running with `customers_clean` table
2. Purchase event data aggregated by user_id
3. Docker and Docker Compose installed (optional)

## Expected Outputs

### 1. Bar Chart: Customers by Purchase Frequency
Shows how many customers fall into each frequency bin:
- **0-5 purchases**: New/casual customers
- **5-10 purchases**: Occasional buyers
- **10-20 purchases**: Regular customers
- **20-30 purchases**: Frequent shoppers
- **30+ purchases**: Power users/loyalists

Expected pattern: Most customers in low-frequency bins (typical e-commerce behavior)

### 2. Bar Chart: Customers by Total Spending
Shows how many customers fall into each spending bin:
- **< 0**: Customers with net refunds
- **0-50 AD**: Low spenders
- **50-100 AD**: Medium spenders
- **100-150 AD**: Good customers
- **150-200 AD**: High-value customers
- **200+ AD**: VIP customers

Expected pattern: Right-skewed distribution (few big spenders, many small spenders)

### 3. Combined Analysis (Bonus)
Four-panel visualization showing:
- Detailed frequency histogram
- Detailed spending histogram
- Scatter plot: Frequency vs Spending
- Top 10 customers table

## Setup

### Option 1: Using Docker Compose
```bash
# Start Jupyter notebook environment
docker-compose up -d

# Install Python dependencies
docker exec -it ds_module2_ex03_jupyter pip install -r /home/jovyan/work/requirements.txt

# Access Jupyter Lab at: http://localhost:8891
```

### Option 2: Local Python Environment
```bash
# Install dependencies
pip install -r requirements.txt

# Run the script
python Building.py
```

## Configuration

Edit database credentials in `Building.py`:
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
python Building.py
```

### Expected Output Files:
1. `barchart_frequency.png` - Customer distribution by purchase count
2. `barchart_spending.png` - Customer distribution by total spending
3. `barchart_combined_analysis.png` - Comprehensive 4-panel analysis (bonus)

### Console Output:
- Database connection status
- Customer statistics
- Frequency distribution table
- Spending distribution table
- Key insights

## Understanding the Charts

### Frequency Bar Chart
```
Number of Customers
     ^
     |     ██
     |     ██
     |     ██  ██
     |     ██  ██
     |     ██  ██  ██
     |     ██  ██  ██  ██  ██
     +-----|---|---|---|---|--->
          0-5 5-10 10-20 20-30 30+
              Number of Purchases
```

**Insight**: Most customers make few purchases (common pattern)
**Business value**: Identifies retention opportunity

### Spending Bar Chart
```
Number of Customers
     ^
     |  ██
     |  ██
     |  ██  ██
     |  ██  ██
     |  ██  ██  ██
     |  ██  ██  ██  ██  ██  ██
     +-----|---|---|---|---|---|--->
         <0 0-50 50-100 100-150 150-200 200+
              Total Spending (AD)
```

**Insight**: Typical customer lifetime value distribution
**Business value**: Identifies high-value customer segment

## Key Concepts

### Frequency Distribution
Groups customers by how often they purchase:
- Identifies engagement levels
- Reveals loyalty patterns
- Highlights retention opportunities

### Spending Distribution
Groups customers by total monetary value:
- Identifies revenue concentration
- Reveals customer value tiers
- Enables value-based segmentation

### Preparation for RFM Analysis
This exercise lays groundwork for Exercise 05:
- **R**ecency: When did they last purchase? (not analyzed here)
- **F**requency: How often do they purchase? ✓ (this exercise)
- **M**onetary: How much do they spend? ✓ (this exercise)

## Business Insights

### Customer Segmentation Implications

**Low Frequency, Low Spending**
- Majority of customers
- Target: Activation campaigns, first purchase incentives

**Low Frequency, High Spending**
- Occasional big spenders
- Target: Re-engagement campaigns

**High Frequency, Low Spending**
- Loyal bargain hunters
- Target: Upselling campaigns

**High Frequency, High Spending**
- VIP customers (small but valuable)
- Target: Loyalty rewards, exclusive offers

### Marketing Applications
1. **Email segmentation**: Different messages for different segments
2. **Discount strategy**: Appropriate offers per segment
3. **Retention focus**: Target at-risk customers
4. **VIP treatment**: Reward high-value customers

## Data Aggregation

The script aggregates purchase data by user:
```sql
SELECT
    user_id,
    COUNT(*) as purchase_count,
    SUM(price) as total_spent
FROM customers_clean
WHERE event_type = 'purchase'
GROUP BY user_id
```

This creates one row per customer with their:
- Total number of purchases
- Total amount spent

## Files
- `Building.py` - Main Python script (note: capital B per subject)
- `docker-compose.yml` - Docker environment (port 8891)
- `requirements.txt` - Python dependencies
- `barchart_frequency.png` - Frequency distribution
- `barchart_spending.png` - Spending distribution
- `barchart_combined_analysis.png` - Comprehensive analysis
- `README.md` - This file

## Troubleshooting

### No Data
```bash
# Verify customers with purchases exist
docker exec -it ds_module1_postgres psql -U dataeng -d ds_module1 -c \
  "SELECT COUNT(DISTINCT user_id) FROM customers_clean WHERE event_type = 'purchase';"
```

### Unexpected Distribution
- Check for data quality issues (duplicates, missing values)
- Verify February 2023 data is included
- Look for outliers or anomalies

### Negative Spending Values
- Valid: Represents customers with net refunds
- Keep them in analysis (real business scenario)
- Shown in "< 0" bin

## Statistical Notes

### Bin Selection
- Frequency bins: 0-5, 5-10, 10-20, 20-30, 30+
  - Based on typical e-commerce behavior
  - Captures different engagement levels

- Spending bins: <0, 0-50, 50-100, 100-150, 150-200, 200+
  - Based on customer value tiers
  - Enables monetary segmentation

### Distribution Shape
- **Right-skewed**: Few high-value customers, many low-value
  - Expected in e-commerce
  - Pareto principle (80/20 rule) often applies

## Concepts Learned
- Frequency distribution analysis
- Customer value segmentation
- Data binning and grouping
- Bar chart visualization
- User-level aggregation
- RFM framework introduction
- Business insight extraction from distributions
- Customer behavior patterns
