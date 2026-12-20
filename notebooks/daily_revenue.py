# Databricks notebook source
# MAGIC %md
# MAGIC # Daily revenue report
# MAGIC Reads the cleaned orders from the pipeline labs and writes one row per day: number of orders and revenue.

# COMMAND ----------

dbutils.widgets.text("schema", "cicd_dev")
schema = dbutils.widgets.get("schema")
spark.sql(f"CREATE SCHEMA IF NOT EXISTS workspace.{schema}")
print(f"Writing to workspace.{schema}")

# COMMAND ----------

report = spark.sql("""
    SELECT order_date,
           COUNT(*)              AS orders,
           ROUND(SUM(amount), 2) AS revenue
    FROM workspace.shop.orders_silver
    GROUP BY order_date
    ORDER BY order_date
""")
report.write.mode("overwrite").saveAsTable(f"workspace.{schema}.daily_revenue_report")
display(report)
