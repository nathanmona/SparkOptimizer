"""
SparkOptimizor - AI-Powered Spark Code Analyzer and Optimizer
Main package modules for code analysis, parsing, and LLM-based recommendations.
"""

from .analyzer import RuleEngine, ViolationDetector
from .parser import CodeParserEngine, SparkCodeAnalyzer, CodeViolation, FunctionCall
from .llm import SparkCodeAnalyzer as LLMAnalyzer, analyze_spark_code

__version__ = "1.0.0"
__all__ = [
    "RuleEngine",
    "ViolationDetector", 
    "CodeParserEngine",
    "SparkCodeAnalyzer",
    "CodeViolation",
    "FunctionCall",
    "LLMAnalyzer",
    "analyze_spark_code",
]
