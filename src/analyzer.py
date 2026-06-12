"""
Violation Detector - Applies rules from spark_rules.json to parsed code
Uses AST analysis to detect violations and generate pytest-like reports
"""

import json
import re
from typing import List, Dict, Any, Optional
from .parser import SparkCodeAnalyzer, CodeViolation, FunctionCall


class RuleEngine:
    """Loads and manages Spark optimization rules"""

    def __init__(self, rules_file: str):
        self.rules_file = rules_file
        self.rules = []
        self.load_rules()

    def load_rules(self) -> None:
        """Load rules from JSON file"""
        try:
            with open(self.rules_file, 'r') as f:
                data = json.load(f)
                self.rules = data.get('rules', [])
        except FileNotFoundError:
            print(f"Rules file not found: {self.rules_file}")
        except json.JSONDecodeError as e:
            print(f"Invalid JSON in rules file: {e}")

    def get_rule(self, rule_id: str) -> Optional[Dict[str, Any]]:
        """Get a specific rule by ID"""
        for rule in self.rules:
            if rule['id'] == rule_id:
                return rule
        return None

    def get_all_rules(self) -> List[Dict[str, Any]]:
        """Get all rules"""
        return self.rules


class ViolationDetector:
    """
    Detects violations of Spark optimization rules using AST analysis
    Acts like a pytest runner - systematically checking code against rules
    """

    def __init__(self, rule_engine: RuleEngine):
        self.rule_engine = rule_engine
        self.violations: List[CodeViolation] = []

    def analyze(self, analyzer: SparkCodeAnalyzer) -> List[CodeViolation]:
        """Analyze a file for all rule violations"""
        violations = []
        
        # Check each rule against the parsed code
        for rule in self.rule_engine.get_all_rules():
            rule_violations = self._check_rule(analyzer, rule)
            violations.extend(rule_violations)
        
        return violations

    def _check_rule(self, analyzer: SparkCodeAnalyzer, rule: Dict[str, Any]) -> List[CodeViolation]:
        """Check a specific rule against parsed code"""
        rule_id = rule['id']
        
        # Dispatch to specific rule checker
        if rule_id == 'SHUFFLE_001':
            return self._check_unnecessary_shuffle(analyzer, rule)
        elif rule_id == 'UDF_001':
            return self._check_udf_usage(analyzer, rule)
        elif rule_id == 'CACHE_001':
            return self._check_cache_usage(analyzer, rule)
        elif rule_id == 'SKEW_001':
            return self._check_data_skew(analyzer, rule)
        elif rule_id == 'LOOP_001':
            return self._check_loops(analyzer, rule)
        elif rule_id == 'REPARTITION_001':
            return self._check_repartition(analyzer, rule)
        
        return []

    def _check_unnecessary_shuffle(self, analyzer: SparkCodeAnalyzer, rule: Dict[str, Any]) -> List[CodeViolation]:
        """
        SHUFFLE_001: Detect unnecessary shuffling
        - join without partitionBy
        - groupBy after join
        - distinct without coalesce
        - frequent repartition
        """
        violations = []
        
        # Check joins without partitionBy
        prev_operations = set()
        for call in analyzer.dataframe_operations:
            if 'partitionBy' in call.full_path:
                prev_operations.add('partitionBy')
            elif call.full_path.endswith('join'):
                if 'partitionBy' not in prev_operations:
                    violations.append(CodeViolation(
                        rule_id=rule['id'],
                        rule_name=rule['name'],
                        severity=rule['severity'],
                        line=call.line,
                        col=call.col,
                        message="Join operation detected without prior partitionBy - may cause unnecessary shuffle",
                        code_snippet=analyzer.get_code_line(call.line),
                        function_calls=[call]
                    ))
                prev_operations.clear()
        
        # Check distinct without coalesce
        for i, call in enumerate(analyzer.dataframe_operations):
            if call.full_path.endswith('distinct'):
                # Check if followed by coalesce
                has_coalesce_after = False
                for j in range(i + 1, min(i + 3, len(analyzer.dataframe_operations))):
                    if analyzer.dataframe_operations[j].full_path.endswith('coalesce'):
                        has_coalesce_after = True
                        break
                
                if not has_coalesce_after:
                    violations.append(CodeViolation(
                        rule_id=rule['id'],
                        rule_name=rule['name'],
                        severity=rule['severity'],
                        line=call.line,
                        col=call.col,
                        message="distinct() called without following coalesce() - may cause unnecessary shuffle",
                        code_snippet=analyzer.get_code_line(call.line),
                        function_calls=[call]
                    ))
        
        return violations

    def _check_udf_usage(self, analyzer: SparkCodeAnalyzer, rule: Dict[str, Any]) -> List[CodeViolation]:
        """
        UDF_001: Detect Python/Scala UDF usage
        - @udf decorators
        - udf() registrations
        - PythonUDF/ScalaUDF in operations
        """
        violations = []
        
        # Check UDF definitions
        for udf_def in analyzer.udf_definitions:
            violations.append(CodeViolation(
                rule_id=rule['id'],
                rule_name=rule['name'],
                severity=rule['severity'],
                line=udf_def['line'],
                col=udf_def['col'],
                message=f"UDF definition detected: {udf_def['name']}. Consider using Spark SQL built-in functions or Pandas UDF",
                code_snippet=analyzer.get_code_line(udf_def['line'])
            ))
        
        # Check udf() function calls
        for call in analyzer.function_calls:
            if call.full_path.endswith('udf') and call.name == 'udf':
                violations.append(CodeViolation(
                    rule_id=rule['id'],
                    rule_name=rule['name'],
                    severity=rule['severity'],
                    line=call.line,
                    col=call.col,
                    message="UDF registration detected. Consider replacing with Spark SQL built-ins or Pandas UDF",
                    code_snippet=analyzer.get_code_line(call.line),
                    function_calls=[call]
                ))
        
        return violations

    def _check_cache_usage(self, analyzer: SparkCodeAnalyzer, rule: Dict[str, Any]) -> List[CodeViolation]:
        """
        CACHE_001: Detect excessive caching/persistence
        - Multiple cache() calls
        - cache() without unpersist()
        - Redundant caching
        """
        violations = []
        
        # Check for multiple cache/persist calls on same variable
        cache_by_var = {}
        for call in analyzer.cache_calls:
            var_name = self._extract_variable_name(call, analyzer)
            if var_name not in cache_by_var:
                cache_by_var[var_name] = []
            cache_by_var[var_name].append(call)
        
        # Report multiple caches on same variable
        for var_name, calls in cache_by_var.items():
            if len(calls) > 1:
                for call in calls[1:]:  # Report all but first
                    violations.append(CodeViolation(
                        rule_id=rule['id'],
                        rule_name=rule['name'],
                        severity=rule['severity'],
                        line=call.line,
                        col=call.col,
                        message=f"Multiple cache() calls on same variable '{var_name}'. Use cache/persist judiciously",
                        code_snippet=analyzer.get_code_line(call.line),
                        function_calls=[call]
                    ))
        
        # Check for cache without unpersist
        unpersist_lines = set()
        for call in analyzer.function_calls:
            if call.full_path.endswith('unpersist'):
                unpersist_lines.add(call.line)
        
        if analyzer.cache_calls and not unpersist_lines:
            first_cache = analyzer.cache_calls[0]
            violations.append(CodeViolation(
                rule_id=rule['id'],
                rule_name=rule['name'],
                severity=rule['severity'],
                line=first_cache.line,
                col=first_cache.col,
                message="cache() or persist() detected but no unpersist() found. Remember to clean up cached data",
                code_snippet=analyzer.get_code_line(first_cache.line),
                function_calls=[first_cache]
            ))
        
        return violations

    def _check_data_skew(self, analyzer: SparkCodeAnalyzer, rule: Dict[str, Any]) -> List[CodeViolation]:
        """
        SKEW_001: Detect operations that may lead to data skew
        - join on single column
        - groupBy on potentially skewed keys
        """
        violations = []
        
        # Check joins
        for join_op in analyzer.join_operations:
            # Check if join has multiple conditions vs single column
            if len(join_op.args) <= 1:
                violations.append(CodeViolation(
                    rule_id=rule['id'],
                    rule_name=rule['name'],
                    severity=rule['severity'],
                    line=join_op.line,
                    col=join_op.col,
                    message="Join on single column detected - high risk of data skew. Consider salting or broadcast join",
                    code_snippet=analyzer.get_code_line(join_op.line),
                    function_calls=[join_op]
                ))
        
        return violations

    def _check_loops(self, analyzer: SparkCodeAnalyzer, rule: Dict[str, Any]) -> List[CodeViolation]:
        """
        LOOP_001: Detect loops that trigger Spark actions
        - for loops with collect()
        - while loops with Spark actions
        - foreach with write()
        """
        violations = []
        
        for loop in analyzer.loops:
            if loop['contains_spark_actions']:
                violations.append(CodeViolation(
                    rule_id=rule['id'],
                    rule_name=rule['name'],
                    severity=rule['severity'],
                    line=loop['line'],
                    col=loop['col'],
                    message=f"{loop['type'].capitalize()} loop with Spark action detected - may serialize computation. Vectorize using DataFrame operations",
                    code_snippet=analyzer.get_code_line(loop['line'])
                ))
        
        return violations

    def _check_repartition(self, analyzer: SparkCodeAnalyzer, rule: Dict[str, Any]) -> List[CodeViolation]:
        """
        REPARTITION_001: Detect frequent repartitioning
        - Multiple repartition/coalesce calls in sequence
        """
        violations = []
        
        # Look for consecutive repartition calls
        for i, call in enumerate(analyzer.repartition_calls):
            if i < len(analyzer.repartition_calls) - 1:
                next_call = analyzer.repartition_calls[i + 1]
                # If calls are within a few lines of each other
                if next_call.line - call.line <= 3:
                    violations.append(CodeViolation(
                        rule_id=rule['id'],
                        rule_name=rule['name'],
                        severity=rule['severity'],
                        line=call.line,
                        col=call.col,
                        message="Frequent repartitioning detected - creates unnecessary shuffles",
                        code_snippet=analyzer.get_code_line(call.line),
                        function_calls=[call]
                    ))
        
        return violations

    def _extract_variable_name(self, call: FunctionCall, analyzer: SparkCodeAnalyzer) -> str:
        """Extract variable name from a function call"""
        # Try to extract from code line
        line = analyzer.get_code_line(call.line)
        if '=' in line:
            return line.split('=')[0].strip()
        return "unknown"
