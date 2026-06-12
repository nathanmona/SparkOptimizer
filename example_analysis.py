"""
Example: Using SparkCodeAnalyzer with LLM recommendations
"""

from llm import SparkCodeAnalyzer, analyze_spark_code

# Example Spark code with issues
spark_code_example = """
from pyspark.sql import SparkSession
from pyspark.sql.functions import udf, col

spark = SparkSession.builder.appName("example").getOrCreate()

# Load data
df = spark.read.parquet("data.parquet")

# Issue 1: Python UDF - slower than Spark SQL
@udf
def process_data(x):
    return str(x).upper()

df = df.withColumn("processed", process_data(col("name")))

# Issue 2: Unnecessary cache without action
df.cache()

# Issue 3: Join without optimization
other_df = spark.read.csv("other.csv", header=True)
df_joined = df.join(other_df, "id")

# Issue 4: Collect on potentially large data
results = df_joined.collect()

# Issue 5: Loop triggering multiple actions
for row in results:
    print(row)

# Issue 6: Multiple groupBy operations
df_grouped = df_joined.groupBy("category").count()
df_grouped = df_grouped.filter(col("count") > 10)

# Save without partitioning strategy
df_grouped.write.mode("overwrite").parquet("output.parquet")
"""

# Run analysis
print("Starting Spark Code Analysis...")
print("-" * 80)

analyzer = SparkCodeAnalyzer(rules_file="spark_rules.json")
report = analyzer.analyze_and_report(spark_code_example)

# Print report
analyzer.print_report(report)

# Or use the utility function
# report = analyze_spark_code(spark_code_example)
