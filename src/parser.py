"""
AST-based Code Parser for Spark Code Analysis
Parses Python code into Abstract Syntax Tree and extracts function calls,
control flow, and patterns for violation detection.
"""

import ast
import os
from typing import List, Dict, Any, Tuple, Optional, Set
from dataclasses import dataclass, field
from collections import defaultdict


@dataclass
class FunctionCall:
    """Represents a function call in the code"""
    name: str
    line: int
    col: int
    args: List[str] = field(default_factory=list)
    parent_context: Optional[str] = None  # function/class where call occurs
    full_path: str = ""  # e.g., "df.join()"


@dataclass
class CodeViolation:
    """Represents a detected code violation"""
    rule_id: str
    rule_name: str
    severity: str
    line: int
    col: int
    message: str
    code_snippet: str
    function_calls: List[FunctionCall] = field(default_factory=list)


class SparkCodeAnalyzer(ast.NodeVisitor):
    """
    AST visitor to analyze Spark code and extract function calls,
    control structures, and patterns.
    """

    def __init__(self, source_code: str, filename: str = ""):
        self.source_code = source_code
        self.filename = filename
        self.lines = source_code.split('\n')
        
        # Extracted information
        self.function_calls: List[FunctionCall] = []
        self.loops: List[Dict[str, Any]] = []
        self.dataframe_operations: List[FunctionCall] = []
        self.udf_definitions: List[Dict[str, Any]] = []
        self.cache_calls: List[FunctionCall] = []
        self.join_operations: List[FunctionCall] = []
        self.group_by_operations: List[FunctionCall] = []
        self.repartition_calls: List[FunctionCall] = []
        
        self.current_context = ""  # Track if we're inside a function/class
        self.violations: List[CodeViolation] = []

    def parse(self) -> 'SparkCodeAnalyzer':
        """Parse the source code and extract information"""
        try:
            tree = ast.parse(self.source_code)
            self.visit(tree)
        except SyntaxError as e:
            print(f"Syntax error in {self.filename}: {e}")
        return self

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        """Visit function definitions"""
        old_context = self.current_context
        self.current_context = node.name
        
        # Check for UDF decorators
        if any(self._is_udf_decorator(dec) for dec in node.decorator_list):
            self.udf_definitions.append({
                'name': node.name,
                'line': node.lineno,
                'col': node.col_offset,
                'decorators': [ast.unparse(dec) if hasattr(ast, 'unparse') else str(dec) 
                              for dec in node.decorator_list]
            })
        
        self.generic_visit(node)
        self.current_context = old_context

    def visit_For(self, node: ast.For) -> None:
        """Detect loops"""
        loop_info = {
            'type': 'for',
            'line': node.lineno,
            'col': node.col_offset,
            'target': ast.unparse(node.target) if hasattr(ast, 'unparse') else 'unknown',
            'contains_spark_actions': self._contains_spark_actions(node)
        }
        self.loops.append(loop_info)
        self.generic_visit(node)

    def visit_While(self, node: ast.While) -> None:
        """Detect while loops"""
        loop_info = {
            'type': 'while',
            'line': node.lineno,
            'col': node.col_offset,
            'contains_spark_actions': self._contains_spark_actions(node)
        }
        self.loops.append(loop_info)
        self.generic_visit(node)

    def visit_Call(self, node: ast.Call) -> None:
        """Visit and analyze function calls"""
        call_name = self._get_call_name(node.func)
        line_no = node.lineno
        col_no = node.col_offset
        
        # Extract arguments
        args = [ast.unparse(arg) if hasattr(ast, 'unparse') else str(arg) 
               for arg in node.args]
        
        # Create function call object
        func_call = FunctionCall(
            name=call_name,
            line=line_no,
            col=col_no,
            args=args,
            parent_context=self.current_context,
            full_path=self._get_full_call_path(node.func)
        )
        
        # Categorize Spark operations
        if self._is_spark_operation(call_name, func_call.full_path):
            self.dataframe_operations.append(func_call)
            
            # Specific categorization
            if call_name in ['join', 'leftJoin', 'rightJoin', 'innerJoin']:
                self.join_operations.append(func_call)
            elif call_name == 'groupBy':
                self.group_by_operations.append(func_call)
            elif call_name in ['cache', 'persist']:
                self.cache_calls.append(func_call)
            elif call_name in ['repartition', 'coalesce']:
                self.repartition_calls.append(func_call)
        
        self.function_calls.append(func_call)
        self.generic_visit(node)

    def _get_call_name(self, func: ast.expr) -> str:
        """Extract function name from Call node"""
        if isinstance(func, ast.Name):
            return func.id
        elif isinstance(func, ast.Attribute):
            return func.attr
        return "unknown"

    def _get_full_call_path(self, func: ast.expr) -> str:
        """Get full call path like 'df.join()' or 'spark.sql()'"""
        if isinstance(func, ast.Name):
            return func.id
        elif isinstance(func, ast.Attribute):
            # Build the full path recursively
            parts = []
            current = func
            while isinstance(current, ast.Attribute):
                parts.insert(0, current.attr)
                current = current.value
            if isinstance(current, ast.Name):
                parts.insert(0, current.id)
            return '.'.join(parts)
        return "unknown"

    def _is_spark_operation(self, call_name: str, full_path: str) -> bool:
        """Check if call is a Spark DataFrame operation"""
        spark_ops = {
            'join', 'groupBy', 'cache', 'persist', 'unpersist',
            'repartition', 'coalesce', 'select', 'filter', 'where',
            'distinct', 'union', 'write', 'read', 'collect', 'show',
            'count', 'describe', 'withColumn', 'drop', 'sort'
        }
        return call_name in spark_ops or any(op in full_path for op in spark_ops)

    def _is_udf_decorator(self, dec: ast.expr) -> bool:
        """Check if decorator is @udf or similar"""
        dec_str = ast.unparse(dec) if hasattr(ast, 'unparse') else str(dec)
        return any(pattern in dec_str.lower() for pattern in 
                  ['udf', 'pandas_udf', 'pythonudf'])

    def _contains_spark_actions(self, node: ast.AST) -> bool:
        """Check if a node contains Spark actions like collect(), write(), etc."""
        spark_actions = {'collect', 'write', 'count', 'take', 'first', 'show'}
        
        for child in ast.walk(node):
            if isinstance(child, ast.Call):
                call_name = self._get_call_name(child.func)
                if call_name in spark_actions:
                    return True
        return False

    def get_summary(self) -> Dict[str, Any]:
        """Get analysis summary"""
        return {
            'filename': self.filename,
            'total_function_calls': len(self.function_calls),
            'spark_operations': len(self.dataframe_operations),
            'loops': len(self.loops),
            'loops_with_actions': len([l for l in self.loops if l['contains_spark_actions']]),
            'udf_definitions': len(self.udf_definitions),
            'cache_calls': len(self.cache_calls),
            'join_operations': len(self.join_operations),
            'group_by_operations': len(self.group_by_operations),
            'repartition_calls': len(self.repartition_calls),
        }

    def get_code_line(self, line_no: int) -> str:
        """Get source code line"""
        if 0 < line_no <= len(self.lines):
            return self.lines[line_no - 1]
        return ""


class CodeParserEngine:
    """Main engine to parse multiple files and generate reports"""

    def __init__(self):
        self.analyzers: List[SparkCodeAnalyzer] = []

    def parse_file(self, filepath: str) -> SparkCodeAnalyzer:
        """Parse a single Python file"""
        with open(filepath, 'r', encoding='utf-8') as f:
            source_code = f.read()
        
        analyzer = SparkCodeAnalyzer(source_code, filepath)
        analyzer.parse()
        self.analyzers.append(analyzer)
        return analyzer

    def parse_directory(self, directory: str, pattern: str = "*.py") -> List[SparkCodeAnalyzer]:
        """Parse all Python files in a directory"""
        analyzers = []
        for root, dirs, files in os.walk(directory):
            for file in files:
                if file.endswith('.py'):
                    filepath = os.path.join(root, file)
                    try:
                        analyzer = self.parse_file(filepath)
                        analyzers.append(analyzer)
                    except Exception as e:
                        print(f"Error parsing {filepath}: {e}")
        return analyzers

    def get_all_function_calls(self) -> List[Dict[str, Any]]:
        """Get all function calls from all analyzed files"""
        result = []
        for analyzer in self.analyzers:
            for call in analyzer.function_calls:
                result.append({
                    'file': analyzer.filename,
                    'function': call.full_path,
                    'line': call.line,
                    'col': call.col,
                    'context': call.parent_context,
                    'args': call.args
                })
        return result

    def get_all_spark_operations(self) -> List[Dict[str, Any]]:
        """Get all Spark DataFrame operations"""
        result = []
        for analyzer in self.analyzers:
            for op in analyzer.dataframe_operations:
                result.append({
                    'file': analyzer.filename,
                    'operation': op.full_path,
                    'line': op.line,
                    'col': op.col,
                    'args': op.args
                })
        return result

    def get_loops_with_actions(self) -> List[Dict[str, Any]]:
        """Get loops that contain Spark actions"""
        result = []
        for analyzer in self.analyzers:
            for loop in analyzer.loops:
                if loop['contains_spark_actions']:
                    result.append({
                        'file': analyzer.filename,
                        'type': loop['type'],
                        'line': loop['line'],
                        'code': analyzer.get_code_line(loop['line'])
                    })
        return result

    def generate_summary(self) -> Dict[str, Any]:
        """Generate analysis summary"""
        total_summary = defaultdict(int)
        
        for analyzer in self.analyzers:
            summary = analyzer.get_summary()
            for key, value in summary.items():
                if key != 'filename':
                    total_summary[key] += value
        
        return dict(total_summary)
