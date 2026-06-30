# Social Media Reach Analysis

A comprehensive Python-based tool for analyzing and visualizing social media engagement metrics across multiple platforms.

## Features

- **Data Analysis**: Load, validate, and preprocess social media data
- **Reach Metrics**: Calculate total, average, and statistical reach metrics
- **Engagement Analysis**: Analyze engagement rates and patterns
- **Platform Comparison**: Compare performance across different platforms
- **Time Series Analysis**: Track trends over time
- **Visualizations**: Generate professional charts and heatmaps
- **Report Generation**: Create reports in multiple formats (Text, JSON, CSV, HTML)

## Project Structure

```
social_media_reach_analysis/
├── src/
│   ├── data_handler.py      # Data loading and preprocessing
│   ├── analysis.py          # Statistical analysis and metrics
│   ├── visualization.py     # Chart and visualization creation
│   └── report_generator.py  # Report generation in multiple formats
├── data/                    # Data storage directory
├── output/                  # Generated reports and visualizations
├── tests/                   # Unit tests
├── main.py                  # Entry point
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Installation

1. **Clone or download the project**
   ```bash
   cd social_media_reach_analysis
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Quick Start

Run the analysis with sample data:
```bash
python main.py
```

This will:
1. Generate sample social media data
2. Load and preprocess the data
3. Perform comprehensive analysis
4. Create visualizations
5. Generate reports in multiple formats

### Using Your Own Data

1. **Prepare your data** as a CSV file with the following columns:
   - `date`: Date of the entry (YYYY-MM-DD format)
   - `platform`: Social media platform name
   - `reach`: Number of people reached
   - `engagement`: Number of engagements (likes, comments, shares)
   - `posts`: Number of posts
   - `likes`: Number of likes (optional)
   - `comments`: Number of comments (optional)
   - `shares`: Number of shares (optional)

2. **Place your data** in the `data/` directory

3. **Modify main.py** to load your file:
   ```python
   df = data_handler.load_data('your_file.csv')
   ```

4. **Run the analysis**:
   ```bash
   python main.py
   ```

### API Usage

```python
from src.data_handler import DataHandler
from src.analysis import ReachAnalyzer
from src.visualization import Visualizer

# Load data
handler = DataHandler()
df = handler.load_data('sample_data.csv')
df = handler.preprocess_data(df)

# Analyze
analyzer = ReachAnalyzer(df)
metrics = analyzer.calculate_reach_metrics()
engagement = analyzer.calculate_engagement_metrics()
platforms = analyzer.platform_performance()

# Visualize
visualizer = Visualizer()
visualizer.plot_reach_by_platform(df)
visualizer.plot_engagement_trend(df)
```

## Output Files

After running the analysis, you'll find:

### Visualizations (in `output/`)
- `reach_by_platform.png` - Bar chart of reach by platform
- `engagement_trend.png` - Line chart of engagement over time
- `reach_distribution.png` - Histogram of reach distribution
- `platform_comparison.png` - Comparison of metrics by platform
- `engagement_heatmap.png` - Heatmap of engagement patterns

### Reports (in `output/`)
- `analysis_report.txt` - Detailed text report
- `analysis_report.json` - JSON formatted report
- `analysis_report.html` - Interactive HTML report
- `data_summary.csv` - CSV summary of platform performance

## Metrics Explained

### Reach Metrics
- **Total Reach**: Sum of all reaches across all dates
- **Average Reach**: Mean reach per entry
- **Max/Min Reach**: Maximum and minimum reach values
- **Standard Deviation**: Measure of reach variability

### Engagement Metrics
- **Total Engagement**: Sum of all engagements
- **Average Engagement**: Mean engagement per entry
- **Engagement Rate**: Percentage of reach that resulted in engagement
- **High/Low Engagement Thresholds**: Quartile-based thresholds

## Testing

Run the test suite:
```bash
pytest tests/
```

Or with verbose output:
```bash
pytest tests/ -v
```

## Requirements

- Python 3.8+
- pandas
- numpy
- matplotlib
- seaborn
- plotly
- requests
- python-dotenv
- pytest

## Configuration

Create a `.env` file in the project root for configuration (optional):
```
DATA_DIR=data
OUTPUT_DIR=output
LOG_LEVEL=INFO
```

## Common Tasks

### Analyze Specific Date Range
```python
df_filtered = df[(df['date'] >= '2024-01-01') & (df['date'] <= '2024-03-31')]
analyzer = ReachAnalyzer(df_filtered)
```

### Compare Two Platforms
```python
df_platform1 = df[df['platform'] == 'Instagram']
df_platform2 = df[df['platform'] == 'Twitter']
```

### Export to Excel
```python
df.to_excel('output/data_export.xlsx', index=False)
```

## Troubleshooting

### Import Errors
Ensure all dependencies are installed: `pip install -r requirements.txt`

### Data Validation Fails
Check that your CSV has the required columns: date, platform, reach, engagement, posts

### Visualizations Not Saving
Ensure the `output/` directory exists and is writable

## Contributing

Feel free to extend this project with:
- Additional data sources (API integrations)
- More visualization types
- Advanced statistical analysis
- Real-time data processing
- Database integration

## License

MIT License - feel free to use and modify as needed.

## Support

For issues or questions, check the documentation or review the test cases for usage examples.

---

**Last Updated**: 2024-03-31
