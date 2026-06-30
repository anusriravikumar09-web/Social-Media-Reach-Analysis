"""
Social Media Reach Analysis - Main Entry Point
"""

import logging
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from data_handler import DataHandler, create_sample_data
from analysis import ReachAnalyzer
from visualization import Visualizer
from report_generator import ReportGenerator

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def main():
    """Main execution function"""
    logger.info("Starting Social Media Reach Analysis")
    
    try:
        # Step 1: Prepare data
        logger.info("Step 1: Preparing data...")
        create_sample_data()
        
        # Step 2: Load and preprocess data
        logger.info("Step 2: Loading and preprocessing data...")
        data_handler = DataHandler()
        df = data_handler.load_data('sample_data.csv')
        
        if not data_handler.validate_data(df):
            logger.warning("Data validation failed, but continuing with available data...")
        
        df = data_handler.preprocess_data(df)
        
        # Step 3: Perform analysis
        logger.info("Step 3: Performing analysis...")
        analyzer = ReachAnalyzer(df)
        summary_report = analyzer.get_summary_report()
        
        logger.info("Analysis Results:")
        logger.info(f"  Total Reach: {summary_report['reach_metrics']['total_reach']:,.0f}")
        logger.info(f"  Average Reach: {summary_report['reach_metrics']['avg_reach']:,.0f}")
        logger.info(f"  Total Engagement: {summary_report['engagement_metrics']['total_engagement']:,.0f}")
        logger.info(f"  Average Engagement Rate: {summary_report['engagement_metrics']['avg_engagement_rate']:.2f}%")
        
        # Step 4: Create visualizations
        logger.info("Step 4: Creating visualizations...")
        visualizer = Visualizer()
        visualizer.plot_reach_by_platform(df)
        visualizer.plot_engagement_trend(df)
        visualizer.plot_reach_distribution(df)
        visualizer.plot_platform_comparison(df)
        visualizer.generate_heatmap(df)
        
        # Step 5: Generate reports
        logger.info("Step 5: Generating reports...")
        report_gen = ReportGenerator()
        text_report = report_gen.generate_text_report(summary_report)
        json_report = report_gen.generate_json_report(summary_report)
        csv_summary = report_gen.generate_csv_summary(df)
        html_report = report_gen.generate_html_report(summary_report)
        
        logger.info("Analysis completed successfully!")
        logger.info(f"\nGenerated files:")
        logger.info(f"  - {text_report}")
        logger.info(f"  - {json_report}")
        logger.info(f"  - {csv_summary}")
        logger.info(f"  - {html_report}")
        logger.info(f"  - Visualizations in output/ directory")
        
    except Exception as e:
        logger.error(f"An error occurred: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
