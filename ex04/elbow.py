#!/usr/bin/env python3
"""
Exercise 04: Elbow Method
Uses the Elbow Method to determine optimal number of clusters for customer segmentation.
Analyzes RFM (Recency, Frequency, Monetary) features using K-means clustering.
"""

import psycopg2
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from datetime import datetime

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

def fetch_purchase_data(conn):
    """Fetch purchase data for RFM analysis."""
    query = """
    SELECT
        user_id,
        event_time,
        price
    FROM customers_clean
    WHERE event_type = 'purchase';
    """

    try:
        df = pd.read_sql_query(query, conn)
        df['event_time'] = pd.to_datetime(df['event_time'])
        print(f"\n✓ Fetched {len(df):,} purchase records")
        print(f"  Date range: {df['event_time'].min()} to {df['event_time'].max()}")
        return df
    except Exception as e:
        print(f"✗ Error fetching data: {e}")
        return None

def calculate_rfm(df):
    """Calculate RFM (Recency, Frequency, Monetary) metrics for each customer."""
    print("\n" + "=" * 70)
    print("CALCULATING RFM FEATURES")
    print("=" * 70)

    # Reference date: use the maximum date in dataset as "today"
    reference_date = df['event_time'].max()
    print(f"\nReference date (latest purchase): {reference_date}")

    # Calculate RFM metrics
    rfm = df.groupby('user_id').agg({
        'event_time': lambda x: (reference_date - x.max()).days,  # Recency (days since last purchase)
        'user_id': 'count',                                        # Frequency (number of purchases)
        'price': 'sum'                                             # Monetary (total spending)
    }).reset_index()

    rfm.columns = ['user_id', 'recency', 'frequency', 'monetary']

    # Print statistics
    print(f"\n✓ Calculated RFM for {len(rfm):,} customers")
    print("\nRFM Statistics:")
    print(rfm[['recency', 'frequency', 'monetary']].describe())

    print("\nRFM Feature Descriptions:")
    print(f"  Recency:   Days since last purchase (lower = more recent)")
    print(f"  Frequency: Number of purchases (higher = more loyal)")
    print(f"  Monetary:  Total spending in Altairian Dollars (higher = more valuable)")

    return rfm

def prepare_features(rfm):
    """Prepare and scale features for clustering."""
    print("\n" + "=" * 70)
    print("PREPARING FEATURES FOR CLUSTERING")
    print("=" * 70)

    # Select features
    features = rfm[['recency', 'frequency', 'monetary']].copy()

    print("\nOriginal feature ranges:")
    print(f"  Recency:   [{features['recency'].min():.2f}, {features['recency'].max():.2f}]")
    print(f"  Frequency: [{features['frequency'].min():.2f}, {features['frequency'].max():.2f}]")
    print(f"  Monetary:  [{features['monetary'].min():.2f}, {features['monetary'].max():.2f}]")

    # Scale features (required for K-means)
    scaler = StandardScaler()
    features_scaled = scaler.fit_transform(features)

    print("\n✓ Features standardized (mean=0, std=1)")
    print("  Scaling is crucial because K-means uses Euclidean distance")
    print("  Without scaling, monetary values would dominate the clustering")

    return features_scaled, features

def calculate_elbow(features_scaled, k_range=range(2, 11)):
    """Calculate WCSS (Within-Cluster Sum of Squares) for different K values."""
    print("\n" + "=" * 70)
    print("ELBOW METHOD - CALCULATING WCSS")
    print("=" * 70)

    wcss = []
    k_values = list(k_range)

    print(f"\nTesting K values from {k_values[0]} to {k_values[-1]}...")

    for k in k_values:
        print(f"  K={k}...", end=" ")
        kmeans = KMeans(n_clusters=k, random_state=42, n_init=10, max_iter=300)
        kmeans.fit(features_scaled)
        wcss.append(kmeans.inertia_)
        print(f"WCSS={kmeans.inertia_:.2f}")

    print("\n✓ WCSS calculation complete")

    return k_values, wcss

def find_elbow_point(k_values, wcss):
    """Find the elbow point using the elbow method."""
    # Calculate the rate of decrease
    differences = np.diff(wcss)
    differences_2 = np.diff(differences)

    # The elbow is where the second derivative is maximum
    elbow_idx = np.argmax(differences_2) + 2  # +2 because of double diff
    suggested_k = k_values[elbow_idx] if elbow_idx < len(k_values) else k_values[len(k_values)//2]

    print("\n" + "=" * 70)
    print("ELBOW POINT ANALYSIS")
    print("=" * 70)
    print(f"\nSuggested optimal K: {suggested_k}")
    print(f"\nWCSS reduction by K:")
    for i in range(1, len(k_values)):
        reduction = wcss[i-1] - wcss[i]
        percentage = (reduction / wcss[i-1]) * 100
        print(f"  K={k_values[i-1]} → K={k_values[i]}: -{reduction:.2f} ({percentage:.2f}% reduction)")

    print("\nInterpretation:")
    print("  - The 'elbow' is where adding more clusters doesn't significantly reduce WCSS")
    print("  - Look for the point where the curve starts to flatten")
    print("  - This represents the optimal balance between complexity and performance")

    return suggested_k

def create_elbow_plot(k_values, wcss, suggested_k, output_file='elbow_plot.png'):
    """Create the elbow plot visualization."""
    print("\n" + "=" * 70)
    print("CREATING ELBOW PLOT")
    print("=" * 70)

    fig, ax = plt.subplots(figsize=(12, 7))

    # Plot WCSS curve
    ax.plot(k_values, wcss, 'bo-', linewidth=2, markersize=8, label='WCSS')

    # Highlight the suggested elbow point
    elbow_idx = k_values.index(suggested_k) if suggested_k in k_values else len(k_values)//2
    ax.plot(suggested_k, wcss[elbow_idx], 'ro', markersize=15,
            label=f'Suggested K={suggested_k}', zorder=5)

    # Add annotations
    for i, (k, w) in enumerate(zip(k_values, wcss)):
        ax.annotate(f'{w:.0f}',
                   xy=(k, w),
                   xytext=(0, 10),
                   textcoords='offset points',
                   ha='center',
                   fontsize=9,
                   alpha=0.7)

    # Mark the elbow
    ax.axvline(x=suggested_k, color='red', linestyle='--', alpha=0.5, linewidth=2)
    ax.annotate('Elbow Point',
               xy=(suggested_k, wcss[elbow_idx]),
               xytext=(suggested_k + 1, wcss[elbow_idx] + wcss[0] * 0.1),
               arrowprops=dict(arrowstyle='->', color='red', lw=2),
               fontsize=11,
               fontweight='bold',
               color='red')

    # Labels and title
    ax.set_xlabel('Number of Clusters (K)', fontsize=13, fontweight='bold')
    ax.set_ylabel('WCSS (Within-Cluster Sum of Squares)', fontsize=13, fontweight='bold')
    ax.set_title('Elbow Method for Optimal K\n(Customer Segmentation using RFM)',
                fontsize=14, fontweight='bold', pad=20)

    ax.set_xticks(k_values)
    ax.grid(True, alpha=0.3, linestyle='--')
    ax.legend(fontsize=11, loc='upper right')

    # Add explanation box
    explanation = (
        "The Elbow Method:\n"
        "• WCSS measures cluster compactness\n"
        "• Lower WCSS = tighter clusters\n"
        "• Elbow = diminishing returns point\n"
        f"• Optimal K ≈ {suggested_k} clusters"
    )
    ax.text(0.02, 0.40, explanation,
           transform=ax.transAxes,
           fontsize=10,
           verticalalignment='top',
           bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.7))

    plt.tight_layout()
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    plt.close()

    print(f"\n✓ Saved: {output_file}")

def create_additional_plots(features_scaled, k_values, wcss, rfm, output_file='elbow_analysis.png'):
    """Create additional analysis plots."""
    print("\n[Bonus] Creating comprehensive analysis plots...")

    fig = plt.figure(figsize=(16, 10))
    gs = fig.add_gridspec(2, 3, hspace=0.3, wspace=0.3)

    # 1. Elbow curve (main)
    ax1 = fig.add_subplot(gs[0, :])
    ax1.plot(k_values, wcss, 'bo-', linewidth=2.5, markersize=10)
    ax1.set_xlabel('Number of Clusters (K)', fontsize=12, fontweight='bold')
    ax1.set_ylabel('WCSS', fontsize=12, fontweight='bold')
    ax1.set_title('Elbow Curve', fontsize=13, fontweight='bold')
    ax1.grid(True, alpha=0.3, linestyle='--')
    ax1.set_xticks(k_values)

    # 2. RFM Feature distributions
    ax2 = fig.add_subplot(gs[1, 0])
    ax2.hist(rfm['recency'], bins=50, color='#3498db', alpha=0.7, edgecolor='black')
    ax2.set_xlabel('Recency (days)', fontsize=10)
    ax2.set_ylabel('Frequency', fontsize=10)
    ax2.set_title('Recency Distribution', fontsize=11, fontweight='bold')
    ax2.grid(axis='y', alpha=0.3)

    ax3 = fig.add_subplot(gs[1, 1])
    ax3.hist(rfm['frequency'], bins=50, color='#2ecc71', alpha=0.7, edgecolor='black')
    ax3.set_xlabel('Frequency (purchases)', fontsize=10)
    ax3.set_ylabel('Frequency', fontsize=10)
    ax3.set_title('Purchase Frequency Distribution', fontsize=11, fontweight='bold')
    ax3.grid(axis='y', alpha=0.3)

    ax4 = fig.add_subplot(gs[1, 2])
    ax4.hist(rfm['monetary'], bins=50, color='#e74c3c', alpha=0.7, edgecolor='black')
    ax4.set_xlabel('Monetary (Altairian Dollars)', fontsize=10)
    ax4.set_ylabel('Frequency', fontsize=10)
    ax4.set_title('Spending Distribution', fontsize=11, fontweight='bold')
    ax4.grid(axis='y', alpha=0.3)

    fig.suptitle('Elbow Method Analysis with RFM Distributions',
                fontsize=15, fontweight='bold')

    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    plt.close()

    print(f"  ✓ Saved: {output_file}")

def main():
    """Main execution function."""
    print("=" * 70)
    print("Exercise 04: Elbow Method")
    print("Finding Optimal Number of Clusters for Customer Segmentation")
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
        df = fetch_purchase_data(conn)
        if df is None or df.empty:
            print("\n✗ No purchase data found.")
            return

        # Calculate RFM features
        rfm = calculate_rfm(df)

        # Prepare and scale features
        features_scaled, features_original = prepare_features(rfm)

        # Calculate elbow
        k_values, wcss = calculate_elbow(features_scaled)

        # Find optimal K
        suggested_k = find_elbow_point(k_values, wcss)

        # Create visualizations
        create_elbow_plot(k_values, wcss, suggested_k)
        create_additional_plots(features_scaled, k_values, wcss, rfm)

        print("\n" + "=" * 70)
        print("✓ Exercise 04 completed successfully!")
        print("=" * 70)
        print("\nGenerated files:")
        print("  1. elbow_plot.png - Main elbow curve")
        print("  2. elbow_analysis.png - Comprehensive analysis (bonus)")

        print("\n" + "=" * 70)
        print("RECOMMENDATION FOR EXERCISE 05")
        print("=" * 70)
        print(f"\nSuggested number of clusters: {suggested_k}")
        print("\nNote: The elbow method is a heuristic - you may choose a different K based on:")
        print("  - Business requirements (e.g., need exactly 4 marketing segments)")
        print("  - Visual inspection of the elbow curve")
        print("  - Interpretability of resulting clusters")
        print("  - Typically, K between 3 and 5 works well for customer segmentation")

    finally:
        conn.close()
        print("\n✓ Database connection closed")

if __name__ == "__main__":
    main()
