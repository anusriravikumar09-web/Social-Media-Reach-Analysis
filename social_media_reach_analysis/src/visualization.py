"""
Social Media Reach Analysis - Visualization Module
Creates charts and visualizations for analysis results
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)


class Visualizer:
    """Creates visualizations for social media analysis"""
    
    def __init__(self, output_dir: str = "output"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
    
    def plot_reach_by_platform(self, df: pd.DataFrame, save: bool = True) -> None:
        """Create bar chart of reach by platform"""
        if 'platform' not in df.columns or 'reach' not in df.columns:
            logger.warning("Missing platform or reach columns")
            return
        
        platform_reach = df.groupby('platform')['reach'].sum().sort_values(ascending=False)
        
        fig, ax = plt.subplots(figsize=(10, 6))
        platform_reach.plot(kind='bar', ax=ax, color='skyblue', edgecolor='black')
        ax.set_title('Total Reach by Platform', fontsize=14, fontweight='bold')
        ax.set_xlabel('Platform')
        ax.set_ylabel('Reach')
        plt.xticks(rotation=45)
        plt.tight_layout()
        
        if save:
            filepath = self.output_dir / 'reach_by_platform.png'
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
            logger.info(f"Saved chart to {filepath}")
        plt.close()
    
    def plot_engagement_trend(self, df: pd.DataFrame, save: bool = True) -> None:
        """Create line chart of engagement over time"""
        if 'date' not in df.columns or 'engagement' not in df.columns:
            logger.warning("Missing date or engagement columns")
            return
        
        daily_engagement = df.set_index('date').resample('D')['engagement'].sum()
        
        fig, ax = plt.subplots(figsize=(12, 6))
        ax.plot(daily_engagement.index, daily_engagement.values, marker='o', linestyle='-', linewidth=2)
        ax.set_title('Daily Engagement Trend', fontsize=14, fontweight='bold')
        ax.set_xlabel('Date')
        ax.set_ylabel('Engagement Count')
        plt.xticks(rotation=45)
        plt.tight_layout()
        
        if save:
            filepath = self.output_dir / 'engagement_trend.png'
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
            logger.info(f"Saved chart to {filepath}")
        plt.close()
    
    def plot_reach_distribution(self, df: pd.DataFrame, save: bool = True) -> None:
        """Create histogram of reach distribution"""
        if 'reach' not in df.columns:
            logger.warning("Missing reach column")
            return
        
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.hist(df['reach'], bins=30, color='coral', edgecolor='black', alpha=0.7)
        ax.set_title('Distribution of Reach', fontsize=14, fontweight='bold')
        ax.set_xlabel('Reach')
        ax.set_ylabel('Frequency')
        plt.tight_layout()
        
        if save:
            filepath = self.output_dir / 'reach_distribution.png'
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
            logger.info(f"Saved chart to {filepath}")
        plt.close()
    
    def plot_platform_comparison(self, df: pd.DataFrame, save: bool = True) -> None:
        """Create comparison chart for multiple metrics by platform"""
        if 'platform' not in df.columns:
            logger.warning("Missing platform column")
            return
        
        platform_stats = df.groupby('platform')[['reach', 'engagement']].sum()
        
        fig, axes = plt.subplots(1, 2, figsize=(14, 5))
        
        platform_stats['reach'].plot(kind='bar', ax=axes[0], color='skyblue', edgecolor='black')
        axes[0].set_title('Total Reach by Platform', fontsize=12, fontweight='bold')
        axes[0].set_ylabel('Reach')
        
        platform_stats['engagement'].plot(kind='bar', ax=axes[1], color='lightgreen', edgecolor='black')
        axes[1].set_title('Total Engagement by Platform', fontsize=12, fontweight='bold')
        axes[1].set_ylabel('Engagement')
        
        for ax in axes:
            ax.tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        
        if save:
            filepath = self.output_dir / 'platform_comparison.png'
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
            logger.info(f"Saved chart to {filepath}")
        plt.close()
    
    def generate_heatmap(self, df: pd.DataFrame, save: bool = True) -> None:
        """Create heatmap of engagement by platform and date"""
        if 'date' not in df.columns or 'platform' not in df.columns or 'engagement' not in df.columns:
            logger.warning("Missing required columns for heatmap")
            return
        
        pivot_data = df.pivot_table(
            values='engagement',
            index='platform',
            columns=pd.Grouper(key='date', freq='W'),
            aggfunc='sum'
        )
        
        fig, ax = plt.subplots(figsize=(14, 6))
        sns.heatmap(pivot_data, annot=True, fmt='.0f', cmap='YlOrRd', ax=ax, cbar_kws={'label': 'Engagement'})
        ax.set_title('Engagement Heatmap by Platform and Week', fontsize=14, fontweight='bold')
        plt.tight_layout()
        
        if save:
            filepath = self.output_dir / 'engagement_heatmap.png'
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
            logger.info(f"Saved chart to {filepath}")
        plt.close()
