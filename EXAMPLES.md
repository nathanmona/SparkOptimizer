"""
Quick Reference: AST Parser Examples
Demonstrates how the parser extracts and analyzes Spark code patterns
"""

# ============================================================================
# EXAMPLE 1: JOIN WITHOUT PARTITIONBY (Violation: SHUFFLE_001)
# ============================================================================

"""
SOURCE CODE:
    df1 = spark.read.csv("data1.csv", header=True)
    df2 = spark.read.csv("data2.csv", header=True)
    result = df1.join(df2, "id")  # ← VIOLATION

AST EXTRACTION:
    FunctionCall(
        name='read',
        full_path='spark.read',
        line=3,
        operation_type='spark_io'
    )
    FunctionCall(
        name='join',
        full_path='df1.join',
        line=5,
        args=['df2', '"id"'],
        operation_type='shuffle_risk'
    )

DETECTION LOGIC:
    for call in analyzer.join_operations:
        if 'partitionBy' not in previous_operations:
            → Violation: "Join without prior partitionBy"
"""


# ============================================================================
# EXAMPLE 2: UDF DEFINITION & USAGE (Violation: UDF_001)
# ============================================================================

"""
SOURCE CODE:
    from pyspark.sql.functions import udf
    
    @udf(returnType=IntegerType())
    def calculate_metric(value):
        return value ** 2

AST EXTRACTION:
    FunctionDef(
        name='calculate_metric',
        decorators=['@udf(returnType=IntegerType())'],
        line=3
    )
    
DETECTION LOGIC:
    for udf_def in analyzer.udf_definitions:
        → Violation: "UDF definition. Use Spark SQL built-ins instead"
"""


# ============================================================================
# EXAMPLE 3: LOOP WITH SPARK ACTION (Violation: LOOP_001)
# ============================================================================

"""
SOURCE CODE:
    for i in range(100):
        subset = df.filter(col("id") == i)
        count = subset.count()  # ← Spark action in loop
        print(f"Count: {count}")

AST EXTRACTION:
    For(
        target='i',
        iter='range(100)',
        is_spark_action_inside=True,
        contains=['count()'],
        line=1
    )
    
DETECTION LOGIC:
    for loop in analyzer.loops:
        if loop['contains_spark_actions']:
            → Violation: "Loop with Spark action serializes computation"
            → Recommendation: Vectorize using DataFrame operations
"""


# ============================================================================
# EXAMPLE 4: MULTIPLE CACHE CALLS (Violation: CACHE_001)
# ============================================================================

"""
SOURCE CODE:
    result1 = df1.groupBy("id").sum().cache()
    result2 = df1.filter(...).cache()  # ← Second cache on related data
    
    result1.count()
    # Missing: result1.unpersist()

AST EXTRACTION:
    Call(
        function='cache',
        line=1,
        variable='result1'
    )
    Call(
        function='cache',
        line=2,
        variable='result2'
    )
    
DETECTION LOGIC:
    violations_found:
      1. Multiple cache() calls detected
      2. cache() without unpersist() at end
      
    → Violation: "Multiple cache calls. Use cache judiciously"
    → Violation: "cache() without unpersist() cleanup"
"""


# ============================================================================
# EXAMPLE 5: DATA SKEW RISK (Violation: SKEW_001)
# ============================================================================

"""
SOURCE CODE:
    # Single column join - risk of skew
    result = df1.join(df2, on="department")
    
    # Better approach would be:
    # result = df1.join(df2, on=["department", "region"])

AST EXTRACTION:
    Call(
        function='join',
        args=['df2', 'on="department"'],  # Only 1 column
        line=2
    )
    
DETECTION LOGIC:
    for join in analyzer.join_operations:
        if len(join_columns) <= 1:
            → Violation: "Join on single column - data skew risk"
            → Recommendation: Use multiple columns or salting technique
"""


# ============================================================================
# EXAMPLE 6: EXCESSIVE REPARTITIONING (Violation: REPARTITION_001)
# ============================================================================

"""
SOURCE CODE:
    df_opt = df.repartition(100)      # Line 1
    df_opt = df_opt.repartition(50)   # Line 2 - unnecessary
    df_opt = df_opt.coalesce(25)      # Line 3

AST EXTRACTION:
    Call(function='repartition', args=['100'], line=1)
    Call(function='repartition', args=['50'], line=2)
    Call(function='coalesce', args=['25'], line=3)
    
DETECTION LOGIC:
    for i in range(len(repartition_calls)):
        if repartition_calls[i+1].line - repartition_calls[i].line < 3:
            → Violation: "Frequent repartitioning creates unnecessary shuffles"
"""


# ============================================================================
# WHAT THE PARSER SEES VS WHAT REGEX SEES
# ============================================================================

"""
CODE PATTERN:
    result = (df1
        .join(df2, "id")
        .groupBy("category")
        .agg(sum("amount"))
        .cache())

SIMPLE REGEX:
    ✗ Sees: "join.*groupBy.*cache"
    ✗ Cannot distinguish: which dataframe is joined
    ✗ Cannot track: method chaining context
    ✗ Cannot find: exact line/column numbers easily

AST PARSER:
    ✓ Sees:
        Call(join at line 2, col 8)
        Call(groupBy at line 3, col 8)
        Call(agg at line 4, col 8)
        Call(cache at line 5, col 8)
    ✓ Knows: df1 is being transformed
    ✓ Tracks: the full method chain
    ✓ Provides: exact locations for all operations
    ✓ Can enforce: "no groupBy between join and cache" rules
"""


# ============================================================================
# ANALYSIS WORKFLOW WITH AST
# ============================================================================

"""
Step 1: PARSE (Convert to AST)
    │
    ├─ Input: Python source code
    ├─ Process: ast.parse() → AST tree
    └─ Output: Tree structure with all code elements

Step 2: VISIT (Walk the tree)
    │
    ├─ Input: AST tree
    ├─ Process: NodeVisitor walks each node
    │   ├─ visit_FunctionDef
    │   ├─ visit_For
    │   ├─ visit_While
    │   └─ visit_Call
    └─ Output: Metadata (function calls, loops, etc)

Step 3: EXTRACT (Gather patterns)
    │
    ├─ Input: Visited nodes
    ├─ Process: Categorize operations
    │   ├─ Spark operations (join, groupBy, cache)
    │   ├─ Control flow (for, while loops)
    │   ├─ UDF definitions
    │   └─ Special patterns (chained calls)
    └─ Output: Structured data

Step 4: DETECT (Apply rules)
    │
    ├─ Input: Structured metadata + rules
    ├─ Process: Rule checkers analyze patterns
    │   ├─ Check SHUFFLE_001: join + partitionBy relationship
    │   ├─ Check UDF_001: @udf decorators exist?
    │   ├─ Check CACHE_001: cache without unpersist?
    │   └─ Check LOOP_001: loop + spark_action pattern?
    └─ Output: List of violations

Step 5: REPORT (Format results)
    │
    ├─ Input: Violations
    ├─ Process: Generate report
    │   ├─ Sort by severity
    │   ├─ Include line numbers
    │   ├─ Add code snippets
    │   └─ Provide recommendations
    └─ Output: Pytest-style report
"""


# ============================================================================
# KEY ADVANTAGES OF AST APPROACH
# ============================================================================

"""
1. ACCURACY
   ✓ No false positives from string patterns
   ✓ Understands code context and nesting
   ✓ Catches all variations of a pattern

2. DETAILED INFORMATION
   ✓ Exact line and column numbers
   ✓ Function arguments as structured data
   ✓ Method chaining relationships
   ✓ Scope and context awareness

3. COMPLEX PATTERN DETECTION
   ✓ Multi-step patterns: "join without prior partitionBy"
   ✓ Relationship detection: "cache without unpersist"
   ✓ Sequence analysis: "multiple repartitions in close range"

4. IDE INTEGRATION READY
   ✓ Can provide quick-fixes
   ✓ Can suggest optimizations
   ✓ Can refactor code automatically

5. FUTURE EXTENSIBLE
   ✓ Easy to add new rules
   ✓ Can understand more complex patterns
   ✓ Can track data flow through code
"""
