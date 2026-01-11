#!/usr/bin/env python3
"""
Exercise 05: Clustering
Implements K-means clustering for customer segmentation using RFM analysis.
Creates at least 4 customer segments with business-meaningful labels.
Generates minimum 2 visualizations showing cluster results.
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

# Clustering configuration
N_CLUSTERS = 4  # Change based on Exercise 04 results
RANDOM_STATE = 42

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

    # Reference date: use the maximum date in dataset
    reference_date = df['event_time'].max()
    print(f"\nReference date (latest purchase): {reference_date}")

    # Calculate RFM metrics
    rfm = df.groupby('user_id').agg({
        'event_time': lambda x: (reference_date - x.max()).days,  # Recency
        'user_id': 'count',                                        # Frequency
        'price': 'sum'                                             # Monetary
    }).reset_index()

    rfm.columns = ['user_id', 'recency', 'frequency', 'monetary']

    print(f"\n✓ Calculated RFM for {len(rfm):,} customers")
    print("\nRFM Statistics:")
    print(rfm[['recency', 'frequency', 'monetary']].describe().round(2))

    return rfm

def perform_clustering(rfm, n_clusters=N_CLUSTERS):
    """Perform K-means clustering on RFM data."""
    print("\n" + "=" * 70)
    print(f"PERFORMING K-MEANS CLUSTERING (K={n_clusters})")
    print("=" * 70)

    # Prepare features
    features = rfm[['recency', 'frequency', 'monetary']].copy()

    # Scale features
    scaler = StandardScaler()
    features_scaled = scaler.fit_transform(features)
    print("\n✓ Features standardized")

    # Perform K-means
    kmeans = KMeans(n_clusters=n_clusters, random_state=RANDOM_STATE, n_init=10, max_iter=300)
    rfm['cluster'] = kmeans.fit_predict(features_scaled)

    print(f"✓ Clustering complete")
    print(f"  Inertia (WCSS): {kmeans.inertia_:.2f}")

    # Calculate cluster statistics
    cluster_summary = rfm.groupby('cluster').agg({
        'recency': ['mean', 'median'],
        'frequency': ['mean', 'median'],
        'monetary': ['mean', 'median'],
        'user_id': 'count'
    }).round(2)

    print("\n" + "=" * 70)
    print("CLUSTER STATISTICS")
    print("=" * 70)
    print(cluster_summary)

    return rfm, kmeans, scaler

def assign_cluster_labels(rfm):
    """Assign business-meaningful labels to clusters based on RFM characteristics."""
    print("\n" + "=" * 70)
    print("ASSIGNING BUSINESS LABELS TO CLUSTERS")
    print("=" * 70)

    # Calculate cluster profiles
    cluster_profiles = rfm.groupby('cluster').agg({
        'recency': 'median',
        'frequency': 'median',
        'monetary': 'median'
    }).round(2)

    print("\nCluster Profiles (Median values):")
    print(cluster_profiles)

    # Label assignment logic based on RFM characteristics
    labels = {}

    for cluster_id in cluster_profiles.index:
        recency = cluster_profiles.loc[cluster_id, 'recency']
        frequency = cluster_profiles.loc[cluster_id, 'frequency']
        monetary = cluster_profiles.loc[cluster_id, 'monetary']

        # Decision tree for labeling
        if recency < 30 and frequency <= 5:
            label = 'New Customers'
            description = 'Recent first-time or low-frequency buyers'
        elif recency > 60:
            label = 'Inactive Customers'
            description = 'Haven\'t purchased in over 2 months'
        elif frequency > 20 and monetary > 100:
            label = 'Platinum Customers'
            description = 'High frequency and high spending VIPs'
        elif frequency > 10 and monetary > 50:
            label = 'Gold Customers'
            description = 'Regular customers with good spending'
        elif frequency > 5:
            label = 'Silver Customers'
            description = 'Moderate frequency buyers'
        else:
            label = 'Bronze Customers'
            description = 'Low engagement customers'

        labels[cluster_id] = {
            'label': label,
            'description': description
        }

        print(f"\nCluster {cluster_id}: {label}")
        print(f"  {description}")
        print(f"  Profile: R={recency:.0f}d, F={frequency:.0f}, M={monetary:.2f} AD")

    # Add labels to dataframe
    rfm['segment'] = rfm['cluster'].map(lambda x: labels[x]['label'])

    return rfm, labels

def print_segment_summary(rfm):
    """Print summary of customer segments."""
    print("\n" + "=" * 70)
    print("CUSTOMER SEGMENT SUMMARY")
    print("=" * 70)

    segment_summary = rfm.groupby('segment').agg({
        'user_id': 'count',
        'recency': 'median',
        'frequency': 'median',
        'monetary': ['median', 'sum']
    }).round(2)

    segment_summary.columns = ['Customer Count', 'Median Recency', 'Median Frequency',
                               'Median Spend', 'Total Revenue']

    print("\n", segment_summary)

    # Calculate percentages
    print("\n" + "=" * 70)
    print("SEGMENT DISTRIBUTION")
    print("=" * 70)
    total_customers = len(rfm)
    total_revenue = rfm['monetary'].sum()

    for segment in rfm['segment'].unique():
        segment_data = rfm[rfm['segment'] == segment]
        count = len(segment_data)
        revenue = segment_data['monetary'].sum()
        count_pct = (count / total_customers) * 100
        revenue_pct = (revenue / total_revenue) * 100

        print(f"\n{segment}:")
        print(f"  Customers: {count:,} ({count_pct:.1f}%)")
        print(f"  Revenue: {revenue:,.2f} AD ({revenue_pct:.1f}%)")

def create_cluster_size_chart(rfm, output_file='cluster_size.png'):
    """Visualization 1: Bar chart showing customer count per segment."""
    print("\n[1/4] Creating bar chart: Customer count per segment...")

    segment_counts = rfm['segment'].value_counts().sort_values(ascending=True)

    fig, ax = plt.subplots(figsize=(12, 8))

    colors = ['#3498db', '#2ecc71', '#f39c12', '#e74c3c', '#9b59b6', '#1abc9c']
    bars = ax.barh(range(len(segment_counts)), segment_counts.values,
                   color=colors[:len(segment_counts)], alpha=0.8, edgecolor='black', linewidth=1.5)

    # Add value labels
    for i, (bar, value) in enumerate(zip(bars, segment_counts.values)):
        width = bar.get_width()
        ax.text(width, bar.get_y() + bar.get_height()/2.,
               f'{value:,} ({value/len(rfm)*100:.1f}%)',
               ha='left', va='center', fontsize=11, fontweight='bold',
               bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.8))

    ax.set_yticks(range(len(segment_counts)))
    ax.set_yticklabels(segment_counts.index, fontsize=12)
    ax.set_xlabel('Number of Customers', fontsize=13, fontweight='bold')
    ax.set_title('Customer Distribution by Segment\n(K-means Clustering Result)',
                fontsize=14, fontweight='bold', pad=20)
    ax.grid(axis='x', alpha=0.3, linestyle='--')

    plt.tight_layout()
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    plt.close()

    print(f"  ✓ Saved: {output_file}")

def create_scatter_rfm(rfm, output_file='scatter_recency_frequency.png'):
    """Visualization 2: Scatter plot of Recency vs Frequency with cluster colors."""
    print("\n[2/4] Creating scatter plot: Recency vs Frequency...")

    fig, ax = plt.subplots(figsize=(14, 8))

    # Create scatter plot
    segments = rfm['segment'].unique()
    colors = ['#3498db', '#2ecc71', '#f39c12', '#e74c3c', '#9b59b6', '#1abc9c']

    for i, segment in enumerate(segments):
        segment_data = rfm[rfm['segment'] == segment]
        ax.scatter(segment_data['recency'], segment_data['frequency'],
                  label=segment, alpha=0.6, s=80, color=colors[i % len(colors)],
                  edgecolors='black', linewidth=0.5)

    # Add cluster centroids
    centroids = rfm.groupby('segment')[['recency', 'frequency']].median()
    for segment, row in centroids.iterrows():
        ax.scatter(row['recency'], row['frequency'],
                  marker='X', s=500, color='red',
                  edgecolors='black', linewidth=2, zorder=5)
        ax.annotate(segment, (row['recency'], row['frequency']),
                   fontsize=9, fontweight='bold', ha='center', va='bottom',
                   xytext=(0, 10), textcoords='offset points',
                   bbox=dict(boxstyle='round,pad=0.5', facecolor='yellow', alpha=0.7))

    ax.set_xlabel('Recency (days since last purchase)', fontsize=13, fontweight='bold')
    ax.set_ylabel('Frequency (number of purchases)', fontsize=13, fontweight='bold')
    ax.set_title('Customer Segments: Recency vs Frequency\n(Red X marks = segment medians)',
                fontsize=14, fontweight='bold', pad=20)
    ax.legend(loc='best', fontsize=11, framealpha=0.9)
    ax.grid(True, alpha=0.3, linestyle='--')

    plt.tight_layout()
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    plt.close()

    print(f"  ✓ Saved: {output_file}")

def create_3d_scatter(rfm, output_file='scatter_3d_rfm.png'):
    """Visualization 3: 3D scatter plot showing all RFM dimensions."""
    print("\n[3/4] Creating 3D scatter plot: RFM visualization...")

    from mpl_toolkits.mplot3d import Axes3D

    fig = plt.figure(figsize=(14, 10))
    ax = fig.add_subplot(111, projection='3d')

    segments = rfm['segment'].unique()
    colors = ['#3498db', '#2ecc71', '#f39c12', '#e74c3c', '#9b59b6', '#1abc9c']

    for i, segment in enumerate(segments):
        segment_data = rfm[rfm['segment'] == segment]
        ax.scatter(segment_data['recency'], segment_data['frequency'], segment_data['monetary'],
                  label=segment, alpha=0.6, s=50, color=colors[i % len(colors)],
                  edgecolors='black', linewidth=0.3)

    # Add centroids
    centroids = rfm.groupby('segment')[['recency', 'frequency', 'monetary']].median()
    ax.scatter(centroids['recency'], centroids['frequency'], centroids['monetary'],
              marker='X', s=500, color='red', edgecolors='black', linewidth=2, zorder=5)

    ax.set_xlabel('Recency (days)', fontsize=12, fontweight='bold')
    ax.set_ylabel('Frequency', fontsize=12, fontweight='bold')
    ax.set_zlabel('Monetary (AD)', fontsize=12, fontweight='bold')
    ax.set_title('3D Customer Segmentation (RFM Space)\n(Red X marks = segment centroids)',
                fontsize=14, fontweight='bold', pad=20)
    ax.legend(loc='upper left', fontsize=10)

    plt.tight_layout()
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    plt.close()

    print(f"  ✓ Saved: {output_file}")

def create_comprehensive_dashboard(rfm, output_file='clustering_dashboard.png'):
    """Visualization 4: Comprehensive dashboard with multiple insights."""
    print("\n[4/4] Creating comprehensive dashboard...")

    fig = plt.figure(figsize=(18, 12))
    gs = fig.add_gridspec(3, 3, hspace=0.3, wspace=0.3)

    segments = rfm['segment'].unique()
    colors = ['#3498db', '#2ecc71', '#f39c12', '#e74c3c', '#9b59b6', '#1abc9c']

    # 1. Segment sizes (pie chart)
    ax1 = fig.add_subplot(gs[0, 0])
    segment_counts = rfm['segment'].value_counts()
    ax1.pie(segment_counts.values, labels=segment_counts.index, autopct='%1.1f%%',
           colors=colors[:len(segment_counts)], startangle=90)
    ax1.set_title('Segment Distribution', fontsize=12, fontweight='bold')

    # 2. Recency by segment (box plot)
    ax2 = fig.add_subplot(gs[0, 1])
    rfm.boxplot(column='recency', by='segment', ax=ax2)
    ax2.set_xlabel('Segment', fontsize=10)
    ax2.set_ylabel('Recency (days)', fontsize=10)
    ax2.set_title('Recency Distribution by Segment', fontsize=11, fontweight='bold')
    plt.sca(ax2)
    plt.xticks(rotation=45, ha='right', fontsize=8)

    # 3. Frequency by segment (box plot)
    ax3 = fig.add_subplot(gs[0, 2])
    rfm.boxplot(column='frequency', by='segment', ax=ax3)
    ax3.set_xlabel('Segment', fontsize=10)
    ax3.set_ylabel('Frequency', fontsize=10)
    ax3.set_title('Frequency Distribution by Segment', fontsize=11, fontweight='bold')
    plt.sca(ax3)
    plt.xticks(rotation=45, ha='right', fontsize=8)

    # 4. Monetary by segment (box plot)
    ax4 = fig.add_subplot(gs[1, 0])
    rfm.boxplot(column='monetary', by='segment', ax=ax4)
    ax4.set_xlabel('Segment', fontsize=10)
    ax4.set_ylabel('Monetary (AD)', fontsize=10)
    ax4.set_title('Spending Distribution by Segment', fontsize=11, fontweight='bold')
    plt.sca(ax4)
    plt.xticks(rotation=45, ha='right', fontsize=8)

    # 5. Recency vs Frequency scatter
    ax5 = fig.add_subplot(gs[1, 1])
    for i, segment in enumerate(segments):
        segment_data = rfm[rfm['segment'] == segment]
        ax5.scatter(segment_data['recency'], segment_data['frequency'],
                   label=segment, alpha=0.5, s=30, color=colors[i % len(colors)])
    ax5.set_xlabel('Recency (days)', fontsize=10)
    ax5.set_ylabel('Frequency', fontsize=10)
    ax5.set_title('Recency vs Frequency', fontsize=11, fontweight='bold')
    ax5.legend(fontsize=7, loc='best')
    ax5.grid(True, alpha=0.3)

    # 6. Frequency vs Monetary scatter
    ax6 = fig.add_subplot(gs[1, 2])
    for i, segment in enumerate(segments):
        segment_data = rfm[rfm['segment'] == segment]
        ax6.scatter(segment_data['frequency'], segment_data['monetary'],
                   label=segment, alpha=0.5, s=30, color=colors[i % len(colors)])
    ax6.set_xlabel('Frequency', fontsize=10)
    ax6.set_ylabel('Monetary (AD)', fontsize=10)
    ax6.set_title('Frequency vs Monetary', fontsize=11, fontweight='bold')
    ax6.legend(fontsize=7, loc='best')
    ax6.grid(True, alpha=0.3)

    # 7. Revenue by segment (bar chart)
    ax7 = fig.add_subplot(gs[2, :])
    revenue_by_segment = rfm.groupby('segment')['monetary'].sum().sort_values(ascending=False)
    bars = ax7.bar(range(len(revenue_by_segment)), revenue_by_segment.values,
                   color=colors[:len(revenue_by_segment)], alpha=0.8, edgecolor='black')
    ax7.set_xticks(range(len(revenue_by_segment)))
    ax7.set_xticklabels(revenue_by_segment.index, fontsize=11, rotation=45, ha='right')
    ax7.set_ylabel('Total Revenue (Altairian Dollars)', fontsize=12, fontweight='bold')
    ax7.set_title('Revenue Contribution by Segment', fontsize=12, fontweight='bold')
    ax7.grid(axis='y', alpha=0.3)

    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        ax7.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:,.0f}',
                ha='center', va='bottom', fontsize=10, fontweight='bold')

    fig.suptitle('Customer Segmentation Dashboard (K-means Clustering)',
                fontsize=16, fontweight='bold', y=0.995)

    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    plt.close()

    print(f"  ✓ Saved: {output_file}")

def generate_marketing_recommendations(rfm, labels):
    """Generate targeted marketing recommendations for each segment."""
    print("\n" + "=" * 70)
    print("TARGETED MARKETING RECOMMENDATIONS")
    print("=" * 70)

    recommendations = {
        'New Customers': {
            'strategy': 'Welcome & Onboarding Campaign',
            'actions': [
                '📧 Welcome email series with product tutorials',
                '🎁 First purchase discount (10-15%)',
                '📱 App download incentive',
                '🔔 Push notifications for trending products'
            ]
        },
        'Inactive Customers': {
            'strategy': 'Re-engagement & Win-back Campaign',
            'actions': [
                '💌 "We miss you" personalized emails',
                '🎟️ Exclusive comeback coupon (20% off)',
                '🆕 Showcase new products since last visit',
                '📊 Survey to understand why they left'
            ]
        },
        'Bronze Customers': {
            'strategy': 'Activation Campaign',
            'actions': [
                '🎯 Targeted product recommendations',
                '💳 Small purchase incentives',
                '📦 Free shipping threshold campaigns',
                '⭐ Review request for loyalty points'
            ]
        },
        'Silver Customers': {
            'strategy': 'Engagement & Growth Campaign',
            'actions': [
                '📈 Upselling campaigns',
                '🎁 Loyalty rewards program invitation',
                '👥 Referral bonus program',
                '📧 Regular newsletter with deals'
            ]
        },
        'Gold Customers': {
            'strategy': 'Retention & VIP Treatment',
            'actions': [
                '🏆 Gold status benefits announcement',
                '🎊 Early access to sales',
                '📞 Priority customer support',
                '🎁 Birthday/anniversary special offers'
            ]
        },
        'Platinum Customers': {
            'strategy': 'VIP Loyalty Program',
            'actions': [
                '👑 Platinum exclusive perks',
                '🚚 Free expedited shipping',
                '💎 Access to limited edition products',
                '🤝 Personal account manager',
                '🎉 Exclusive VIP events invitation'
            ]
        }
    }

    for segment in rfm['segment'].unique():
        if segment in recommendations:
            print(f"\n{segment.upper()}")
            print(f"  Strategy: {recommendations[segment]['strategy']}")
            print(f"  Actions:")
            for action in recommendations[segment]['actions']:
                print(f"    {action}")

    print("\n" + "=" * 70)

def main():
    """Main execution function."""
    print("=" * 70)
    print("Exercise 05: Customer Clustering & Segmentation")
    print("K-means Clustering with RFM Analysis")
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

        # Calculate RFM
        rfm = calculate_rfm(df)

        # Perform clustering
        rfm, kmeans, scaler = perform_clustering(rfm, n_clusters=N_CLUSTERS)

        # Assign business labels
        rfm, labels = assign_cluster_labels(rfm)

        # Print summary
        print_segment_summary(rfm)

        # Create visualizations
        create_cluster_size_chart(rfm)
        create_scatter_rfm(rfm)
        create_3d_scatter(rfm)
        create_comprehensive_dashboard(rfm)

        # Marketing recommendations
        generate_marketing_recommendations(rfm, labels)

        print("\n" + "=" * 70)
        print("✓ Exercise 05 completed successfully!")
        print("=" * 70)
        print("\nGenerated files:")
        print("  1. cluster_size.png - Customer count per segment")
        print("  2. scatter_recency_frequency.png - 2D scatter with clusters")
        print("  3. scatter_3d_rfm.png - 3D visualization of RFM space")
        print("  4. clustering_dashboard.png - Comprehensive dashboard")

        # Save results to CSV
        output_csv = 'customer_segments.csv'
        rfm.to_csv(output_csv, index=False)
        print(f"  5. {output_csv} - Customer segment assignments")
        print(f"\n✓ Segmented {len(rfm):,} customers into {N_CLUSTERS} groups")

    finally:
        conn.close()
        print("\n✓ Database connection closed")

if __name__ == "__main__":
    main()
