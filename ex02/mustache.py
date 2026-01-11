#!/usr/bin/env python3
"""
Exercise 02: My beautiful mustache
Statistical analysis and box plots of purchase prices:
1. Descriptive statistics of all purchase prices
2. Box plot of individual item prices
3. Box plot of average basket price per user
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

def fetch_purchase_prices(conn):
    """Fetch all purchase prices from the database."""
    query = """
    SELECT
        price,
        user_id,
        event_time
    FROM customers_clean
    WHERE event_type = 'purchase';
    """

    try:
        df = pd.read_sql_query(query, conn)
        print(f"\n✓ Fetched {len(df):,} purchase records")
        return df
    except Exception as e:
        print(f"✗ Error fetching data: {e}")
        return None

def print_descriptive_statistics(df):
    """Print comprehensive descriptive statistics for purchase prices."""
    print("\n" + "=" * 70)
    print("DESCRIPTIVE STATISTICS - Purchase Prices (Altairian Dollars)")
    print("=" * 70)

    stats = df['price'].describe()
    print(f"\nCount:        {stats['count']:>15,.0f}")
    print(f"Mean:         {stats['mean']:>15,.2f}")
    print(f"Std:          {stats['std']:>15,.2f}")
    print(f"Min:          {stats['min']:>15,.2f}")
    print(f"25% (Q1):     {stats['25%']:>15,.2f}")
    print(f"50% (Median): {stats['50%']:>15,.2f}")
    print(f"75% (Q3):     {stats['75%']:>15,.2f}")
    print(f"Max:          {stats['max']:>15,.2f}")

    # Additional statistics
    print(f"\nAdditional Statistics:")
    print(f"Range:        {stats['max'] - stats['min']:>15,.2f}")
    print(f"IQR:          {stats['75%'] - stats['25%']:>15,.2f}")
    print(f"Variance:     {df['price'].var():>15,.2f}")

    # Outlier detection using IQR method
    Q1 = stats['25%']
    Q3 = stats['75%']
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    outliers = df[(df['price'] < lower_bound) | (df['price'] > upper_bound)]

    print(f"\nOutlier Analysis (IQR method):")
    print(f"Lower bound:  {lower_bound:>15,.2f}")
    print(f"Upper bound:  {upper_bound:>15,.2f}")
    print(f"Outliers:     {len(outliers):>15,} ({len(outliers)/len(df)*100:.2f}%)")

    print("=" * 70)

    return stats

def create_boxplot_individual_prices(df, output_file='boxplot_individual_prices.png'):
    """Create box plot showing distribution of individual item prices."""
    print("\n[1/2] Creating box plot: Individual item prices...")

    fig, ax = plt.subplots(figsize=(12, 8))

    # Create box plot
    box = ax.boxplot([df['price']],
                      vert=True,
                      patch_artist=True,
                      widths=0.5,
                      showfliers=True,
                      flierprops=dict(marker='o', markerfacecolor='red',
                                    markersize=4, alpha=0.3,
                                    markeredgecolor='darkred'))

    # Color the box
    box['boxes'][0].set_facecolor('#3498db')
    box['boxes'][0].set_alpha(0.7)
    box['medians'][0].set_color('darkred')
    box['medians'][0].set_linewidth(2.5)

    # Add statistical annotations
    stats = df['price'].describe()
    ax.text(1.35, stats['50%'], f"Median: {stats['50%']:.2f}",
            fontsize=10, fontweight='bold', color='darkred',
            verticalalignment='center')
    ax.text(1.35, stats['25%'], f"Q1: {stats['25%']:.2f}",
            fontsize=9, verticalalignment='center')
    ax.text(1.35, stats['75%'], f"Q3: {stats['75%']:.2f}",
            fontsize=9, verticalalignment='center')

    # Labels and title
    ax.set_title('Distribution of Individual Purchase Prices\n(Box Plot with Outliers)',
                 fontsize=14, fontweight='bold', pad=20)
    ax.set_ylabel('Price (Altairian Dollars)', fontsize=12)
    ax.set_xticklabels(['All Purchases'])
    ax.grid(axis='y', alpha=0.3, linestyle='--')

    plt.tight_layout()
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    plt.close()

    print(f"  ✓ Saved: {output_file}")
    print(f"  Median price: {stats['50%']:.2f} Altairian Dollars")
    print(f"  IQR: {stats['75%'] - stats['25%']:.2f}")

def create_boxplot_basket_prices(df, output_file='boxplot_basket_prices.png'):
    """Create box plot showing distribution of average basket price per user."""
    print("\n[2/2] Creating box plot: Average basket price per user...")

    # Calculate average basket price per user
    user_avg_prices = df.groupby('user_id')['price'].mean().reset_index()
    user_avg_prices.columns = ['user_id', 'avg_basket_price']

    print(f"  Analyzing {len(user_avg_prices):,} unique customers")

    fig, ax = plt.subplots(figsize=(12, 8))

    # Create box plot
    box = ax.boxplot([user_avg_prices['avg_basket_price']],
                      vert=True,
                      patch_artist=True,
                      widths=0.5,
                      showfliers=True,
                      flierprops=dict(marker='o', markerfacecolor='orange',
                                    markersize=4, alpha=0.3,
                                    markeredgecolor='darkorange'))

    # Color the box
    box['boxes'][0].set_facecolor('#2ecc71')
    box['boxes'][0].set_alpha(0.7)
    box['medians'][0].set_color('darkgreen')
    box['medians'][0].set_linewidth(2.5)

    # Add statistical annotations
    stats = user_avg_prices['avg_basket_price'].describe()
    ax.text(1.35, stats['50%'], f"Median: {stats['50%']:.2f}",
            fontsize=10, fontweight='bold', color='darkgreen',
            verticalalignment='center')
    ax.text(1.35, stats['25%'], f"Q1: {stats['25%']:.2f}",
            fontsize=9, verticalalignment='center')
    ax.text(1.35, stats['75%'], f"Q3: {stats['75%']:.2f}",
            fontsize=9, verticalalignment='center')
    ax.text(1.35, stats['mean'], f"Mean: {stats['mean']:.2f}",
            fontsize=9, verticalalignment='center', style='italic',
            color='blue')

    # Labels and title
    ax.set_title('Distribution of Average Basket Price Per Customer\n(Aggregated by User)',
                 fontsize=14, fontweight='bold', pad=20)
    ax.set_ylabel('Average Basket Price (Altairian Dollars)', fontsize=12)
    ax.set_xticklabels(['Customer Average'])
    ax.grid(axis='y', alpha=0.3, linestyle='--')

    plt.tight_layout()
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    plt.close()

    print(f"  ✓ Saved: {output_file}")
    print(f"  Median basket: {stats['50%']:.2f} Altairian Dollars")
    print(f"  Mean basket: {stats['mean']:.2f} Altairian Dollars")
    print(f"  IQR: {stats['75%'] - stats['25%']:.2f}")

    return user_avg_prices

def create_comparison_boxplot(df, user_avg_prices, output_file='boxplot_comparison.png'):
    """Create side-by-side comparison of individual vs basket prices."""
    print("\n[Bonus] Creating comparison box plot...")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))

    # Individual prices
    box1 = ax1.boxplot([df['price']],
                        patch_artist=True,
                        widths=0.5,
                        showfliers=True,
                        flierprops=dict(marker='o', markerfacecolor='red',
                                      markersize=3, alpha=0.2))
    box1['boxes'][0].set_facecolor('#3498db')
    box1['boxes'][0].set_alpha(0.7)
    box1['medians'][0].set_color('darkred')
    box1['medians'][0].set_linewidth(2)

    ax1.set_title('Individual Purchase Prices', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Price (Altairian Dollars)', fontsize=11)
    ax1.set_xticklabels(['All Items'])
    ax1.grid(axis='y', alpha=0.3, linestyle='--')

    # Basket prices
    box2 = ax2.boxplot([user_avg_prices['avg_basket_price']],
                        patch_artist=True,
                        widths=0.5,
                        showfliers=True,
                        flierprops=dict(marker='o', markerfacecolor='orange',
                                      markersize=3, alpha=0.2))
    box2['boxes'][0].set_facecolor('#2ecc71')
    box2['boxes'][0].set_alpha(0.7)
    box2['medians'][0].set_color('darkgreen')
    box2['medians'][0].set_linewidth(2)

    ax2.set_title('Average Basket Per Customer', fontsize=12, fontweight='bold')
    ax2.set_ylabel('Average Price (Altairian Dollars)', fontsize=11)
    ax2.set_xticklabels(['Customer Avg'])
    ax2.grid(axis='y', alpha=0.3, linestyle='--')

    fig.suptitle('Price Distribution Comparison\n(Individual Items vs Customer Baskets)',
                 fontsize=14, fontweight='bold', y=0.98)

    plt.tight_layout()
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    plt.close()

    print(f"  ✓ Saved: {output_file}")

def main():
    """Main execution function."""
    print("=" * 70)
    print("Exercise 02: My Beautiful Mustache")
    print("Statistical Analysis and Box Plots")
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
        df = fetch_purchase_prices(conn)
        if df is None or df.empty:
            print("\n✗ No purchase data found.")
            return

        # Print descriptive statistics
        print_descriptive_statistics(df)

        # Create visualizations
        create_boxplot_individual_prices(df)
        user_avg_prices = create_boxplot_basket_prices(df)
        create_comparison_boxplot(df, user_avg_prices)

        print("\n" + "=" * 70)
        print("✓ Exercise 02 completed successfully!")
        print("=" * 70)
        print("\nGenerated files:")
        print("  1. boxplot_individual_prices.png")
        print("  2. boxplot_basket_prices.png")
        print("  3. boxplot_comparison.png (bonus)")

    finally:
        conn.close()
        print("\n✓ Database connection closed")

if __name__ == "__main__":
    main()
