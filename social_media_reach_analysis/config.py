# Social Media Reach Analysis Configuration
# Customize these settings as needed

# Data Configuration
DATA_DIR = "data"
OUTPUT_DIR = "output"

# Analysis Configuration
DATE_FORMAT = "%Y-%m-%d"
SAMPLE_DATA_START_DATE = "2024-01-01"
SAMPLE_DATA_END_DATE = "2024-03-31"

# Visualization Configuration
FIGURE_SIZE = (12, 6)
DPI = 300
PLOT_STYLE = "whitegrid"
COLOR_PALETTE = "husl"

# Visualization Colors
REACH_COLOR = "skyblue"
ENGAGEMENT_COLOR = "coral"
COMPARISON_COLOR = "lightgreen"

# Report Configuration
REPORT_FORMATS = ["text", "json", "csv", "html"]
TIMESTAMP_FORMAT = "%Y-%m-%d %H:%M:%S"

# Logging Configuration
LOG_LEVEL = "INFO"
LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

# Platform List
PLATFORMS = ["Instagram", "Twitter", "Facebook", "LinkedIn", "TikTok"]

# Metrics Thresholds
HIGH_ENGAGEMENT_PERCENTILE = 75
LOW_ENGAGEMENT_PERCENTILE = 25

# Random Seed (for reproducibility)
RANDOM_SEED = 42
