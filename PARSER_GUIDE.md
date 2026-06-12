# Step 2: AST-Based Code Parser (Pytest Logic)

## Overview

The code parser system uses **Abstract Syntax Tree (AST)** analysis to parse and analyze Spark code, acting like a pytest test suite. Instead of using simple regex patterns, the parser understands code structure and can identify exactly where violations occur.

## Architecture

### 1. **parser.py** - Core AST Analysis

The `SparkCodeAnalyzer` class walks through the Python AST and extracts:

- **Function Calls**: All calls with line numbers, arguments, and context
- **Spark Operations**: DataFrame operations (join, groupBy, cache, etc.)
- **Control Flow**: Loops (for/while) and their contents
- **UDF Definitions**: Functions decorated with @udf
- **Cache Operations**: All cache/persist calls
- **Specific Patterns**: Joins, groupBys, repartitions, etc.

#### Key Classes:

```python
SparkCodeAnalyzer(source_code, filename)
  .parse()                           # Parse code into AST
  .get_summary()                     # Get analysis metrics
  .get_code_line(line_no)           # Get source line

CodeParserEngine()                   # Multi-file analyzer
  .parse_file(filepath)              # Parse single file
  .parse_directory(directory)        # Parse all .py files
  .get_all_function_calls()          # Get all calls
  .get_all_spark_operations()        # Get Spark ops
  .get_loops_with_actions()          # Get problematic loops
```

### 2. **analyzer.py** - Rule Checking & Violation Detection

The `ViolationDetector` applies rules from `spark_rules.json` to the parsed AST:

#### Rule Checkers:

| Rule ID | Check | How It Works |
|---------|-------|-------------|
| **SHUFFLE_001** | Unnecessary Shuffling | Tracks if join has prior partitionBy; checks if distinct has following coalesce |
| **UDF_001** | Python/Scala UDF Usage | Scans for @udf decorators and udf() function calls |
| **CACHE_001** | Excessive Caching | Detects multiple cache() calls on same variable; checks for unpersist() |
| **SKEW_001** | Data Skew | Analyzes join operations with single join columns |
| **LOOP_001** | Loops with Actions | Identifies for/while loops containing Spark actions (collect, write, count) |
| **REPARTITION_001** | Frequent Repartitioning | Detects multiple repartition() calls in close sequence |

#### Key Classes:

```python
RuleEngine(rules_file)              # Load rules from JSON
  .load_rules()                      # Parse spark_rules.json
  .get_rule(rule_id)                # Get specific rule

ViolationDetector(rule_engine)      # Check violations
  .analyze(analyzer)                 # Analyze single file

CodeViolation                        # Violation object
  rule_id, rule_name, severity      # Rule info
  line, col                          # Location in code
  message, code_snippet              # Details
```

### 3. **main.py** - Entry Point

Orchestrates parsing and analysis:

```bash
python main.py test_code.py          # Analyze single file
python main.py ./spark_jobs/         # Analyze directory
```

## How It Works

### Example Flow:

```
Source Code
    ↓
    [ast.parse()] → AST Tree
         ↓
    SparkCodeAnalyzer (NodeVisitor)
         ↓
         ├─ Extracts function calls
         ├─ Finds Spark operations
         ├─ Identifies loops with actions
         ├─ Detects UDF definitions
         └─ Tracks caching patterns
         ↓
    Parsed Metadata (function calls, operations, etc.)
         ↓
    ViolationDetector
         ↓
    For Each Rule:
         ├─ Check if join has partitionBy
         ├─ Check for UDF decorators
         ├─ Check cache without unpersist
         ├─ Check loops + actions
         └─ ... etc
         ↓
    CodeViolation List
         ↓
    TestReport (like pytest output)
         ↓
    Formatted Report (terminal/JSON)
```

## AST Analysis Example

For this code:
```python
df1.join(df2, "id").groupBy("category").cache()
```

The parser extracts:

```python
[
  FunctionCall(
    name='join',
    full_path='df1.join',
    line=1,
    args=['df2', '"id"']
  ),
  FunctionCall(
    name='groupBy',
    full_path='df1.join(...).groupBy',
    line=1,
    args=['"category"']
  ),
  FunctionCall(
    name='cache',
    full_path='df1.join(...).groupBy(...).cache',
    line=1,
    args=[]
  )
]
```

Then violates SHUFFLE_001 (no partitionBy before join).

## Running Tests

### Test Single File
```bash
python main.py test_code.py
```

Output:
```
======================================================================
SPARK CODE ANALYSIS REPORT
======================================================================
Status: FAILED
Total Checks: 9
Passed: 0
Failed: 9
======================================================================

HIGH (9):
------

1. Unnecessary Shuffling [SHUFFLE_001]
   Line 24, Col 0: Join operation detected without prior...
   Code: joined_df = df1.join(df2, "id")

2. Excessive Caching [CACHE_001]
   Line 34, Col 0: Multiple cache() calls on same variable...
```

### Test Directory
```bash
python main.py ./spark_jobs/
```

Analyzes all Python files and generates aggregated report.

## Using the Parser Programmatically

```python
from parser import SparkCodeAnalyzer
from analyzer import RuleEngine, ViolationDetector, TestReport

# Parse code
analyzer = SparkCodeAnalyzer(source_code, "my_file.py")
analyzer.parse()

# Get analysis summary
summary = analyzer.get_summary()
print(f"Found {summary['spark_operations']} Spark operations")

# Check rules
rule_engine = RuleEngine("rules/spark_rules.json")
detector = ViolationDetector(rule_engine)
violations = detector.analyze(analyzer)

# Generate report
report = TestReport(violations)
print(report.generate_detailed_report())

# Export as JSON
json_report = report.generate_json_report()
```

## Key AST Concepts Used

### ast.NodeVisitor
Walks the AST tree and visits each node:
```python
visit_FunctionDef(node)   # Process function definitions
visit_For(node)           # Process for loops
visit_While(node)         # Process while loops
visit_Call(node)          # Process function calls
```

### AST Node Information
Each node has:
- `lineno` - Line number in source code
- `col_offset` - Column offset
- `args` - Function arguments
- `decorators` - Function decorators

## Why AST Over Regex?

| Aspect | Regex | AST |
|--------|-------|-----|
| **Accuracy** | Can have false positives | Understands code structure |
| **Context** | No understanding of context | Knows variable scope, chains |
| **Function Chains** | Hard to track `df.join().groupBy().cache()` | Native support for call chains |
| **False Negatives** | Easy to miss variations | Catches all variations |
| **Line Numbers** | Must parse yourself | Built-in from AST |
| **Arguments** | String matching | Actual parsed arguments |

## Next Steps (Step 3)

The parser output feeds into:
- **Integration with Language Models**: Feed AST violations to LLM for suggestions
- **Real-time Feedback**: VS Code extension using this parser
- **CI/CD Integration**: Automated code checks in pipelines

## Files Generated

```
SparkOptimizor/
├── parser.py              # AST parsing engine
├── analyzer.py            # Rule checking & violations
├── main.py               # Entry point
├── test_code.py          # Sample Spark code with violations
├── rules/
│   └── spark_rules.json   # Rules configuration
└── README.md             # This file
```

## Performance Notes

- **Single File**: Typical analysis time < 100ms
- **Large Directory**: Scales linearly with file count
- **AST Parsing**: Fast, uses Python's built-in `ast` module
- **Memory**: Minimal - only stores metadata, not source code

## Extending the Parser

To add a new rule check:

1. Add rule to `spark_rules.json`
2. Add checker method to `ViolationDetector`:
```python
def _check_new_rule(self, analyzer, rule):
    violations = []
    # Implement logic using analyzer.function_calls,
    # analyzer.loops, etc.
    return violations
```
3. Add dispatch in `_check_rule()` method
