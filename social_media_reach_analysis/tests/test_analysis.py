"""
Test suite for Social Media Reach Analysis
"""

import pytest
import pandas as pd
import numpy as np
from pathlib import Path
import sys

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from data_handler import DataHandler
from analysis import ReachAnalyzer
from report_generator import ReportGenerator


@pytest.fixture
def sample_data():
    """Create sample data for testing"""
    data = {
        'date': pd.date_range('2024-01-01', periods=10),
        'platform': ['Instagram', 'Twitter', 'Facebook', 'LinkedIn', 'TikTok'] * 2,
        'reach': np.random.randint(1000, 100000, 10),
        'engagement': np.random.randint(100, 10000, 10),
        'posts': np.random.randint(1, 10, 10),
    }
    return pd.DataFrame(data)


class TestDataHandler:
    """Test data handler functionality"""
    
    def test_validate_data_success(self, sample_data):
        """Test data validation with valid data"""
        handler = DataHandler()
        assert handler.validate_data(sample_data) == True
    
    def test_validate_data_missing_columns(self):
        """Test data validation with missing columns"""
        handler = DataHandler()
        df = pd.DataFrame({'col1': [1, 2, 3]})
        assert handler.validate_data(df) == False
    
    def test_preprocess_data(self, sample_data):
        """Test data preprocessing"""
        handler = DataHandler()
        processed = handler.preprocess_data(sample_data)
        
        # Check no NaN values in numeric columns
        numeric_cols = processed.select_dtypes(include=[np.number]).columns
        assert processed[numeric_cols].isna().sum().sum() == 0
        
        # Check duplicates removed
        assert processed.duplicated().sum() == 0


class TestReachAnalyzer:
    """Test reach analysis functionality"""
    
    def test_reach_metrics(self, sample_data):
        """Test reach metrics calculation"""
        analyzer = ReachAnalyzer(sample_data)
        metrics = analyzer.calculate_reach_metrics()
        
        assert 'total_reach' in metrics
        assert 'avg_reach' in metrics
        assert metrics['total_reach'] == sample_data['reach'].sum()
        assert metrics['avg_reach'] == sample_data['reach'].mean()
    
    def test_engagement_metrics(self, sample_data):
        """Test engagement metrics calculation"""
        analyzer = ReachAnalyzer(sample_data)
        metrics = analyzer.calculate_engagement_metrics()
        
        assert 'total_engagement' in metrics
        assert 'avg_engagement' in metrics
        assert 'avg_engagement_rate' in metrics
    
    def test_platform_performance(self, sample_data):
        """Test platform performance analysis"""
        analyzer = ReachAnalyzer(sample_data)
        perf = analyzer.platform_performance()
        
        assert not perf.empty
        assert len(perf) == len(sample_data['platform'].unique())
    
    def test_summary_report(self, sample_data):
        """Test summary report generation"""
        analyzer = ReachAnalyzer(sample_data)
        report = analyzer.get_summary_report()
        
        assert 'reach_metrics' in report
        assert 'engagement_metrics' in report
        assert 'platform_performance' in report


class TestReportGenerator:
    """Test report generation functionality"""
    
    def test_report_generator_initialization(self):
        """Test report generator initialization"""
        gen = ReportGenerator()
        assert gen.output_dir.exists()
    
    def test_text_report_generation(self, sample_data):
        """Test text report generation"""
        analyzer = ReachAnalyzer(sample_data)
        gen = ReportGenerator()
        report_data = analyzer.get_summary_report()
        
        path = gen.generate_text_report(report_data)
        assert Path(path).exists()
