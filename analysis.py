from pyspark.sql import SparkSession
from pyspark.sql.functions import sum, avg, count, col

spark = SparkSession.builder.appName("BigDataSales").getOrCreate()

df = spark.read.csv("big_sales_100k.csv", header=True, inferSchema=True)
print(f"Total rows: {df.count()}")

print("=== Sales by Region ===")
df.groupBy("Region").agg(sum("Total").alias("Total_Sales")).show()

print("=== Sales by Product ===")
df.groupBy("Product").agg(sum("Total").alias("Total_Sales"), sum("Quantity").alias("Qty")).orderBy(col("Total_Sales").desc()).show()

print("=== Avg Price by Product ===")
df.groupBy("Product").agg(avg("Price").alias("Avg_Price")).show()

df.groupBy("Region").agg(sum("Total").alias("Total_Sales")).toPandas().to_csv("sales_by_region.csv", index=False)
spark.stop()
print("Done!")
