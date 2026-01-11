#!/usr/bin/env python3
"""
Exercise 03: Highest Building
Bar charts analyzing customer frequency and spending patterns:
1. Bar chart: Number of customers by purchase frequency
2. Bar chart: Number of customers by total spending
"""

import psycopg2
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Database configuration
DB_CONFIG = {
    'host': 'localhost',
    'port': 5432,
    'database': 'piscineds',
    'user': 'lnascime',
    'password': '1234'
}

def connect_to_database():
    """Establish connection to the PostgreSQL database."""
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        print("✓ Successfully connected to database")
        return conn
    except psycopg2.Error as e:
        print(f"✗ Error connecting to database: {e}")
        return None

def fetch_customer_data(conn):
    """Fetch customer purchase data aggregated by user."""
    query = """
    SELECT
        user_id,
        COUNT(*) as purchase_count,
        SUM(price) as total_spent
    FROM customers_clean
    WHERE event_type = 'purchase'
    GROUP BY user_id
    ORDER BY purchase_count DESC;
    """

    try:
        df = pd.read_sql_query(query, conn)
        print(f"\n✓ Fetched data for {len(df):,} unique customers")
        print(f"  Total purchases: {df['purchase_count'].sum():,}")
        print(f"  Total revenue: {df['total_spent'].sum():,.2f} Altairian Dollars")
        print(f"  Avg purchases per customer: {df['purchase_count'].mean():.2f}")
        print(f"  Avg spending per customer: {df['total_spent'].mean():.2f} Altairian Dollars")
        return df
    except Exception as e:
        print(f"✗ Error fetching data: {e}")
        return None

def create_frequency_bins(df):
    """Create bins for purchase frequency."""
    # Define frequency bins
    bins = [0, 5, 10, 20, 30, float('inf')]
    labels = ['0-5', '5-10', '10-20', '20-30', '30+']

    df['frequency_bin'] = pd.cut(df['purchase_count'],
                                  bins=bins,
                                  labels=labels,
                                  right=False)

    frequency_distribution = df['frequency_bin'].value_counts().sort_index()

    print("\n" + "=" * 60)
    print("FREQUENCY DISTRIBUTION")
    print("=" * 60)
    print("\nNumber of customers by purchase frequency:")
    for bin_label, count in frequency_distribution.items():
        percentage = (count / len(df)) * 100
        print(f"  {bin_label:>8} purchases: {count:>8,} customers ({percentage:>5.2f}%)")
    print("=" * 60)

    return frequency_distribution

def create_spending_bins(df):
    """Create bins for total spending."""
    # Define spending bins
    bins = [float('-inf'), 0, 50, 100, 150, 200, float('inf')]
    labels = ['< 0', '0-50', '50-100', '100-150', '150-200', '200+']

    df['spending_bin'] = pd.cut(df['total_spent'],
                                bins=bins,
                                labels=labels,
                                right=False)

    spending_distribution = df['spending_bin'].value_counts().sort_index()

    print("\n" + "=" * 60)
    print("SPENDING DISTRIBUTION")
    print("=" * 60)
    print("\nNumber of customers by total spending (Altairian Dollars):")
    for bin_label, count in spending_distribution.items():
        percentage = (count / len(df)) * 100
        print(f"  {bin_label:>10}: {count:>8,} customers ({percentage:>5.2f}%)")
    print("=" * 60)

    return spending_distribution

def create_frequency_bar_chart(frequency_dist, output_file='barchart_frequency.png'):
    """Create bar chart showing number of customers by purchase frequency."""
    print("\n[1/2] Creating bar chart: Customer frequency distribution...")

    fig, ax = plt.subplots(figsize=(12, 7))

    # Create bar chart
    x_pos = np.arange(len(frequency_dist))
    colors = ['#3498db', '#2ecc71', '#f39c12', '#e74c3c', '#9b59b6']
    bars = ax.bar(x_pos, frequency_dist.values, color=colors, alpha=0.8,
                  edgecolor='black', linewidth=1.5)

    # Add value labels on bars
    for i, (bar, value) in enumerate(zip(bars, frequency_dist.values)):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
               f'{value:,}',
               ha='center', va='bottom', fontsize=11, fontweight='bold')

    # Labels and title
    ax.set_xlabel('Number of Purchases', fontsize=13, fontweight='bold')
    ax.set_ylabel('Number of Customers', fontsize=13, fontweight='bold')
    ax.set_title('Customer Distribution by Purchase Frequency\n(How many times customers made purchases)',
                fontsize=14, fontweight='bold', pad=20)

    ax.set_xticks(x_pos)
    ax.set_xticklabels(frequency_dist.index, fontsize=11)
    ax.grid(axis='y', alpha=0.3, linestyle='--')

    # Add total count annotation
    total = frequency_dist.sum()
    ax.text(0.98, 0.98, f'Total Customers: {total:,}',
           transform=ax.transAxes,
           fontsize=10,
           verticalalignment='top',
           horizontalalignment='right',
           bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

    plt.tight_layout()
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    plt.close()

    print(f"  ✓ Saved: {output_file}")

def create_spending_bar_chart(spending_dist, output_file='barchart_spending.png'):
    """Create bar chart showing number of customers by total spending."""
    print("\n[2/2] Creating bar chart: Customer spending distribution...")

    fig, ax = plt.subplots(figsize=(14, 7))

    # Create bar chart
    x_pos = np.arange(len(spending_dist))
    colors = ['#c0392b', '#16a085', '#27ae60', '#2980b9', '#8e44ad', '#d35400']
    bars = ax.bar(x_pos, spending_dist.values, color=colors[:len(spending_dist)],
                  alpha=0.8, edgecolor='black', linewidth=1.5)

    # Add value labels on bars
    for i, (bar, value) in enumerate(zip(bars, spending_dist.values)):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
               f'{value:,}',
               ha='center', va='bottom', fontsize=11, fontweight='bold')

    # Labels and title
    ax.set_xlabel('Total Spending (Altairian Dollars)', fontsize=13, fontweight='bold')
    ax.set_ylabel('Number of Customers', fontsize=13, fontweight='bold')
    ax.set_title('Customer Distribution by Total Spending\n(Customer value segmentation)',
                fontsize=14, fontweight='bold', pad=20)

    ax.set_xticks(x_pos)
    ax.set_xticklabels(spending_dist.index, fontsize=11)
    ax.grid(axis='y', alpha=0.3, linestyle='--')

    # Add total count annotation
    total = spending_dist.sum()
    ax.text(0.98, 0.98, f'Total Customers: {total:,}',
           transform=ax.transAxes,
           fontsize=10,
           verticalalignment='top',
           horizontalalignment='right',
           bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

    plt.tight_layout()
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    plt.close()

    print(f"  ✓ Saved: {output_file}")

def create_combined_analysis(df, output_file='barchart_combined_analysis.png'):
    """Create a combined visualization with additional insights."""
    print("\n[Bonus] Creating combined analysis chart...")

    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))

    # 1. Purchase frequency histogram
    ax1.hist(df['purchase_count'], bins=50, color='#3498db', alpha=0.7, edgecolor='black')
    ax1.set_xlabel('Number of Purchases', fontsize=11)
    ax1.set_ylabel('Number of Customers', fontsize=11)
    ax1.set_title('Purchase Frequency Distribution (Detailed)', fontsize=12, fontweight='bold')
    ax1.grid(axis='y', alpha=0.3, linestyle='--')
    ax1.axvline(df['purchase_count'].median(), color='red', linestyle='--',
                linewidth=2, label=f"Median: {df['purchase_count'].median():.1f}")
    ax1.legend()

    # 2. Spending histogram
    ax2.hist(df['total_spent'], bins=50, color='#2ecc71', alpha=0.7, edgecolor='black')
    ax2.set_xlabel('Total Spending (Altairian Dollars)', fontsize=11)
    ax2.set_ylabel('Number of Customers', fontsize=11)
    ax2.set_title('Spending Distribution (Detailed)', fontsize=12, fontweight='bold')
    ax2.grid(axis='y', alpha=0.3, linestyle='--')
    ax2.axvline(df['total_spent'].median(), color='red', linestyle='--',
                linewidth=2, label=f"Median: {df['total_spent'].median():.2f}")
    ax2.legend()

    # 3. Scatter plot: Frequency vs Spending
    scatter = ax3.scatter(df['purchase_count'], df['total_spent'],
                         alpha=0.5, c=df['total_spent'], cmap='viridis', s=30)
    ax3.set_xlabel('Number of Purchases', fontsize=11)
    ax3.set_ylabel('Total Spending (Altairian Dollars)', fontsize=11)
    ax3.set_title('Purchase Frequency vs Total Spending', fontsize=12, fontweight='bold')
    ax3.grid(True, alpha=0.3, linestyle='--')
    plt.colorbar(scatter, ax=ax3, label='Spending')

    # 4. Top customers table visualization
    top_customers = df.nlargest(10, 'total_spent')[['purchase_count', 'total_spent']].head(10)
    ax4.axis('tight')
    ax4.axis('off')

    table_data = []
    table_data.append(['Rank', 'Purchases', 'Total Spent'])
    for idx, (i, row) in enumerate(top_customers.iterrows(), 1):
        table_data.append([f'#{idx}',
                          f"{int(row['purchase_count'])}",
                          f"{row['total_spent']:.2f}"])

    table = ax4.table(cellText=table_data, cellLoc='center', loc='center',
                     colWidths=[0.2, 0.3, 0.5])
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1, 2)

    # Style header row
    for i in range(3):
        table[(0, i)].set_facecolor('#3498db')
        table[(0, i)].set_text_props(weight='bold', color='white')

    # Alternate row colors
    for i in range(1, len(table_data)):
        for j in range(3):
            if i % 2 == 0:
                table[(i, j)].set_facecolor('#ecf0f1')

    ax4.set_title('Top 10 Customers by Spending', fontsize=12, fontweight='bold', pad=20)

    fig.suptitle('Comprehensive Customer Analysis\n(Frequency & Monetary Value)',
                fontsize=15, fontweight='bold', y=0.995)

    plt.tight_layout()
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    plt.close()

    print(f"  ✓ Saved: {output_file}")

def main():
    """Main execution function."""
    print("=" * 70)
    print("Exercise 03: Highest Building")
    print("Customer Frequency and Spending Analysis")
    print("=" * 70)

    # Connect to database
    conn = connect_to_database()
    if not conn:
        print("\n✗ Failed to connect to database. Please check:")
        print("  1. Module 1 database is running")
        print("  2. Database credentials are correct")
        print("  3. customers_clean table exists")
        return

    try:
        # Fetch data
        df = fetch_customer_data(conn)
        if df is None or df.empty:
            print("\n✗ No customer data found.")
            return

        # Create bins and analyze distributions
        frequency_dist = create_frequency_bins(df)
        spending_dist = create_spending_bins(df)

        # Create visualizations
        create_frequency_bar_chart(frequency_dist)
        create_spending_bar_chart(spending_dist)
        create_combined_analysis(df)

        print("\n" + "=" * 70)
        print("✓ Exercise 03 completed successfully!")
        print("=" * 70)
        print("\nGenerated files:")
        print("  1. barchart_frequency.png")
        print("  2. barchart_spending.png")
        print("  3. barchart_combined_analysis.png (bonus)")

        # Key insights
        print("\n" + "=" * 70)
        print("KEY INSIGHTS")
        print("=" * 70)
        print(f"\nCustomer Behavior:")
        print(f"  - Most customers make {frequency_dist.index[0]} purchases")
        print(f"  - {(df['purchase_count'] <= 5).sum():,} customers ({(df['purchase_count'] <= 5).sum()/len(df)*100:.1f}%) are low-frequency buyers")
        print(f"  - {(df['purchase_count'] > 20).sum():,} customers ({(df['purchase_count'] > 20).sum()/len(df)*100:.1f}%) are high-frequency buyers")
        print(f"\nSpending Patterns:")
        print(f"  - Most customers spend in the {spending_dist.idxmax()} Altairian Dollar range")
        print(f"  - {(df['total_spent'] > 200).sum():,} high-value customers (>200 AD)")
        print(f"  - {(df['total_spent'] < 0).sum():,} customers with net refunds (negative balance)")

    finally:
        conn.close()
        print("\n✓ Database connection closed")

if __name__ == "__main__":
    main()
