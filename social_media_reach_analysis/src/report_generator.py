"""
Social Media Reach Analysis - Report Generator Module
Generates comprehensive analysis reports
"""

import json
import pandas as pd
from pathlib import Path
from datetime import datetime
import logging

logger = logging.getLogger(__name__)


class ReportGenerator:
    """Generates analysis reports in various formats"""
    
    def __init__(self, output_dir: str = "output"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
    
    def generate_text_report(self, analysis_data: dict, filename: str = "analysis_report.txt") -> str:
        """Generate a text format report"""
        report_path = self.output_dir / filename
        
        with open(report_path, 'w') as f:
            f.write("=" * 60 + "\n")
            f.write("SOCIAL MEDIA REACH ANALYSIS REPORT\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("=" * 60 + "\n\n")
            
            # Reach Metrics
            f.write("REACH METRICS\n")
            f.write("-" * 40 + "\n")
            if 'reach_metrics' in analysis_data:
                for key, value in analysis_data['reach_metrics'].items():
                    f.write(f"{key.replace('_', ' ').title()}: {value:,.2f}\n")
            f.write("\n")
            
            # Engagement Metrics
            f.write("ENGAGEMENT METRICS\n")
            f.write("-" * 40 + "\n")
            if 'engagement_metrics' in analysis_data:
                for key, value in analysis_data['engagement_metrics'].items():
                    f.write(f"{key.replace('_', ' ').title()}: {value:,.2f}\n")
            f.write("\n")
            
            # Platform Performance
            f.write("PLATFORM PERFORMANCE\n")
            f.write("-" * 40 + "\n")
            if 'platform_performance' in analysis_data:
                for platform, metrics in analysis_data['platform_performance'].items():
                    f.write(f"\n{platform}:\n")
                    for metric, value in metrics.items():
                        f.write(f"  {metric}: {value}\n")
            f.write("\n")
            
            # Engagement Patterns
            f.write("ENGAGEMENT PATTERNS\n")
            f.write("-" * 40 + "\n")
            if 'engagement_patterns' in analysis_data:
                for key, value in analysis_data['engagement_patterns'].items():
                    f.write(f"{key.replace('_', ' ').title()}: {value:,.2f}\n")
        
        logger.info(f"Generated text report: {report_path}")
        return str(report_path)
    
    def generate_json_report(self, analysis_data: dict, filename: str = "analysis_report.json") -> str:
        """Generate a JSON format report"""
        report_path = self.output_dir / filename
        
        report = {
            'timestamp': datetime.now().isoformat(),
            'analysis': analysis_data
        }
        
        with open(report_path, 'w') as f:
            json.dump(report, f, indent=2, default=str)
        
        logger.info(f"Generated JSON report: {report_path}")
        return str(report_path)
    
    def generate_csv_summary(self, df: pd.DataFrame, filename: str = "data_summary.csv") -> str:
        """Generate CSV summary of data"""
        if 'platform' in df.columns:
            summary = df.groupby('platform').agg({
                'reach': ['sum', 'mean', 'std'],
                'engagement': ['sum', 'mean'],
                'posts': 'sum'
            }).round(2)
            
            summary_path = self.output_dir / filename
            summary.to_csv(summary_path)
            logger.info(f"Generated CSV summary: {summary_path}")
            return str(summary_path)
        
        return ""
    
    def generate_html_report(self, analysis_data: dict, filename: str = "analysis_report.html") -> str:
        """Generate an HTML format report"""
        report_path = self.output_dir / filename
        
        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Social Media Reach Analysis Report</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 20px; background-color: #f5f5f5; }}
                .container {{ max-width: 1000px; margin: 0 auto; background-color: white; padding: 20px; border-radius: 8px; }}
                h1 {{ color: #333; border-bottom: 3px solid #0066cc; padding-bottom: 10px; }}
                h2 {{ color: #0066cc; margin-top: 30px; }}
                .metric {{ display: inline-block; margin: 10px 20px; }}
                .metric-value {{ font-size: 24px; font-weight: bold; color: #0066cc; }}
                .metric-label {{ font-size: 14px; color: #666; }}
                table {{ width: 100%; border-collapse: collapse; margin: 20px 0; }}
                th, td {{ padding: 10px; text-align: left; border-bottom: 1px solid #ddd; }}
                th {{ background-color: #0066cc; color: white; }}
                tr:hover {{ background-color: #f5f5f5; }}
                .timestamp {{ color: #999; font-size: 12px; margin-top: 20px; text-align: right; }}
            </style>
        </head>
        <body>
            <div class="container">
                <h1>Social Media Reach Analysis Report</h1>
                <div class="timestamp">Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</div>
                
                <h2>Reach Metrics</h2>
                <div id="reach-metrics">
        """
        
        if 'reach_metrics' in analysis_data:
            for key, value in analysis_data['reach_metrics'].items():
                html_content += f'<div class="metric"><div class="metric-value">{value:,.0f}</div><div class="metric-label">{key.replace("_", " ").title()}</div></div>'
        
        html_content += """
                </div>
                
                <h2>Engagement Metrics</h2>
                <div id="engagement-metrics">
        """
        
        if 'engagement_metrics' in analysis_data:
            for key, value in analysis_data['engagement_metrics'].items():
                html_content += f'<div class="metric"><div class="metric-value">{value:,.2f}</div><div class="metric-label">{key.replace("_", " ").title()}</div></div>'
        
        html_content += """
                </div>
                
                <h2>Engagement Patterns</h2>
                <div id="patterns">
        """
        
        if 'engagement_patterns' in analysis_data:
            for key, value in analysis_data['engagement_patterns'].items():
                html_content += f'<div class="metric"><div class="metric-value">{value:,.2f}</div><div class="metric-label">{key.replace("_", " ").title()}</div></div>'
        
        html_content += """
                </div>
            </div>
        </body>
        </html>
        """
        
        with open(report_path, 'w') as f:
            f.write(html_content)
        
        logger.info(f"Generated HTML report: {report_path}")
        return str(report_path)
