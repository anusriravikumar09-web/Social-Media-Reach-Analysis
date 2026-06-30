# Copilot Instructions for Social Media Reach Analysis

This file provides custom instructions for GitHub Copilot when working on this project.

## Project Overview

**Social Media Reach Analysis** is a Python-based data analysis tool that processes social media metrics across multiple platforms and generates comprehensive reports and visualizations.

## Key Principles

1. **Data Integrity**: Always validate data before processing
2. **Modular Design**: Keep analysis, visualization, and reporting modules separate
3. **Comprehensive Testing**: Write tests for all new functionality
4. **Clear Documentation**: Maintain inline comments and docstrings
5. **Error Handling**: Include proper exception handling and logging

## Project Structure

```
social_media_reach_analysis/
├── src/                 # Core modules
├── data/                # Data input directory
├── output/              # Generated outputs
├── tests/               # Unit tests
└── main.py             # Entry point
```

## Code Style Guidelines

1. Use type hints in function signatures
2. Follow PEP 8 naming conventions
3. Add docstrings to all classes and functions
4. Use logging instead of print statements
5. Keep functions focused and single-purpose

## Common Tasks

### Adding New Analysis Metrics
1. Add method to `ReachAnalyzer` class in `src/analysis.py`
2. Include type hints and docstrings
3. Add corresponding test in `tests/test_analysis.py`
4. Update `get_summary_report()` to include new metric

### Creating New Visualizations
1. Add method to `Visualizer` class in `src/visualization.py`
2. Follow naming convention: `plot_<metric_name>()`
3. Include save parameter for file output
4. Use consistent styling (sns.set_style, plt.rcParams)

### Adding Report Formats
1. Add method to `ReportGenerator` class in `src/report_generator.py`
2. Include proper error handling
3. Use `self.output_dir` for file paths
4. Log successful file generation

## Dependencies

Core libraries used:
- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computations
- **matplotlib**: Static visualizations
- **seaborn**: Statistical visualizations
- **plotly**: Interactive charts
- **pytest**: Testing framework

## Testing Requirements

- All new functions must have corresponding unit tests
- Use pytest fixtures for sample data
- Aim for >80% code coverage
- Run tests before committing: `pytest tests/`

## Data Format

Input CSV must include:
- `date` (YYYY-MM-DD format)
- `platform` (string: Instagram, Twitter, Facebook, LinkedIn, TikTok)
- `reach` (integer)
- `engagement` (integer)
- `posts` (integer)

## Performance Considerations

- Preprocess data before analysis for large datasets
- Use vectorized operations with pandas/numpy
- Cache complex calculations if running multiple analyses
- Consider memory constraints with large date ranges

## Extension Points

1. **New Data Sources**: Extend `DataHandler` class
2. **Additional Metrics**: Add methods to `ReachAnalyzer`
3. **More Visualizations**: Extend `Visualizer` class
4. **Report Formats**: Add methods to `ReportGenerator`
5. **API Integration**: Create new modules in `src/`

## Logging

Use the built-in logging configuration:
```python
import logging
logger = logging.getLogger(__name__)
logger.info("Message")
logger.warning("Warning")
logger.error("Error")
```

## Running the Project

```bash
# With sample data
python main.py

# Run tests
pytest tests/

# Run specific test
pytest tests/test_analysis.py::TestReachAnalyzer::test_reach_metrics

# With verbose output
pytest tests/ -v
```

## Common Patterns

### Data Processing
```python
data_handler = DataHandler()
df = data_handler.load_data('file.csv')
df = data_handler.preprocess_data(df)
```

### Analysis
```python
analyzer = ReachAnalyzer(df)
metrics = analyzer.calculate_reach_metrics()
```

### Visualization
```python
visualizer = Visualizer()
visualizer.plot_reach_by_platform(df)
```

### Reporting
```python
report_gen = ReportGenerator()
report_gen.generate_text_report(analysis_data)
```

## Error Handling

Always include try-except blocks with proper logging:
```python
try:
    # operation
except FileNotFoundError:
    logger.error(f"File not found: {file_path}")
    raise
except Exception as e:
    logger.error(f"Error: {e}", exc_info=True)
    raise
```

## Future Enhancements

- Real-time data streaming
- API integrations (Twitter, Instagram, LinkedIn APIs)
- Machine learning predictions
- Database backend
- Web dashboard interface
- Automated scheduled reports
- Data quality scoring

## Questions or Issues?

Refer to:
1. README.md for usage documentation
2. test_analysis.py for usage examples
3. Individual module docstrings for API reference
