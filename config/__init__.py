"""Configuration package for SparkOptimizor"""

import os
from pathlib import Path

# Paths
PROJECT_ROOT = Path(__file__).parent.parent.parent
RULES_FILE = PROJECT_ROOT / "rules" / "spark_rules.json"
CONFIG_DIR = PROJECT_ROOT / "config"
DOCS_DIR = PROJECT_ROOT / "docs"

# API Keys
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")

# Streamlit Settings
STREAMLIT_CONFIG = {
    "page_title": "Spark Optimizer - Code Analyzer",
    "page_icon": "⚡",
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}

# LLM Settings
LLM_MODEL = "groq/compound"
LLM_TEMPERATURE = 0.7
