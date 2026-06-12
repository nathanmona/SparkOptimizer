"""
Sample Spark Code with Performance Violations
This file demonstrates code that violates various Spark optimization rules
Used for testing the AST-based analyzer
"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import udf, col, sum as spark_sum
from pyspark.sql.types import IntegerType

spark = SparkSession.builder.appName("TestApp").getOrCreate()

# Violation 1: UDF Usage (UDF_001)
@udf(returnType=IntegerType())
def expensive_computation(value):
    """Custom UDF that's slower than built-in functions"""
    return value * value + 10

df1 = spark.read.csv("data1.csv", header=True)
df2 = spark.read.csv("data2.csv", header=True)

# Apply UDF
result_df = df1.withColumn("squared", expensive_computation(col("value")))

# Violation 2: Join without partitionBy (SHUFFLE_001)
# This will cause unnecessary shuffle
joined_df = df1.join(df2, "id")

# Violation 3: GroupBy after join without optimization (SHUFFLE_001)
grouped_df = joined_df.groupBy("category").agg(spark_sum("amount"))

# Violation 4: Excessive caching (CACHE_001)
joined_df.cache()  # First cache
cached_result = grouped_df.cache()  # Second cache on related data

# Violation 5: Loop with Spark action (LOOP_001)
# This serializes the computation instead of vectorizing
for i in range(100):
    subset = df1.filter(col("partition_id") == i)
    count = subset.count()  # Spark action inside loop
    print(f"Partition {i}: {count} records")

# Violation 6: Multiple repartitions (REPARTITION_001)
repartitioned = result_df.repartition(10)
repartitioned = repartitioned.repartition(20)  # Unnecessary second repartition
repartitioned = repartitioned.coalesce(5)  # And then coalesce

# Violation 7: Distinct without coalesce (SHUFFLE_001)
distinct_values = result_df.select("category").distinct()

# Violation 8: Join on single column - data skew risk (SKEW_001)
skewed_join = grouped_df.join(result_df, on="category")  # Single join column

# Violation 9: No unpersist call (CACHE_001)
heavy_computation = result_df.cache()
# ... some operations ...
# Missing: heavy_computation.unpersist()

# Another pattern violation
foreach_write = df1.foreach(lambda row: print(row))  # Inefficient iteration
