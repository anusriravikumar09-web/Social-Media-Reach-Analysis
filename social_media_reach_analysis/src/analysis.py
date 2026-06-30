"""
Social Media Reach Analysis - Analysis Module
Performs statistical analysis and metrics calculation
"""

import pandas as pd
import numpy as np
import logging
from typing import Dict, Tuple

logger = logging.getLogger(__name__)


class ReachAnalyzer:
    """Analyzes social media reach and engagement metrics"""
    
    def __init__(self, df: pd.DataFrame):
        """Initialize analyzer with data"""
        self.df = df.copy()
        
    def calculate_reach_metrics(self) -> Dict:
        """Calculate overall reach metrics"""
        metrics = {
            'total_reach': self.df['reach'].sum(),
            'avg_reach': self.df['reach'].mean(),
            'max_reach': self.df['reach'].max(),
            'min_reach': self.df['reach'].min(),
            'std_reach': self.df['reach'].std(),
        }
        return metrics
    
    def calculate_engagement_metrics(self) -> Dict:
        """Calculate engagement metrics"""
        self.df['engagement_rate'] = (self.df['engagement'] / self.df['reach'] * 100).fillna(0)
        
        metrics = {
            'total_engagement': self.df['engagement'].sum(),
            'avg_engagement': self.df['engagement'].mean(),
            'avg_engagement_rate': self.df['engagement_rate'].mean(),
            'max_engagement_rate': self.df['engagement_rate'].max(),
        }
        return metrics
    
    def platform_performance(self) -> pd.DataFrame:
        """Analyze performance by platform"""
        if 'platform' not in self.df.columns:
            logger.warning("Platform column not found")
            return pd.DataFrame()
        
        platform_stats = self.df.groupby('platform').agg({
            'reach': ['sum', 'mean', 'count'],
            'engagement': ['sum', 'mean'],
            'posts': 'sum',
        }).round(2)
        
        platform_stats.columns = ['_'.join(col).strip() for col in platform_stats.columns]
        return platform_stats
    
    def time_series_analysis(self) -> pd.DataFrame:
        """Analyze trends over time"""
        if 'date' not in self.df.columns:
            logger.warning("Date column not found")
            return pd.DataFrame()
        
        time_stats = self.df.groupby('date').agg({
            'reach': 'sum',
            'engagement': 'sum',
            'posts': 'sum',
        }).round(2)
        
        return time_stats
    
    def top_performing_periods(self, period: str = 'D', top_n: int = 5) -> pd.DataFrame:
        """Get top performing time periods"""
        if 'date' not in self.df.columns:
            logger.warning("Date column not found")
            return pd.DataFrame()
        
        df_sorted = self.df.set_index('date').resample(period)['reach'].sum().nlargest(top_n)
        return df_sorted
    
    def engagement_patterns(self) -> Dict:
        """Analyze engagement patterns"""
        if 'engagement' not in self.df.columns or 'reach' not in self.df.columns:
            return {}
        
        self.df['engagement_rate'] = (self.df['engagement'] / self.df['reach'] * 100).fillna(0)
        
        patterns = {
            'high_engagement_threshold': self.df['engagement_rate'].quantile(0.75),
            'low_engagement_threshold': self.df['engagement_rate'].quantile(0.25),
            'median_engagement_rate': self.df['engagement_rate'].median(),
        }
        return patterns
    
    def get_summary_report(self) -> Dict:
        """Generate comprehensive summary report"""
        report = {
            'reach_metrics': self.calculate_reach_metrics(),
            'engagement_metrics': self.calculate_engagement_metrics(),
            'platform_performance': self.platform_performance().to_dict(),
            'engagement_patterns': self.engagement_patterns(),
        }
        return report
