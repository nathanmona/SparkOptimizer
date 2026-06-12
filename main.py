"""
Main entry point for Spark Code Analysis
Demonstrates how to use the AST parser and violation detector
"""

import sys
import json
from pathlib import Path
from src.parser import CodeParserEngine, SparkCodeAnalyzer
from src.analyzer import RuleEngine, ViolationDetector


def analyze_file(filepath: str, rules_file: str) -> TestReport:
    """
    Analyze a single file for violations
    Acts like running pytest on Spark code
    """
    # Load rules
    rule_engine = RuleEngine(rules_file)
    
    # Parse code
    analyzer = SparkCodeAnalyzer(
        source_code=open(filepath, 'r').read(),
        filename=filepath
    )
    analyzer.parse()
    
    # Detect violations
    detector = ViolationDetector(rule_engine)
    violations = detector.analyze(analyzer)
    
    # Generate report
    report = TestReport(violations)
    
    return report, analyzer, violations


def analyze_directory(directory: str, rules_file: str) -> TestReport:
    """
    Analyze all Python files in a directory
    """
    rule_engine = RuleEngine(rules_file)
    detector = ViolationDetector(rule_engine)
    
    engine = CodeParserEngine()
    engine.parse_directory(directory)
    
    all_violations = []
    for analyzer in engine.analyzers:
        violations = detector.analyze(analyzer)
        all_violations.extend(violations)
    
    report = TestReport(all_violations)
    return report, engine, all_violations


def print_analysis_summary(analyzer: SparkCodeAnalyzer) -> None:
    """Print code analysis summary"""
    summary = analyzer.get_summary()
    
    print("\n" + "="*70)
    print("CODE ANALYSIS SUMMARY")
    print("="*70)
    print(f"File: {summary['filename']}")
    print(f"\nFunction Calls: {summary['total_function_calls']}")
    print(f"Spark Operations: {summary['spark_operations']}")
    print(f"Loops: {summary['loops']}")
    print(f"  - With Spark Actions: {summary['loops_with_actions']}")
    print(f"UDF Definitions: {summary['udf_definitions']}")
    print(f"Cache Calls: {summary['cache_calls']}")
    print(f"Join Operations: {summary['join_operations']}")
    print(f"GroupBy Operations: {summary['group_by_operations']}")
    print(f"Repartition Calls: {summary['repartition_calls']}")
    print("="*70)


if __name__ == "__main__":
    # Example usage
    import os
    
    # Assuming spark_rules.json is in the same directory
    rules_file = "rules/spark_rules.json"
    
    if len(sys.argv) > 1:
        target = sys.argv[1]
        
        if os.path.isfile(target) and target.endswith('.py'):
            print(f"Analyzing file: {target}")
            report, analyzer, violations = analyze_file(target, rules_file)
            
            # Print analysis and violations
            print_analysis_summary(analyzer)
            print(report.generate_detailed_report())
            
        elif os.path.isdir(target):
            print(f"Analyzing directory: {target}")
            report, engine, violations = analyze_directory(target, rules_file)
            
            # Print summary
            print(f"\nAnalyzed {len(engine.analyzers)} files")
            print(report.generate_detailed_report())
        else:
            print(f"Error: {target} is not a valid file or directory")
    else:
        print("Usage: python main.py <file.py or directory>")
        print("\nExample:")
        print("  python main.py test_code.py")
        print("  python main.py ./spark_jobs/")
