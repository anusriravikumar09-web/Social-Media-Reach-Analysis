"""
Social Media Reach Analysis - Data Handler Module
Handles data loading, validation, and preprocessing
"""

import pandas as pd
import numpy as np
from pathlib import Path
from typing import Tuple, Optional
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DataHandler:
    """Handles loading and preprocessing social media data"""
    
    def __init__(self, data_dir: str = "data"):
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(exist_ok=True)
        
    def load_data(self, filename: str) -> pd.DataFrame:
        """Load social media data from CSV"""
        file_path = self.data_dir / filename
        try:
            df = pd.read_csv(file_path)
            logger.info(f"Loaded {len(df)} records from {filename}")
            return df
        except FileNotFoundError:
            logger.error(f"File not found: {file_path}")
            raise
        except Exception as e:
            logger.error(f"Error loading file: {e}")
            raise
    
    def validate_data(self, df: pd.DataFrame) -> bool:
        """Validate required columns in dataframe"""
        required_columns = ['date', 'platform', 'reach', 'engagement', 'posts']
        missing = [col for col in required_columns if col not in df.columns]
        
        if missing:
            logger.warning(f"Missing columns: {missing}")
            return False
        return True
    
    def preprocess_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """Clean and preprocess data"""
        df = df.copy()
        
        # Convert date column to datetime
        if 'date' in df.columns:
            df['date'] = pd.to_datetime(df['date'])
        
        # Fill missing values
        numeric_columns = df.select_dtypes(include=[np.number]).columns
        df[numeric_columns] = df[numeric_columns].fillna(df[numeric_columns].mean())
        
        # Remove duplicates
        df = df.drop_duplicates()
        
        logger.info(f"Preprocessed data: {len(df)} records")
        return df
    
    def save_data(self, df: pd.DataFrame, filename: str) -> None:
        """Save processed data to CSV"""
        file_path = self.data_dir / filename
        df.to_csv(file_path, index=False)
        logger.info(f"Saved data to {filename}")


def create_sample_data(output_file: str = "sample_data.csv") -> None:
    """Create sample social media data for testing"""
    np.random.seed(42)
    dates = pd.date_range(start='2024-01-01', end='2024-03-31', freq='D')
    
    platforms = ['Instagram', 'Twitter', 'Facebook', 'LinkedIn', 'TikTok']
    
    data = {
        'date': np.repeat(dates, 5),
        'platform': platforms * len(dates),
        'reach': np.random.randint(1000, 100000, len(dates) * 5),
        'engagement': np.random.randint(100, 10000, len(dates) * 5),
        'posts': np.random.randint(1, 10, len(dates) * 5),
        'likes': np.random.randint(500, 50000, len(dates) * 5),
        'comments': np.random.randint(10, 5000, len(dates) * 5),
        'shares': np.random.randint(5, 2000, len(dates) * 5),
    }
    
    df = pd.DataFrame(data)
    
    data_dir = Path('data')
    data_dir.mkdir(exist_ok=True)
    df.to_csv(data_dir / output_file, index=False)
    
    logger.info(f"Created sample data with {len(df)} records")
    return df
